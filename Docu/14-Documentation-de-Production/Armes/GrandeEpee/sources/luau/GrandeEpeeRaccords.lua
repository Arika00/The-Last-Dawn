-- Enchaînements de la grande épée : la fin d'un coup file directement vers l'armement du suivant (neuf passages dessinés dans Blender,
-- GrandeEpeeCle.Passages), dans tous les sens, sans repasser par la garde. Le coup suivant part au point d'enchaînement (chainAt de CombatConfig) ;
-- ce module ne change que la pose affichée.
-- INERTIE : à chaque changement de geste, l'écart et la vitesse de chaque articulation se poursuivent puis s'éteignent (ressort amorti). La lame garde
-- son élan : ni arrêt net, ni redémarrage.
local GE=require(game:GetService("ReplicatedStorage").Combat.GrandeEpeeCle)
local CR=require(game:GetService("ReplicatedStorage").Combat.CombatRules)
local M={}
local LETTRE={DROITE="D",GAUCHE="G",HAUT="H"}
local FIN={DROITE=.60,GAUCHE=.63,HAUT=.60}   -- part du coup où le passage commence (la lame finit sa course sur son élan)
local IN={DROITE=.36,GAUCHE=.36,HAUT=.41}    -- part du coup suivant où le passage lui rend la main (juste avant que la lame parte)
local RESSORT_DEBUT, RESSORT_FIN = 12, 24    -- plus petit = élan plus long
local function smooth(x) x=math.clamp(x,0,1) return x*x*(3-2*x) end
local function ok(a) return a and a.grandeEpeeR15 and LETTRE[a.dir] and (a.akind=="light" or a.akind=="riposte" or a.akind=="technique") end
local function finDe(a) return a.akind=="technique" and .70 or (a.enRiposte and a.enRiposte(FIN[a.dir]) or FIN[a.dir]) end
-- point d'enchaînement (part du coup) : même calcul que le serveur (chainAt de CombatConfig)
local function coupe(a)
 if a.akind=="technique" then return 1 end
 local L=CR.Config.WEAPONS.Sword.light
 return a.fw+a.fa+(1-a.fw-a.fa)*(L.chainAt or 1)
end
-- où en est l'épée dans une pose (poignée et pointe, repère du corps)
local function epee(q)
 local I=CFrame.identity
 local h=CR.handFK(CR.upperTorso(q.Root or I,q.Waist or I),"R",q.RS or I,q.RE or I,q.RW or I)*(q.SwordOffset or I)*GE.PRISE
 return h.Position,h*Vector3.new(0,3,0)
end
-- passage prêt pour ces deux coups, parcouru à vitesse régulière (chemin mesuré une fois, puis gardé en mémoire)
local prets=setmetatable({},{__mode="k"})
local N=48
local function passage(a,dir,s,sample,anims)
 local p=prets[a]
 if not p then p={} prets[a]=p end
 local e=p[dir]
 if not e then
  local f=GE.passage(LETTRE[a.dir]..LETTRE[dir],sample(a,finDe(a)),sample(anims["dir_Sword_light_"..dir],IN[dir]))
  local q0=f(0)
  local L,p0,t0={[0]=0},epee(q0)
  for i=1,N do
   local q=f(i/N)
   local p1,t1=epee(q)
   local bras=0
   for _,j in ipairs({"RS","RE","RW","LS","LE","LW"}) do local _,g=(q0[j].Rotation:Inverse()*q[j].Rotation):ToAxisAngle() bras+=g end
   L[i]=L[i-1]+(t1-t0).Magnitude+(p1-p0).Magnitude+bras*.7
   p0,t0,q0=p1,t1,q
  end
  local base=.45*L[N]/N -- le corps bouge aussi quand la lame bouge peu
  for i=1,N do L[i]+=base*i end
  e={f=f,L=L}
  p[dir]=e
 end
 local L,d=e.L,math.clamp(s,0,1)*e.L[N]
 local i=0
 while i<N-1 and L[i+1]<d do i+=1 end
 return e.f((i+(d-L[i])/math.max(L[i+1]-L[i],1e-4))/N)
end
local function allure(x) x=math.clamp(x,0,1)^1.12 return .68*x+.32*smooth(x) end -- lourdeur : la lame repart un peu plus lentement, puis prend sa vitesse
-- clic tardif : l'épée revient déjà vers la garde ; on entre dans le passage à l'endroit le plus proche de la pose affichée
local function entree(a,dir,pose,uMax,sample,anims)
 local p0,t0=epee(pose)
 local best,bu=1e9,0
 for i=0,10 do
  local u=uMax*i/10
  local p1,t1=epee(passage(a,dir,allure(u),sample,anims))
  local d=(p1-p0).Magnitude*1.5+(t1-t0).Magnitude
  if d<best then best,bu=d,u end
 end
 return bu
end
-- ===== inertie =====
local function rv(c) local axe,ang=c:ToAxisAngle() return axe*ang end
local function deRv(v) local m=v.Magnitude return m<1e-6 and CFrame.identity or CFrame.fromAxisAngle(v/m,m) end
-- vise(t) : pose visée dt secondes plus tard ; hist : les deux dernières poses affichées
local function relancer(act,vise0,vise1,dtv,now,w)
 local h=act.grHist
 act.grIn=nil
 if not h or not h[1] then return end
 local A,B=h[1],h[2] -- A : dernière affichée, B : celle d'avant
 if now-A.t>.12 then return end
 local x={}
 for k,cible in pairs(vise0) do
  local d=A.pose[k] or CFrame.identity
  local vd,pd=Vector3.zero,Vector3.zero
  if B and A.t-B.t>.002 then
   local b=B.pose[k] or CFrame.identity
   vd=rv(b.Rotation:Inverse()*d.Rotation)/(A.t-B.t)
   pd=(d.Position-b.Position)/(A.t-B.t)
   if vd.Magnitude>14 then vd=vd.Unit*14 end
  end
  local c1=vise1[k] or cible
  local vc=rv(cible.Rotation:Inverse()*c1.Rotation)/dtv
  local pas=now-A.t
  d=CFrame.new(d.Position+pd*pas)*d.Rotation*deRv(vd*pas)
  local ecart=cible.Rotation:Inverse()*d.Rotation
  x[k]={rv(ecart),vd-ecart:Inverse()*vc,d.Position-cible.Position,pd-(c1.Position-cible.Position)/dtv}
 end
 act.grIn={x=x,t=now,w=w or RESSORT_DEBUT}
end
local function inertie(act,pose,now)
 local I=act.grIn
 if not I then return pose end
 local t,w=now-I.t,I.w
 local e=math.exp(-w*t)
 if e<.004 then act.grIn=nil return pose end
 local o={}
 for k,m in pairs(pose) do
  local x=I.x[k]
  if x then
   local r=(x[1]+(x[2]+x[1]*w)*t)*e
   local p=(x[3]+(x[4]+x[3]*w)*t)*e
   o[k]=CFrame.new(m.Position+p)*m.Rotation*deRv(r)
  else o[k]=m end
 end
 return o
end
-- la pointe ne passe pas sous le sol : le buste se redresse de quelques degrés (mains et épée suivent ensemble)
local SOL,DOUX=-2.84,.12 -- hauteur mini de la pointe (repère du corps), marge d'adoucissement
local function horsSol(q)
 local I=CFrame.identity
 local root=q.Root or I
 local U=CR.upperTorso(root,q.Waist or I)
 local t=(CR.handFK(U,"R",q.RS or I,q.RE or I,q.RW or I)*(q.SwordOffset or I)*GE.PRISE)*Vector3.new(0,4.35,0)
 local x=SOL-t.Y
 if x<=-DOUX then return q end
 if x<DOUX then x=(x+DOUX)^2/(4*DOUX) end
 local d=(t-U.Position)*Vector3.new(1,0,1)
 if d.Magnitude<1 then return q end
 local rot=CFrame.fromAxisAngle(d.Unit:Cross(Vector3.yAxis),math.min(x/d.Magnitude,.12))
 local w=q.Waist or I
 q=table.clone(q)
 q.Waist=CFrame.new(w.Position)*root.Rotation:Inverse()*rot*root.Rotation*w.Rotation
 return q
end
local function complet(q) if not q.SwordOffset then q=table.clone(q) q.SwordOffset=CFrame.identity end return q end
-- un coup est en attente : l'axe visé est lu en continu (il peut encore changer)
function M.queue(act,me,model,tool)
 if not act or not ok(act.anim) or not tool then return end
 act.grCible=function()
  local b=me.buffered
  if not b or b.kind~="light" or tool.Parent~=model then return nil end
  return b.axe or me.gdir
 end
end
function M.link(prev,act,now)
 if not prev or not prev.grHist or not ok(prev.anim) or not ok(act.anim) or act.anim.akind=="technique" or not M.sample then return end
 local suite=prev.grDest==act.anim.dir
 if not prev.grDest then
  -- clic après le point d'enchaînement : le coup part tout de suite, le passage se fait pendant son armement, depuis la pose affichée
  if (now-prev.start)/(prev.anim.dur*(prev.slow or 1))<finDe(prev.anim) then return end
 end
 act.grDe,act.raccord,act.grHist=prev.anim,true,prev.grHist
 act.grFromW,act.grT=prev.grLastW or 1,now
 if suite then act.grU,act.grIn=math.min(prev.grU or 0,.97),prev.grIn
  if prev.grFromT and now-prev.grFromT<.22 then act.grT=prev.grFromT act.grFromW=prev.grFromW end
 else act.grU=entree(prev.anim,act.anim.dir,prev.grHist[1].pose,.6,M.sample,M.anims) act.grNeuf=true end
end
-- durée de vie affichée : le passage continue un court instant si le coup suivant tarde (réseau)
function M.fin(act) return act.grDest and 1+.18/(act.anim.dur*(act.slow or 1)) or 1 end
function M.frame(act,p,sample,pose,w,now,anims,envoyer)
 M.sample,M.anims=sample,anims
 local a=act.anim
 if not ok(a) then return pose,w end
 pose=complet(pose)
 local d=a.dur*(act.slow or 1)
 local pf=finDe(a)
 local dest=p>=pf and (act.grCible and act.grCible() or act.grReseau) or nil
 if dest and not LETTRE[dest] then dest=nil end
 local dtv=1/60
 if act.grDe then
  local pl=a.enLeger and a.enLeger(math.min(p,1)) or p
  local lim=IN[a.dir]
  if pl<=lim then
   local function vise(x) return passage(act.grDe,a.dir,allure(act.grU+(1-act.grU)*x/lim),sample,anims) end
   pose=vise(pl)
   if act.grNeuf then act.grNeuf=nil relancer(act,pose,vise(math.min(pl+dtv/d,lim)),dtv,now) end
  elseif not act.grRendu then
   -- le passage rend la main au coup sur son élan
   act.grRendu=true
   relancer(act,pose,complet(sample(a,math.min(p+dtv/d,1))),dtv,now,RESSORT_FIN)
  end
  if p<.6 then w=act.grFromW+(1-act.grFromW)*smooth((now-act.grT)/.22) end
 end
 if dest~=act.grDest then
  act.grDest=dest
  act.grFromW,act.grFromT=act.grLastW or w,now
  if dest then
   act.grP0=p
   act.grU0=(p-pf>.04) and act.grHist and entree(a,dest,act.grHist[1].pose,math.clamp((p-pf)/(coupe(a)-pf)*.55,.02,.6),sample,anims) or 0
   if envoyer then envoyer(dest) end
  else relancer(act,pose,complet(sample(a,math.min(p+dtv/d,1))),dtv,now) end
  act.grChange=dest~=nil
 end
 if dest then
  local db=IN[dest]*anims["dir_Sword_light_"..dest].dur
  local function u(x) return math.min(act.grU0+(1-act.grU0)*(x-act.grP0)*d/(math.max(coupe(a)-act.grP0,0)*d+db),1) end
  act.grU=u(p)
  pose=passage(a,dest,allure(act.grU),sample,anims)
  if act.grChange then act.grChange=nil relancer(act,pose,passage(a,dest,allure(u(p+dtv/d)),sample,anims),dtv,now) end
  w=1
 end
 if act.grFromT then w=act.grFromW+(w-act.grFromW)*smooth((now-act.grFromT)/.22) end
 pose=inertie(act,pose,now)
 local h=act.grHist
 act.grHist={{pose=pose,t=now},h and h[1] or nil}
 act.grLastW=w
 return horsSol(pose),w
end
return M
