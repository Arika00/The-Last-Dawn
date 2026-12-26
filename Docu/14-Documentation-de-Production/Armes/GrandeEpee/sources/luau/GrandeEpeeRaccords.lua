-- Enchaînements de la grande épée : la fin d'un coup file directement vers l'armement du suivant (neuf passages dessinés dans Blender,
-- GrandeEpeeCle.Passages), dans tous les sens, sans repasser par la garde. Aucun temps de coup n'est modifié : seule la pose affichée change.
local GE=require(game:GetService("ReplicatedStorage").Combat.GrandeEpeeCle)
local CR=require(game:GetService("ReplicatedStorage").Combat.CombatRules)
local M={}
local IN=1/3 -- part du coup suivant où son armement est complet
local LETTRE={DROITE="D",GAUCHE="G",HAUT="H"}
local FIN={DROITE=.62,GAUCHE=.66,HAUT=.62} -- part du coup où la lame a fini sa course
local function smooth(x) x=math.clamp(x,0,1) return x*x*(3-2*x) end
local function ok(a) return a and a.grandeEpeeR15 and LETTRE[a.dir] and (a.akind=="light" or a.akind=="riposte" or a.akind=="technique") end
local function finDe(a) return a.akind=="technique" and .70 or (a.enRiposte and a.enRiposte(FIN[a.dir]) or FIN[a.dir]) end
local function mix(a,b,w)
 local r={}
 for k,m in pairs(b) do r[k]=(a[k] or CFrame.identity):Lerp(m,w) end
 for k,m in pairs(a) do if not r[k] then r[k]=m:Lerp(CFrame.identity,w) end end
 return r
end
-- même mélange vers une pose qui bouge : chaque articulation garde son sens de rotation (bras au-dessus de la tête : le plus court chemin
-- pouvait changer de côté le temps d'une image)
local function mixSuivi(a,b,w,mem)
 local o={}
 for k,m in pairs(b) do
  local c=a[k] or CFrame.identity
  local axe,ang=(c.Rotation:Inverse()*m.Rotation):ToAxisAngle()
  if mem[k] and ang>1.2 and axe:Dot(mem[k])<0 then axe,ang=-axe,2*math.pi-ang end
  if ang>1.2 then mem[k]=axe end
  o[k]=CFrame.new(c.Position:Lerp(m.Position,w))*c.Rotation*CFrame.fromAxisAngle(axe,ang*w)
 end
 for k,m in pairs(a) do if not o[k] then o[k]=m:Lerp(CFrame.identity,w) end end
 return o
end
local function passage(a,dir,u,sample,anims)
 local c=GE.passage(LETTRE[a.dir]..LETTRE[dir])(.35*u+.65*smooth(u))
 if u<.2 then c=mix(sample(a,finDe(a)),c,smooth(u/.2)) end
 if u>.72 then c=mix(c,sample(anims["dir_Sword_light_"..dir],IN),smooth((u-.72)/.28)) end
 return c
end
-- où en est l'épée dans une pose (poignée et pointe, repère du corps)
local function epee(q)
 local I=CFrame.identity
 local h=CR.handFK(CR.upperTorso(q.Root or I,q.Waist or I),"R",q.RS or I,q.RE or I,q.RW or I)*(q.SwordOffset or I)*GE.PRISE
 return h.Position,h*Vector3.new(0,3,0)
end
-- clic tardif : l'épée revient déjà vers la garde ; on entre dans le passage à l'endroit le plus proche de la pose affichée
local function entree(a,dir,pose,uMax,sample,anims)
 local p0,t0=epee(pose)
 local best,bu=1e9,0
 for i=0,10 do
  local u=uMax*i/10
  local p1,t1=epee(passage(a,dir,u,sample,anims))
  local d=(p1-p0).Magnitude*1.5+(t1-t0).Magnitude
  if d<best then best,bu=d,u end
 end
 return bu
end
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
 if not prev or not prev.grDest or not prev.grLast or not ok(act.anim) or act.anim.akind=="technique" then return end
 act.grDe,act.grU,act.raccord=prev.anim,math.min(prev.grU or 0,.97),true
 if act.anim.dir==prev.grDest then act.grFrom,act.grFromW,act.grT,act.grMem=prev.grFrom,prev.grFromW,prev.grT,prev.grMem
 else act.grFrom,act.grFromW,act.grT,act.grMem=prev.grLast,prev.grLastW or 1,now,{} end
end
-- durée de vie affichée : le passage continue un court instant si le coup suivant tarde (réseau)
function M.fin(act) return act.grDest and 1+.18/(act.anim.dur*(act.slow or 1)) or 1 end
function M.frame(act,p,sample,pose,w,now,anims,envoyer)
 local a=act.anim
 if not ok(a) then return pose,w end
 if act.grDe then
  local pl=a.enLeger and a.enLeger(math.min(p,1)) or p
  if pl<=IN then pose,w=passage(act.grDe,a.dir,act.grU+(1-act.grU)*pl/IN,sample,anims),1
  elseif p<.6 then w=1 end
 end
 local pf=finDe(a)
 local dest=p>=pf and (act.grCible and act.grCible() or act.grReseau) or nil
 if dest and not LETTRE[dest] then dest=nil end
 if dest~=act.grDest then
  act.grDest=dest
  act.grFrom,act.grFromW,act.grT,act.grMem=act.grLast or pose,act.grLastW or w,now,{}
  if dest and envoyer then envoyer(dest) end
  if dest then
   act.grP0=p
   act.grU0=(p-pf>.03 or act.grLast==nil) and entree(a,dest,act.grFrom,math.clamp((p-pf)/(1-pf)*.55,.02,.55),sample,anims) or 0
  end
 end
 if dest then
  local d=a.dur*(act.slow or 1)
  act.grU=math.min(act.grU0+(1-act.grU0)*(p-act.grP0)*d/((1-act.grP0)*d+IN*anims["dir_Sword_light_"..dest].dur),1)
  pose,w=passage(a,dest,act.grU,sample,anims),1
 end
 if act.grFrom then
  local f=smooth((now-act.grT)/.22)
  if f>=1 then act.grFrom=nil else pose,w=mixSuivi(act.grFrom,pose,f,act.grMem),act.grFromW+(w-act.grFromW)*f end
 end
 act.grLast,act.grLastW=pose,w
 return pose,w
end
return M
