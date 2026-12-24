-- (StarterPlayerScripts.CombatClient.RapiereRaccords)
-- Raccords entre les coups de la rapière (estocs droite / gauche / haut, rapide et riposte), sur le modèle de HachesRaccordsV2.
-- Si un coup est en attente pendant le retour en garde, le retour part directement vers l'armement du coup suivant
-- (au lieu de revenir en garde puis de repartir) ; le coup suivant reprend sa propre animation à 30 %.
-- Le coup suivant part au point d'enchaînement du coup en cours (chainAt de CombatConfig : avant la fin du retour) :
-- le raccord va du début du retour (RET) à ce point (cut), puis continue dans l'armement du coup suivant.
-- Aucun temps de coup n'est modifié : seule la pose affichée pendant la fin du retour et le début de l'armement change.
local M={}
local RET, ENTREE = .58, .30
local AV = .16 -- avancée du coup sortant pendant le raccord (le retour continue en ralentissant)
local lag={Root=-.05,RH=-.05,RK=-.05,RA=-.05,LH=-.05,LK=-.05,LA=-.05,Waist=-.025,RS=0,RE=.01,RW=.03,Grip=.03,LS=.01,LE=.01,LW=.02}
local function smooth(x) x=math.clamp(x,0,1) return x*x*(3-2*x) end
local function ok(a) return a and a.estocRapiere and (a.akind=="light" or a.akind=="riposte") end
function M.valid(a,b) return ok(a) and ok(b) end
-- t = phase sortante - cut (de -(cut-RET) à 0), puis phase entrante (de 0 à ENTREE)
function M.pose(a,b,t,sample,cut)
 cut=math.clamp(cut or 1,RET+.04,1)
 local W0, W1 = cut-RET, ENTREE
 if not M.valid(a,b) or t<-W0 or t>W1 then return nil end
 local u=(t+W0)/(W0+W1)
 local src=sample(a,RET+AV*(1-(1-u)^3))
 -- vitesse d'arrivée égale à celle de l'animation entrante (aucun à-coup en sortie de raccord)
 local dst=sample(b,ENTREE*u^((W0+W1)/ENTREE))
 local out={}
 for k,m in pairs(src) do
  local w=smooth((u-.04-(lag[k] or 0))/.86)
  out[k]=dst[k] and m:Lerp(dst[k],w) or m
 end
 for k,m in pairs(dst) do if not out[k] then out[k]=m end end
 return out
end
local function mix(a,b,w)
 local r={}
 for k,m in pairs(b) do r[k]=a[k] and a[k]:Lerp(m,w) or m end
 return r
end
function M.queue(act,me,model,tool,anims)
 if not act or not ok(act.anim) or not tool then return end
 local input=me.buffered
 -- point d'enchaînement de ce coup (fraction de l'animation)
 local dur=act.anim.dur*(act.slow or 1)
 act.rrCut=math.clamp(((me.cancelAt or 0)-act.start)/math.max(dur,.01),RET+.04,1)
 act.rrTarget=function()
  if input~=me.buffered or tool.Parent~=model then return end
  if input.kind~="light" then return end
  return anims["dir_Rapier_light_"..me.gdir]
 end
end
function M.finish(s,act,now)
 if act.rrLast and act.rrDest then
  s.rrCarry={anim=act.anim,rrLast=act.rrLast,rrWeight=act.rrWeight,rrCut=act.rrCut,untilT=now+.10}
  -- entre la fin du coup et le départ du suivant, on tient la pose du raccord (sinon une image de garde)
  s.linger={cf=act.rrLast,untilT=now+.10,fade=.08,anim=act.anim,rr=true}
 end
end
function M.link(st,prev,act)
 local carry=st.rrCarry
 st.rrCarry=nil
 if not prev and carry and act.start<=carry.untilT then prev=carry end
 if not prev or not prev.rrLast or not M.valid(prev.anim,act.anim) then return end
 act.rrPrev=prev.anim
 act.rrPrevCut=prev.rrCut
 act.rrSeed=prev.rrLast
 act.rrStartW=prev.rrWeight
 local d=prev.rrDest
 act.rrExact=d and d.dir==act.anim.dir and prev.rrAt and prev.rrAt<RET+.04 and prev.rrWeight==1
 act.blendIn=.001
end
function M.frame(act,p,sample,pose,w)
 if not ok(act.anim) then return pose,w end
 if act.rrPrev and p<=ENTREE then
  local v=M.pose(act.rrPrev,act.anim,p,sample,act.rrPrevCut)
  if v then
   local f=act.rrExact and 1 or smooth(p/.16)
   pose=mix(act.rrSeed,v,f)
   w=act.rrStartW+(1-act.rrStartW)*f
  end
 elseif act.rrTarget and p>=RET then
  local b=act.rrTarget()
  if not M.valid(act.anim,b) then b=nil end
  if b~=act.rrDest then
   act.rrDest=b
   act.rrAt=if not act.rrAt and p<=RET+.04 then p-.1 else p
   act.rrFrom=act.rrLast or pose
   act.rrW=act.rrWeight or w
  end
  if b then pose=M.pose(act.anim,b,math.min(p-(act.rrCut or 1),0),sample,act.rrCut) or pose; w=1 end
  if act.rrAt then
   local f=smooth((p-act.rrAt)/.16)
   pose=mix(act.rrFrom,pose,f)
   w=act.rrW+(w-act.rrW)*f
  end
 end
 act.rrLast=pose
 act.rrWeight=w
 return pose,w
end
return M
