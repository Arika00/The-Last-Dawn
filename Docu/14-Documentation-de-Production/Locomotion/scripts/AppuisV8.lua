-- Last Dawn | Phase 1. Coordinates of the sole centre in world space.
local M={contacts=setmetatable({},{__mode="k"})}
local V,flat=Vector3.new,Vector3.new(1,0,1)
local clamp,abs=math.clamp,math.abs
local function smooth(u) u=clamp(u,0,1) return u*u*(3-2*u) end
local function opposite(k) return k=="L" and "R" or "L" end
local function sign(k) return k=="L" and -1 or 1 end
local profiles={
 Fists={.95,1,.18,.16},ArmingSword={1.05,1.05,.17,.18},
 Sword={1.15,1.15,.17,.22},Axe={1.10,1,.18,.18},
 Dagger={1,.85,.13,.12},Spear={1.05,1.05,.16,.18},
 SpearShield={1.15,1.1,.15,.22},ArmingSwordShield={1.1,1.05,.16,.20},
 Hammer={1.2,1.25,.16,.26},Staff={.9,1.15,.15,.20},
 Rapier={.95,.85,.11,.14},Bow={.95,1,.15,.16}
}
-- V11: how much the body gives on each step and at each start (stud). One value per weapon.
local creux={Fists=.055,ArmingSword=.065,Sword=.09,Axe=.07,Dagger=.04,Spear=.06,SpearShield=.075,ArmingSwordShield=.07,Hammer=.11,Staff=.045,Rapier=.035,Bow=.05}
-- V13 (J03, F06): how much taller each fighter stands while stepping in guard, and how irregular the steps are.
local haut={Fists=.12,ArmingSword=.10,Sword=.08,Axe=.05,Dagger=.03,Spear=.08,SpearShield=.03,ArmingSwordShield=.04,Hammer=.10,Staff=.13,Rapier=0,Bow=.12}
-- V13 (J03): measured average knee bend while stepping was 70 to 79 degrees (60 in the audit); this brings each weapon back near its own target.
local genoux={Fists=.17,ArmingSword=.17,Sword=.19,Axe=.18,Dagger=.16,Spear=.19,SpearShield=.18,ArmingSwordShield=.19,Hammer=.20,Staff=.19,Rapier=.17,Bow=.19}
local irregulier={Rapier=.4,Dagger=.8,Hammer=1.3,Sword=1.15}
local hasard=Random.new()
local function floorPoint(p,cf,params,sol)
 if not params then return V(p.X,cf.Y+sol,p.Z),Vector3.yAxis end
 local hit=workspace:Raycast(V(p.X,cf.Y-.7,p.Z),V(0,-4.8,0),params)
 return V(p.X,(hit and hit.Position.Y or cf.Y+sol)+.004,p.Z),hit and hit.Normal.Y>.72 and hit.Normal or Vector3.yAxis
end
-- Lay a flat foot rotation on the ground it stands on.
local function lay(rot,n)
 if n.Y>.9995 then return rot end
 return CFrame.fromAxisAngle(Vector3.yAxis:Cross(n).Unit,math.acos(clamp(n.Y,-1,1)))*rot
end
-- On steps, move the landing spot until no corner of the sole is inside a riser.
local function foothold(p,look,cf,params,sol)
 local q,n=floorPoint(p,cf,params,sol)
 if not params or n.Y<.985 then return q,n end
 local right=V(-look.Z,0,look.X)
 -- V14: room in front of the toe, because the shoe leans forward when the heel lifts (it used to dig into the next riser).
 local front=.58
 local function free(c)
  for _,z in {-.37,front} do for _,x in {-.24,.24} do
   if floorPoint(c+look*z+right*x,cf,params,sol).Y-c.Y>.06 then return false end
  end end
  return true
 end
 if free(q) then return q,n end
 for _,o in {.13,.26,.39,.5} do
  for _,axis in {look,-look,right,-right} do
   local c,m=floorPoint(p+axis*o,cf,params,sol)
   if m.Y>.985 and free(c) then return c,m end
  end
 end
 -- Shorter steps leave less room: try again with a smaller gap before giving up.
 for _,f in {.47,.37} do
  front=f
  if free(q) then return q,n end
  if f>.4 then
   for _,o in {.10,.20,.30} do local c,m=floorPoint(p-look*o,cf,params,sol) if m.Y>.985 and free(c) then return c,m end end
  end
 end
 return q,n
end
local function yaw(cf,angle)
 local look=cf.LookVector*flat
 return CFrame.lookAt(Vector3.zero,look.Magnitude>.01 and look or V(0,0,-1))*CFrame.Angles(0,math.rad(angle),0)
end
local function newFoot(k,point,cf,params,sol,angle)
 local w,n=floorPoint(point,cf,params,sol)
 return {w=w,rot=lay(yaw(cf,angle),n),u=0}
end
-- Tilt a sole about the edge that touches the ground (one rigid R15 foot: no toe joint).
-- pitch > 0 = toe up, pivot on the heel; pitch < 0 = heel up, pivot on the toe. Same idea sideways.
local HZ,HX=.375,.25
local function tilt(f,pitch,roll,lift)
 f.pitch=pitch f.roll=roll
 local e=V(roll>0 and -HX or roll<0 and HX or 0,0,pitch>0 and HZ or pitch<0 and -HZ or 0)
 return f.w+f.rot:VectorToWorldSpace(e-CFrame.Angles(pitch,0,roll):VectorToWorldSpace(e))+V(0,lift,0)
end
-- V15/V16: with the heel up, the top of the shoe leans forward and cuts the corner of the next riser. Step back just enough.
local function recul(f,sole,rot,size,cf,params,sol,dt)
 local gene=0
 -- The shoe is still tipping forward: use the lean it will have two frames from now.
 local vu=-rot.LookVector.Y
 local penche=math.min(1,vu+clamp(vu-(f.penche or vu),0,.12)*2)
 f.penche=vu
 local look=rot.LookVector*flat
 if penche>.12 and look.Magnitude>.05 then
  look=look.Unit
  local toe=sole+rot:VectorToWorldSpace(V(0,0,-size.Z/2))
  local avance=size.Y*penche+.07
  for q=-.28,avance,.03 do
   local p,n=floorPoint(toe+look*q,cf,params,sol)
   local g=p.Y-toe.Y
   -- Only the flat top of a step counts: a slope also rises, but the shoe already lies on it.
   if n.Y>.985 and g>(q<0 and .12 or .04) and g<1.4 then gene=avance-q break end
  end
 end
 f.gene=(f.gene or 0)+(math.min(gene,.5)-(f.gene or 0))*(1-math.exp(-dt*(gene>(f.gene or 0) and 60 or 12)))
 return f.gene>.002 and look.Magnitude>.05 and look.Unit*-f.gene or Vector3.zero
end
-- Each weapon and guard axis has its own standing feet: remembered from the real guard pose.
function M.homeKey(char)
 local tool=char and char:FindFirstChildOfClass("Tool")
 return (tool and tool.Name or "-")..tostring(char and char:GetAttribute("GardeDir"))
end
-- Share of the way travelled by an airborne foot. Peel off before travelling, and be still before the sole touches down.
local function travelled(u,lateral)
 local swing=u*u*(3-2*u)
 local ramp=.27
 local g=clamp((u-.04)/.87,0,1)
 local glide=if g<ramp then g*g/(2*ramp*(1-ramp)) elseif g>1-ramp then 1-(1-g)^2/(2*ramp*(1-ramp)) else (g-ramp*.5)/(1-ramp)
 return swing+(glide-swing)*lateral
end
-- Stopped in the middle of a flight of steps: one foot on the step above, the other on the step below.
-- looks = world facing of each foot, home = resting feet in root space, feet = where they are now.
-- Returns nil anywhere else (flat ground, slope, single kerb).
local function stairs(mc,cf,params,sol,looks,home,feet)
 if not params then return nil end
 local old=mc.marches8
 local look=cf.LookVector*flat
 if old and ((old.pos-cf.Position)*flat).Magnitude<.06 and old.look:Dot(look)>.98 and abs(old.pos.Y-cf.Y)<.3 then return old.feet end
 mc.marches8={pos=cf.Position,look=look}
 local base=V(cf.X,cf.Y+sol,cf.Z)
 local function height(p)
  local hit=workspace:Raycast(V(p.X,cf.Y-.7,p.Z),V(0,-4.4,0),params)
  return hit and hit.Normal.Y>.985 and hit.Position.Y-base.Y or nil
 end
 -- Which way is up?
 local grade=Vector3.zero
 for i=0,7 do
  local d=V(math.cos(i*math.pi/4),0,math.sin(i*math.pi/4))
  local h=height(base+d*.95)
  if not h then return nil end
  grade+=d*h
 end
 if grade.Magnitude<.6 then return nil end
 local up=grade.Unit
 local low=height(base-up*1.1)
 if not low then return nil end
 local riser=workspace:Raycast(base-up*1.1+V(0,low+.1,0),up*2.6,params)
 if not riser or abs(riser.Normal.Y)>.1 or (riser.Normal*flat).Unit:Dot(up)>-.7 then return nil end
 up=-(riser.Normal*flat).Unit
 -- Edges met while climbing under the body.
 local edges={}
 local last,lastS=height(base-up*1.4),-1.4
 if not last then return nil end
 for i=1,36 do
  local s=-1.4+i*.08
  local h=height(base+up*s)
  if not h then break end
  local rise=h-last
  if rise<-.1 or rise>1 then return nil end
  if rise>.1 then
   local a,b=lastS,s
   for _=1,3 do local m=(a+b)/2 local hm=height(base+up*m) if hm and hm-last>.05 then b=m else a=m end end
   edges[#edges+1]=(a+b)/2
  end
  last,lastS=h,s
 end
 if #edges<2 then return nil end
 local pick=1
 for i,e in edges do if abs(e-.05)<abs(edges[pick]-.05) then pick=i end end
 local e,nextE=edges[pick],edges[pick+1]
 -- The foot that is already ahead in the stance goes on the upper step.
 local function ahead(p) return p.L:Dot(up)-p.R:Dot(up) end
 local lead=ahead({L=cf:VectorToWorldSpace(home.L),R=cf:VectorToWorldSpace(home.R)})
 if abs(lead)<.25 then lead=ahead({L=feet.L-base,R=feet.R-base}) end
 local high=lead>0 and "L" or "R"
 local across=V(-up.Z,0,up.X)
 local res={high=high}
 for _,k in {"L","R"} do
  local l=looks[k]
  local size=abs(l:Dot(up))*.375+abs(l:Dot(across))*.25+.03
  local s
  if k==high then
   s=e+math.max(size,.42)
   if nextE then s=math.min(s,nextE-size) end
  else s=e-math.max(size,.42) end
  local t=cf:VectorToWorldSpace(home[k]):Dot(across)
  local w,n=foothold(base+up*s+across*t,l,cf,params,sol)
  res[k]={w=w,n=n,look=l}
 end
 local diff=res[high].w.Y-res[opposite(high)].w.Y
 if diff<.1 or diff>1.15 then return nil end
 mc.marches8.feet=res
 return res
end
function M.step(mc,cf,vel,dt,weight,sol,kind,char,home)
 if char and char:FindFirstChild("BouclierBras") and profiles[kind.."Shield"] then kind=kind.."Shield" end
 local pr=profiles[kind] or profiles.Fists
 local speed=vel.Magnitude
 -- V17: guard + Shift. At this speed a shuffle needs 7 or 8 tiny steps a second. The hips and feet turn towards the way we go,
 -- the chest keeps facing the opponent, and the legs take long running steps instead.
 local corps=cf
 local vite=smooth((speed-3.8)/1.3)
 -- V19: hard limit for every weapon, speed and direction: never more than about four steps a second.
 local CADENCE=.24
 do
  local pv=mc.pf
  local but=0
  if vite>0 and not (pv and pv.dash) then
   local d=vel.Unit
   if d.Z>.30 then mc.recule17=true elseif d.Z<.12 then mc.recule17=false end
   but=mc.recule17 and math.atan2(d.X,d.Z) or math.atan2(-d.X,-d.Z)
   but=clamp(but,-1.17,1.17)*vite
  end
  local t=mc.hanche17 or 0
  local pas=(but-t)*(1-math.exp(-dt*11))
  t+=clamp(pas,-dt*6,dt*6)
  if but==0 and abs(t)<.004 then t=0 end
  mc.hanche17=t
  if t~=0 then cf=cf*CFrame.Angles(0,t,0) vel=CFrame.Angles(0,-t,0)*vel end
 end
 local dir=speed>.05 and vel.Unit or Vector3.zero
 local side=abs(dir.X)
 local diag=2*side*abs(dir.Z)
 local back=dir.Z>0
 local period=(back and .30 or .29)*(1-side*side)+.255*side*side
 local rythme=pr[2]+(math.max(1,pr[2])-pr[2])*vite
 period=clamp(period*rythme*(1+.25*clamp(1-speed/4,0,1)),.11,.40)
 local spreadLimit=.74-.06*(back and diag or 0)+.22*vite
 period=math.min(period,spreadLimit/math.max(.1,abs(vel.X)),(1.60+.50*vite)/math.max(.1,abs(vel.Z)))
 local rap=kind=="Rapier" and vite<.5 -- the fencing stance (one foot always in front) only holds at fencing speed
 if rap then period=math.min(period,.65/math.max(1,abs(vel.Z))) end
 -- Keep a reserve for rounding to the next render frame. Pure strafe only.
 local lateral=smooth((side-.74)/.26)
 -- Isolate the shuffle from free walk, forward/back and the four diagonals.
 local drive=lateral*smooth((speed-.4)/1.35)
 local travel=.99
 -- V8.3: long, slower side steps. Same travel speed, about 40 % fewer steps.
 period+=lateral*(clamp(.285*pr[2]*(1+.10*clamp(1-speed/3,0,1)),.20,.36)-period)
 period=math.min(period,((1-lateral)*spreadLimit+lateral*travel)/math.max(.1,abs(vel.X)))
 period=math.max(period,CADENCE)
 local reach=abs(vel.X)*period
 local minSpan=.80-.09*lateral-.26*vite
 local maxSpan=1.84+.87*lateral+.62*diag*(1-lateral)+.3*vite
 local width=clamp(math.max(pr[1],minSpan+reach,0),minSpan+reach,math.max(minSpan+reach,maxSpan-reach))
 width+=lateral*(math.max(1.30,.72+reach)-width)-.24*vite
 local function angle(k) return rap and (k=="L" and 72 or -8) or -sign(k)*12-drive*(dir.X*10+sign(k)*2) end
 local pf=mc.pf
 if not pf or not pf.v8 or pf.kind~=kind then
  local params
  if char then params=RaycastParams.new() params.FilterDescendantsInstances={char} params.RespectCanCollide=true end
  pf={v8=true,kind=kind,params=params,delay=0,age=0,charge=.5,seq=0}
  for _,k in {"L","R"} do
   local foot=char and char:FindFirstChild(k=="L" and "LeftFoot" or "RightFoot")
   local point=foot and foot.CFrame*V(0,-foot.Size.Y/2,0) or cf*(home and home[k] or V(sign(k)*width/2,0,sign(k)*.18))
   pf[k]=newFoot(k,point,cf,params,sol,angle(k))
  end
  mc.pf=pf
 end
 local a=mc.appui
 if not a or a.owner~=pf then
  a={owner=pf,phase={},charge={},u={},ancre={},seq=0}
  mc.appui=a
 end
 pf.side=drive pf.vite=math.max(vite,(pf.vite or 0)-dt*1.5) -- stays a while after a stop or a change of side
 local neuf=pf.age==0 and pf.seq==0 and not pf.last and not pf.vu pf.vu=true
 local ratio=clamp(pr[4]+(.16-pr[4])*side^4-.04*lateral,.145-.03*lateral,.25)
 ratio+=(.05-ratio)*vite
 local function target(k,left)
  local s=sign(k)
  local other=cf:PointToObjectSpace(pf[opposite(k)].w)
  local t=left+.5*period*(1+ratio)
  local x=s*width*.5+vel.X*t
  -- Limit only the landing site of the airborne foot.
  x=other.X+s*clamp(s*(x-other.X),minSpan,maxSpan)
  if lateral>0 then
   -- Keep the landing under the body when the direction flips mid step.
   local rel=s*(x-vel.X*left)
   x+=s*(clamp(rel,math.min(rel,.30),1.42)-rel)*lateral
  end
  -- Offset the guard foot in depth. The rear leg stays behind when reversing.
  local z=vel.Z*t-.085+s*(.035+.055*side+.052*lateral)*(1-diag)
  -- V13 (J04): no two steps land on exactly the same spot.
  local al=pf[k].alea
  if al then x+=al.x*(1-.5*lateral) z+=al.z end
  z+=s*.171*drive
  if rap then
   z=vel.Z*t-.09+(k=="L" and .37 or -.37)+.34*smooth(vel.Z/2.2)
   z=other.Z-s*math.max(.70,s*(other.Z-z))
  end
  return foothold(cf*V(x,0,z),yaw(cf,angle(k)).LookVector,cf,pf.params,sol)
 end
 -- V10.8: guard raised while walking. The foot that carries the body stays where it is; the foot in the air
 -- finishes its own step towards its guard place (it used to be slammed down while the carrying foot lifted).
 if rap and neuf and char and speed<2.5 then
  -- V12: rapier setting off: each foot keeps the heading it has on screen until its own first step (the right one used to spin 38 to 47 degrees in one frame).
  pf.fondu=.25
  for _,k in {"L","R"} do
   local foot=char:FindFirstChild(k=="L" and "LeftFoot" or "RightFoot")
   local look=foot and foot.CFrame.LookVector*flat
   if look and look.Magnitude>.3 then pf[k].rot=lay(CFrame.lookAt(Vector3.zero,look),select(2,floorPoint(pf[k].w,cf,pf.params,sol))) end
  end
 end
 if neuf and char and speed>1 and not rap then
  local pose={} pf.fondu=.35
  for _,k in {"L","R"} do
   local foot=char:FindFirstChild(k=="L" and "LeftFoot" or "RightFoot")
   if foot then
    local p=foot.CFrame*V(0,-foot.Size.Y/2,0)
    local look=foot.CFrame.LookVector
    pose[k]={p=p,h=p.Y-pf[k].w.Y,pitch=math.asin(clamp(look.Y,-1,1))}
    if (look*flat).Magnitude>.3 then pf[k].rot=lay(CFrame.lookAt(Vector3.zero,look*flat),select(2,floorPoint(p,cf,pf.params,sol))) end
   end
  end
  if pose.L and pose.R then
   local k=pose.L.h>pose.R.h and "L" or "R"
   local f,q=pf[k],pose[k]
   -- The parts have already been carried by this frame's body motion: a planted foot goes back to its real spot.
   local b=pf[opposite(k)]
   -- (V13: the part is now drawn exactly where the foot stands, nothing to take back.)
   b.w=floorPoint(b.w,cf,pf.params,sol)
   local way=cf:VectorToWorldSpace(dir)
   local ahead=((q.p-pose[opposite(k)].p)*flat):Dot(way)
   if q.h>.06 then
    local u=clamp(.5+ahead/1.9,.12,.72)
    f.duration=math.max(.12,period*(1-ratio))
    -- Already reaching far ahead: it lands right there instead of being pulled back under the hip.
    local pose_la=ahead>.8
    if pose_la then u=.83 f.duration=math.max(.30,f.duration) end
    f.time=u*f.duration f.u=u pf.entree=true
    local spot,n=target(k,f.duration-f.time)
    if pose_la then spot,n=floorPoint(q.p,cf,pf.params,sol) end
    local s=travelled(u,lateral)
    -- The sole is tilted: find the flat spot it swings over, so the first frame shows the foot exactly where it was.
    local e=V(0,0,q.pitch>0 and HZ or -HZ)
    local off=f.rot:VectorToWorldSpace(e-CFrame.Angles(q.pitch,0,0):VectorToWorldSpace(e))
    local here=V(q.p.X-off.X,f.w.Y,q.p.Z-off.Z)
    f.goal=spot f.hold=spot f.gy=spot.Y
    f.from=V((here.X-spot.X*s)/(1-s),here.Y,(here.Z-spot.Z*s)/(1-s))
    f.startRot=f.rot f.endRot=lay(yaw(cf,angle(k)),n)
    f.clear=math.max(0,q.h-off.Y-pr[3]*(1.45-.85*lateral)*math.sin(math.pi*u)^2)
    f.pitch=q.pitch f.open=sign(k)*dir.X>0 f.strength=drive f.v0=speed f.brake=nil
    pf.active=k pf.last=opposite(k) pf.dir=dir pf.ratio=ratio
    pf.charge=k=="L" and 0 or 1
   else
    -- Both feet down: the one behind leaves first.
    pf.next=ahead<0 and k or opposite(k)
   end
  end
 end
 -- New landing spot for the airborne foot: height and slope follow it.
 local function aim(f,k,spot,n)
  if f.hold and (f.u or 0)>.68 and abs(f.hold.Y-pf[opposite(k)].w.Y)>.05 then return end
  f.hold=spot f.endRot=f.endRot:Lerp(lay(yaw(cf,angle(k)),n),1-math.exp(-dt*36))
 end
 pf.age+=dt
 -- V8.5: quick guard slide (side step, dash, lunge). The body outruns any step, so the
 -- legs travel with it: lead foot reaches, rear foot pushes, then the lead foot plants and brakes.
 -- V18: only a burst of speed is a slide. Raising the guard out of a run used to start one, and guard + Shift (7.4) never let it end.
 pf.allure=pf.allure or math.min(speed,8)
 pf.allure+=(speed-pf.allure)*(1-math.exp(-dt*(pf.dash and 14 or 6)))
 if speed<=8 then pf.lance=nil end
 if speed>8 and not pf.dash and not pf.lance and pf.age>.12 and speed-pf.allure>2 then
  pf.lance=true -- one slide per burst
  local lead=side>.45 and (dir.X>0 and "R" or "L") or (back and "R" or "L")
  pf.dash={dir=dir,lead=lead,rel={}}
  for _,k in {"L","R"} do pf.dash.rel[k]=cf:PointToObjectSpace(pf[k].w)*flat end
 end
 local slide=pf.dash
 if slide then
  if speed>8 then slide.dir=dir end
  local push=smooth((speed-2)/9)
  for _,k in {"L","R"} do
   local s=sign(k)
   local f=pf[k]
   local want=V(s*.58,0,s*.24)+slide.dir*(k==slide.lead and .62 or -.62)*push
   slide.rel[k]=slide.rel[k]:Lerp(want,1-math.exp(-dt*30))
   local r=slide.rel[k]
   local n
   f.w,n=floorPoint(cf*r,cf,pf.params,sol)
   f.rot=f.rot:Lerp(lay(yaw(cf,angle(k)),n),1-math.exp(-dt*20))
   f.u=0 f.pitch=0 f.roll=0 f.strength=0 f.since=9
   f.sole=f.w+V(0,push*(k==slide.lead and .10 or .05),0)
   a.ancre[k]=CFrame.new(f.sole)*f.rot
   a.phase[k]="vol" a.u[k]=0
  end
  local tail=opposite(slide.lead)
  pf.charge+=((slide.lead=="L" and 1 or 0)-pf.charge)*(1-math.exp(-dt*12))
  a.charge.L=pf.charge a.charge.R=1-pf.charge a.porteur=slide.lead
  local ease=1-math.exp(-dt*16)
  pf.sway=(pf.sway or 0)*(1-ease)
  pf.bob=(pf.bob or 0)+(-.20-(pf.bob or 0))*ease
  pf.turn=(pf.turn or 0)+(-slide.dir.X*12-(pf.turn or 0))*ease
  pf.active=nil pf.low=1 pf.wave=0 pf.side=0
  slide.t=(slide.t or 0)+dt
  if speed<6 or slide.t>.6 or (slide.t>.15 and speed<9 and abs(speed-pf.allure)<.9) then
   -- Hand back to the normal steps: lead foot is down, the rear one closes the stance.
   for _,k in {"L","R"} do pf[k].sole=pf[k].w a.ancre[k]=CFrame.new(pf[k].w)*pf[k].rot end
   pf.dash=nil pf.last=slide.lead pf.next=tail pf.delay=0 pf.double=.01 pf.dir=dir
   pf[slide.lead].duration=.15 pf[slide.lead].time=.15 pf[slide.lead].open=side>.3 pf.ratio=ratio
  end
  local function rel(k) local p=corps:PointToObjectSpace(pf[k].sole) return V(p.X,sol+pf[k].sole.Y-pf[k].w.Y,p.Z) end
  return rel("L"),0,rel("R"),0,pf.sway,pf.bob,pf.turn+math.deg(mc.hanche17 or 0)*.42
 end
 -- Safety: never keep a contact that the leg cannot reach any more.
 for _,k in {"L","R"} do
  local f=pf[k]
  local p=cf:PointToObjectSpace(f.w)*flat
  -- V19: a foot left too far behind leaves the ground and is carried along, instead of forcing a hurried little step.
  if k~=pf.active and p.Magnitude>1.62 then
   f.w=floorPoint(cf*(p.Unit*1.62),cf,pf.params,sol)
   f.leve=math.min(.24,(f.leve or 0)+dt*2.4)
  else f.leve=math.max(0,(f.leve or 0)-dt*2.4) end
 end
 -- The first step after a change of side is shorter, then the long stride resumes.
 if (pf.way or dir.X)*dir.X<0 then pf.flip=.25 end
 if abs(dir.X)>.3 then pf.way=dir.X end
 if speed>.4 then
  if pf.course and pf.course:Dot(dir)<-.15 then pf.flip=.25 end
  pf.course=dir
 end
 pf.flip=math.max(0,(pf.flip or 0)-dt)
 a.reception=nil
 local recents=0
 pf.poses=pf.poses or {}
 for i=#pf.poses,1,-1 do if pf.age-pf.poses[i]>.70 then table.remove(pf.poses,i) else recents+=1 end end
 -- Several landings just happened (quick changes of direction): the next steps take their full time.
 local function tenue(d) return math.max(d,recents>=3 and .27 or recents==2 and .22 or .17) end
 if pf.active then
  local k=pf.active
  local f=pf[k]
  f.time+=dt
  do
   -- The other leg is running out of reach: land sooner, so it can leave on time.
   local far=-cf:PointToObjectSpace(pf[opposite(k)].w):Dot(dir)
   local due=((rap and 1.15 or .95)+(1.40-.95)*lateral+.40*vite-far)/math.max(1,speed)
   -- Turning while stepping can also carry the planted foot away from its own hip.
   local p=cf:PointToObjectSpace(pf[opposite(k)].w)*flat-V(-sign(k)*.3125,0,0)
   if p.Magnitude>1.15+.35*vite and not (pf.entree and p:Dot(dir)>0) then due=math.min(due,(1.35+.35*vite-p.Magnitude)/math.max(1,speed)) end
   local remain=f.duration-f.time
   if recents<3 and remain>due and remain>.02 then f.time+=math.min(dt*.6,remain-math.max(due,.01)) end -- (V19: 1.4 made a whole step last 0.07 s)
  end
  local u=clamp(f.time/f.duration,0,1)
  if speed>1 and pf.dir:Dot(dir)<.52 and u>.45 and pf.age>dt and (f.goal-cf.Position):Dot(cf:VectorToWorldSpace(dir))<-.2 then
   -- Avoid planting behind the hip after a late reversal / a long render frame.
   local corrected,n=target(k,math.max(0,f.duration-f.time))
   aim(f,k,corrected,n)
   local diff=(corrected-f.goal)*flat
   f.goal+=diff*math.min(1,math.max(.02,dt*4)/math.max(.001,diff.Magnitude))
  end
  if not f.brake and f.v0 and f.v0>1.5 and speed<f.v0*.6 then
   -- The body is stopping while this foot is in the air: bring it down close, not at full stride.
   f.brake=true
   if u>.62 then
    -- Give the foot time to come back, starting from exactly where it is now.
    f.time=f.duration*.62 u=.62
    local s=travelled(u,lateral)
    local from=(f.w-f.goal*s)/(1-s)
    f.from=V(from.X,f.from.Y,from.Z) f.rebase=f.w.Y
   end
  end
  if f.brake then
   local desired,n=target(k,math.max(0,f.duration-f.time))
   aim(f,k,desired,n)
   f.goal=f.goal:Lerp(desired,1-math.exp(-dt*30))
  elseif u<.82 and speed>.35 then
   local desired,n=target(k,f.duration-f.time)
   aim(f,k,desired,n)
   f.goal=f.goal:Lerp(desired,(1-math.exp(-dt*36))*(1-smooth((u-.48)/.34)))
  end
  f.u=u
  -- Shorter dwell at maximum spread; the planted foot is never adjusted.
  local ground=f.hold and f.hold.Y or f.goal.Y
  if f.hold and u>=.6 and (abs(ground-f.from.Y)>.05 or abs(ground-pf[opposite(k)].w.Y)>.05) then
   f.goal=f.goal:Lerp(f.hold,math.max(1-math.exp(-dt*36),smooth((u-.6)/.3)))
  end
  f.gy=(f.gy or ground)+(ground-(f.gy or ground))*(1-math.exp(-dt*30))
  local top=f.gy+(ground-f.gy)*smooth((u-.6)/.38)
  f.w=f.from:Lerp(f.goal,travelled(u,lateral))
  -- Going up, the foot rises before it travels. Going down, it travels before it sinks.
  local climb=top-f.from.Y
  local share=climb>0 and smooth(u/.6) or smooth((u-.26)/.70)
  if f.rebase then
   if share<.9 then f.from=V(f.from.X,(f.rebase-top*share)/(1-share),f.from.Z) climb=top-f.from.Y end
   f.rebase=nil
  end
  f.w=V(f.w.X,f.from.Y+climb*share,f.w.Z)
  f.rot=f.startRot:Lerp(f.endRot,smooth(u))
  if u>=1 then
   pf.active=nil pf.last=k pf.next=opposite(k)
   pf.delay=f.duration*pf.ratio/(1-pf.ratio)-(f.time-f.duration)
   pf.double=f.duration*pf.ratio/(1-pf.ratio)
   pf.entree=nil pf.seq+=1 a.reception=k a.seq=pf.seq pf.poses[#pf.poses+1]=pf.age
   f.since=0 pf.hit=0 pf.hitK=smooth((f.v0 or 0)/3)
   f.u=0
  end
 else pf.delay-=dt end
 if not pf.active and pf.delay<=0 and speed>.40 then
  local lead=side>.60 and (dir.X>0 and "R" or "L") or ((back~=rap) and "R" or "L")
  local k=pf.rescue or pf.next or lead
  if not pf.rescue and pf.dir and pf.dir:Dot(dir)<-.15 then
   local function score(j) return ((target(j,0)-pf[j].w)*flat).Magnitude end
   k=score("L")>score("R") and "L" or "R"
  end
  if lateral>0 and pf.next and not rap then
   -- After a change of side, push off from the outer leg and bring it back first,
   -- as long as the leading foot is still in front of the body.
   local way=dir.X>0 and 1 or -1
   local trail,front=way>0 and "L" or "R",way>0 and "R" or "L"
   if -way*cf:PointToObjectSpace(pf[trail].w).X>1.0 and way*cf:PointToObjectSpace(pf[front].w).X>.35 then k=trail end
  end
  if lateral==0 and pf.next and not rap and (pf.flip or 0)>0 then
   -- Same idea for forward / back reversals: gather the leg left behind.
   local function ahead(j) return cf:PointToObjectSpace(pf[j].w):Dot(dir) end
   local trail=ahead("L")<ahead("R") and "L" or "R"
   if ahead(trail)<-.45 then k=trail end
  end
  pf.rescue=nil
  local f=pf[k]
  do
   local q=(irregulier[kind] or 1)*smooth((speed-1)/1.5)
   f.alea={x=hasard:NextNumber(-.035,.035)*q,z=hasard:NextNumber(-.04,.04)*q,d=1+hasard:NextNumber(-.05,.05)*q,h=1+hasard:NextNumber(-.12,.12)*q}
  end
  f.from=f.w f.startRot=f.rot f.endRot=yaw(cf,angle(k))
  f.time=clamp(-pf.delay,0,math.min(dt,.024))
  if not pf.next then f.time=0 end
  -- Spend slightly longer opening the stance than bringing the other foot in.
  -- Opposite offsets keep the same total duration for the two steps.
  f.open=sign(k)*dir.X>0
  f.strength=drive
  local bias=if f.open then .07 else -.07
  f.duration=math.max(.065,period*(1+bias*lateral)*(1-ratio)*(pf.next and 1 or 1-.30*lateral)*(1-.5*clamp((pf.flip or 0)/.25,0,1)))
  if lateral<1 and not rap and (not pf.last or (pf.flip or 0)>0) then
   -- Setting off or reversing: a quick first step, before the pushing leg runs out of reach.
   local far=-cf:PointToObjectSpace(pf[opposite(k)].w):Dot(dir)
   local cap=clamp((.97-far)/math.min(5.4,speed+3.5),.09,.4)
   f.duration=math.min(f.duration,cap+(f.duration-cap)*lateral)
  end
  f.duration=tenue(f.duration*f.alea.d)
  local spot,n=target(k,f.duration-f.time)
  f.goal=spot f.hold=spot f.gy=spot.Y f.clear=f.leve or 0 f.leve=0 f.endRot=lay(f.endRot,n)
  f.v0=speed f.brake=nil
  pf.active=k pf.dir=dir pf.ratio=ratio
 end
 -- Standing still with the feet left in mid stride: gather them at once, one at a time.
 pf.rest=speed<.35 and (pf.rest or 0)+dt or 0
 pf.gather=nil
 local steps
 if pf.rest>.06 and char then
  local known=mc.home8 and mc.home8[M.homeKey(char)]
  local rest=known or rap and {L=V(-.45,0,.4),R=V(.45,0,-.4)} or {L=V(-pr[1]*.5,0,-.28),R=V(pr[1]*.5,0,.28)}
  steps=stairs(mc,cf,pf.params,sol,{L=yaw(cf,rap and 72 or 12).LookVector,R=yaw(cf,rap and -8 or -12).LookVector},rest,{L=pf.L.w,R=pf.R.w})
 end
 if steps then
  local gL,gR=(steps.L.w-pf.L.w).Magnitude,(steps.R.w-pf.R.w).Magnitude
  pf.gather=pf.rest<1.6 and (pf.active~=nil or math.max(gL,gR)>.1)
  if not pf.active and math.max(gL,gR)>.1 then
   local k=gL>gR and "L" or "R"
   local f=pf[k]
   f.from=f.w f.startRot=f.rot f.endRot=lay(CFrame.lookAt(Vector3.zero,steps[k].look),steps[k].n)
   f.time=0 f.duration=tenue(.25+.16*math.min(1,abs(steps[k].w.Y-f.w.Y))) f.goal=steps[k].w f.hold=f.goal f.gy=f.goal.Y f.clear=0
   f.open=false f.strength=0 f.v0=nil f.brake=nil
   pf.active=k pf.dir=dir pf.ratio=ratio
  end
 end
 if not steps and pf.rest>0 and pf.rest<.9 and not rap then
  local spread=((pf.L.w-pf.R.w)*flat).Magnitude
  local at=char and mc.home8 and mc.home8[M.homeKey(char)]
  pf.gather=pf.active~=nil or spread>(at and ((at.L-at.R)*flat).Magnitude or pr[1]*1.1)+.35
 end
 if not steps and not pf.active and pf.rest>.10 and not rap then
  local held=mc.hold8
  local known=not held and char and mc.home8 and mc.home8[M.homeKey(char)]
  local function gap(k) return (cf*(known and known[k] or V(sign(k)*pr[1]*(held and .54 or .5),0,sign(k)*(held and .32 or .24)))-pf[k].w)*flat end
  local k=gap("L").Magnitude>gap("R").Magnitude and "L" or "R"
  local d=gap(k)
  -- Turning on the spot in a held guard: the feet follow the body, one after the other.
  if held and d.Magnitude<=.2 then
   for _,j in {"L","R"} do if pf[j].rot.LookVector:Dot(yaw(cf,-sign(j)*12).LookVector)<.90 then k=j d=gap(j) held="turn" break end end
  end
  -- Without a remembered stance, only undo a stride that is clearly too long.
  if held=="turn" or d.Magnitude>(held and .2 or (known or not char) and .24 or .75) then
   local f=pf[k]
   f.from=f.w f.startRot=f.rot f.endRot=yaw(cf,-sign(k)*12)
   f.time=0 f.duration=tenue(.20)
   local spot,n=foothold(f.w+d,f.endRot.LookVector,cf,pf.params,sol)
   f.goal=spot f.hold=spot f.gy=spot.Y f.clear=0 f.endRot=lay(f.endRot,n)
   f.open=false f.strength=0 f.v0=nil f.brake=nil
   pf.active=k pf.dir=dir pf.ratio=ratio
  end
 end
 local u=pf.active and pf[pf.active].u or 0
 local transfer=smooth(1-math.max(0,pf.delay)/math.max(pf.double or .01,.001))
 local targetCharge=pf.charge
 if pf.active then targetCharge=pf.active=="L" and 0 or 1
 elseif pf.last then targetCharge=pf.last=="L" and transfer or 1-transfer end
 pf.charge+=clamp(targetCharge-pf.charge,-dt/.033,dt/.033)
 a.charge.L=pf.charge a.charge.R=1-pf.charge
 a.porteur=pf.active and opposite(pf.active) or "LR"
 a.period=period
 -- Heel to toe. fz: +1 forward, -1 backward, eased so a change of direction never snaps the foot.
 pf.fz=(pf.fz or 0)+(-dir.Z*smooth(speed/2.2)-(pf.fz or 0))*(1-math.exp(-dt*13))
 pf.fx=(pf.fx or 0)+(drive-(pf.fx or 0))*(1-math.exp(-dt*13))
 local fz=rap and pf.fz*.45 or pf.fz
 local off=fz>0 and -(31+14*vite)*fz or -14*fz
 local down=fz>0 and 16*fz or 14*fz
 -- V12: daggers land softly on the front of the foot instead of the heel.
 local felin=kind=="Dagger"
 if felin then down=-9*abs(fz) end
 local toGo=math.huge
 if pf.active then local s=pf[pf.active] toGo=math.max(0,s.duration-s.time)+s.duration*pf.ratio/(1-pf.ratio)
 elseif pf.last then toGo=math.max(0,pf.delay) end
 local pied=char and char:FindFirstChild("LeftFoot")
 local taille=pied and pied.Size.Y or .35
 for _,k in {"L","R"} do
  local f=pf[k]
  f.since=(f.since or 9)+dt
  local flying=k==pf.active
  a.phase[k]=flying and "vol" or (not pf.active and (pf.last==k and "reception" or "poussee") or "appui")
  a.u[k]=pf.active and u or transfer
  if not flying or not a.ancre[k] then a.ancre[k]=CFrame.new(f.w)*f.rot end
  local arc=math.sin(math.pi*u)^2
  local style=f.strength or 0
  local lift=flying and pr[3]*(1.45-.85*lateral+.9*vite)*arc*(f.alea and f.alea.h or 1) or 0
  if flying and style>0 then
   -- Leading shoe rises just enough to clear the ground. The other skims it.
   lift=lift*(1-style)+style*pr[3]*(f.open and .80 or .50)*arc*(1+(f.open and .40 or -.25)*(.5-u))
  end
  local push,land,extra=0,0,0
  if flying then
   push=1-smooth(u/.5)
   land=smooth((u-.55)/.4)
   extra=fz>0 and (felin and -7 or -15)*fz*math.sin(math.pi*clamp(u/.5,0,1)) or 0
  else
   land=1-smooth(f.since/(.30*period))
   if pf.active or k~=pf.last then push=1-smooth(toGo/(.44*period)) end
  end
  local pitch=math.rad(off*push+down*land+extra)
  if flying then pitch+=math.rad(f.open and 4 or -3)*style*arc end
  local roll=rap and 0 or math.rad(sign(k)*pf.fx*((sign(k)*dir.X<0 and 7.5 or 0)*push+(sign(k)*dir.X>0 and 6 or 0)*land))
  -- A cut-short step must not snap the ankle.
  local most=math.rad(600)*dt
  pitch=(f.pitch or 0)+clamp(pitch-(f.pitch or 0),-most,most)
  f.sole=tilt(f,pitch,roll,lift+(not flying and f.leve or 0)) f.rolled=true
  if flying and not rap then f.sole+=cf.LookVector*(k=="L" and .044 or -.044)*style*arc end
  if flying and pf.params then
   -- Clear the edges between the two contacts.
   local need=0
   local rot=f.rot*CFrame.Angles(f.pitch,0,f.roll)
   local way=(f.goal-f.from)*flat
   way=way.Magnitude>.1 and way.Unit*.16 or Vector3.zero
   for _,z in {-.39,.39} do
    local e=f.sole+rot:VectorToWorldSpace(V(0,0,z))
    need=math.max(need,floorPoint(e,cf,pf.params,sol).Y-e.Y+.02,floorPoint(e+way,cf,pf.params,sol).Y-e.Y+.02-abs(f.rot.UpVector:Dot(way)))
   end
   if need<.05 then need=0 end
   f.clear=math.min(math.max(need,(f.clear or 0)*math.exp(-dt*12)),(f.clear or 0)+dt*7)
   f.sole+=V(0,f.clear*(1-smooth((u-.88)/.12)),0)
  end
  if pf.params then f.sole+=recul(f,f.sole,f.rot*CFrame.Angles(f.pitch,0,f.roll),V(.5,taille,.75),cf,pf.params,sol,dt) end
 end
 local blend=1-math.exp(-dt*19)
 -- Pelvis follows the supporting side, with a small bias toward travel.
 -- Root.X = -0.115 * sway. Lead the support transfer, not the airborne leg.
 local sway=(1-2*pf.charge)*((1-lateral)*math.sin(math.pi*u)+lateral*.84)-dir.X*lateral*.32
 local support=pf.active and -sign(pf.active)*math.cos(math.pi*(u-.30)) or 1-2*pf.charge
 -- One continuous wave over the two steps: push off, glide, land wide, gather.
 local cycle=pf.wave or 0
 if pf.last or pf.active then
  local f=pf[pf.active or pf.last]
  local rest=f.duration*pf.ratio/(1-pf.ratio)
  local p=pf.active and f.time/(f.duration+rest) or (f.duration+rest-math.max(0,pf.delay))/(f.duration+rest)
  cycle=math.pi*(clamp(p,0,1)+(f.open and 0 or 1))
  pf.wave=cycle
 end
 local glideX=-dir.X*1.35*math.sin(cycle-.25)
 sway+=drive*(-glideX-.25*dir.X-sway)
 pf.sway=(pf.sway or 0)+(sway-(pf.sway or 0))*blend
 -- Lowest when the legs are open, highest as they pass. Side steps use their own wave below.
 local stride=(1-lateral)*smooth(speed/3)
 -- V12: daggers glide, the head stays level; the other weapons keep their full rise and fall.
 local calme12=felin and .22 or 1
 local bob=-.051-.028*(weight-1)-calme12*(.034-.028*lateral)*(1-stride)*math.cos(2*math.pi*(u-.22))
 bob-=stride*(.135+.05*diag+calme12*.075*math.cos(2*math.pi*u))
 -- V13: stand taller as the legs pass each other, back down when they open.
 bob+=stride*(haut[kind] or .08)*(1-.35*math.cos(2*math.pi*u))
 bob+=lateral*.45*(haut[kind] or .08)*smooth(speed/3)
 -- Stay low through the instant of zero speed in a change of side.
 pf.low=math.max(drive,(pf.low or lateral)-dt*2.2)
 pf.bob=pf.bob or math.min(-.12,-.135*lateral)
 local gen=genoux[kind] or .17
 bob+=stride*gen
 bob+=pf.low*((rap and .30 or .7*gen)-.18-.085*(1-calme12*math.cos(cycle-.35))-.03*(weight-1)-bob)
 -- V17: long steps open the legs more, so the hips sit lower (more so backwards, where the heel cannot peel off).
 bob-=vite*(.09+.11*smooth(dir.Z/.5))
 -- Weight acceptance: a short dip just after each landing, deeper with a heavy weapon.
 if pf.hit then
  pf.hit+=dt
  local q=pf.hit/.065
  bob-=(rap and .040*weight*weight or .7*(creux[kind] or .055))*(pf.hitK or 0)*q*math.exp(1-q)*(felin and .5 or 1)
  if pf.hit>.5 then pf.hit=nil end
 end
 pf.bob=(pf.bob or 0)+(bob-(pf.bob or 0))*blend
 -- V11 (T10): setting off from a standstill, the knees load for an instant while the body already moves.
 if speed<.3 then pf.calme=(pf.calme or 0)+dt
 elseif speed>.45 then
  if not rap and ((neuf and speed<2.5) or (pf.calme or 0)>.15) then pf.charge10=0 pf.raccord=true pf.fondu=math.max(pf.fondu or 0,.25) end
  pf.calme=0
 end
 local creuse=0
 if pf.charge10 then
  pf.charge10+=dt
  local q=pf.charge10/.07
  creuse=(.03+.55*(creux[kind] or .055))*q*q*math.exp(2-2*q)
  if pf.charge10>.45 then pf.charge10=nil end
 end
 -- V11: where we are in the two steps (0 to .5 = left foot, .5 to 1 = right foot). The arms follow it.
 if pf.active or pf.last then
  local k=pf.active or pf.last
  local f=pf[k]
  local rest=f.duration*pf.ratio/(1-pf.ratio)
  local p=pf.active and f.time/(f.duration+rest) or (f.duration+rest-math.max(0,pf.delay))/(f.duration+rest)
  pf.pas11=(k=="R" and .5 or 0)+.5*clamp(p,0,1)
  pf.arriere11=dir.Z>.3
 end
 local turn=-dir.X*(8+3*lateral+diag*(back and 11 or 18))
 turn-=drive*dir.X*5
 pf.turn=(pf.turn or 0)+(turn-(pf.turn or 0))*blend
 local function pose(k)
  local f=pf[k]
  local p=corps:PointToObjectSpace(f.sole)
  return V(p.X,sol+f.sole.Y-f.w.Y,p.Z)
 end
 return pose("L"),pf.L.pitch,pose("R"),pf.R.pitch,pf.sway,pf.bob-creuse,pf.turn+math.deg(mc.hanche17 or 0)*.42
end

-- Two-bone solve on the final joint frames, without scaling the rig.
local function frame(axis,pole)
 local y=-axis.Unit
 local x=pole:Cross(y)
 if x.Magnitude<.001 then return nil end
 x=x.Unit
 return CFrame.fromMatrix(Vector3.zero,x,y,x:Cross(y))
end
-- Pelvis on uneven ground, shared by moving and standing feet.
local hips=setmetatable({},{__mode="k"})
function M.finish(char,root,mc,C,chain,blend)
 local pf=mc.pf
 local a=mc.appui
 if not pf or not pf.v8 or not a or a.owner~=pf then return false end
 local now=os.clock()
 local hp=hips[char]
 -- V16: also after a teleport or while the solve is invisible: an old pelvis height made both feet sink at the next start.
 if blend<=.005 then hips[char]=nil return true end
 if not hp or now-hp.t>.12 or abs(root.Position.Y-hp.y)>1.2 or ((root.Position-(hp.ou or root.Position))*flat).Magnitude>3 then hp={t=now-.016,y=root.Position.Y,drop=0,k=0,lean=Vector3.zero} hips[char]=hp end
 local dt=math.max(now-hp.t,.001)
 hp.t=now hp.ou=root.Position
 hp.dtm=(hp.dtm or dt)+(math.min(dt,.05)-(hp.dtm or dt))*.15
 -- V15: more room for the joints during the first quarter second on a relief, or the foot sinks while the body starts moving.
 if pf.ground and hp.sur~=pf then hp.sur=pf hp.surT=now elseif not pf.ground then hp.sur=nil end
 hp.neuf=pf.ground and (now-(hp.surT or 0)<.25 or (hp.lentT and now-hp.lentT<.45)) or false
 if (root.AssemblyLinearVelocity*flat).Magnitude<.6 then hp.lentT=now end
 hp.k+=(((pf.perch or pf.ground or char:GetAttribute("Guarding")) and 1 or 0)-hp.k)*(1-math.exp(-dt*10))
 -- The capsule climbs steps by jerks: the body follows more smoothly.
 -- It keeps up with a steady climb or descent, and only absorbs the jerks.
 local rise=clamp((root.Position.Y-(hp.ry or root.Position.Y))/dt,-14,14)
 hp.ry=root.Position.Y
 hp.v=(hp.v or 0)+(rise-(hp.v or 0))*(1-math.exp(-dt*9))
 hp.y+=hp.v*dt*smooth(((root.AssemblyLinearVelocity*flat).Magnitude-6.5)/6)
 hp.y+=(root.Position.Y-hp.y)*(1-math.exp(-dt*13))
 local shift=clamp(hp.y-root.Position.Y,-.35,.35)*hp.k-hp.drop*hp.k
 -- V11: setting off in guard, the pelvis starts from the height on screen (it used to hop up 0.06 in three frames).
 local anyC=C.L or C.R
 if pf.raccord and anyC then
  local seen=root.CFrame:PointToObjectSpace(char.LowerTorso.Position).Y
  pf.raccord=nil pf.haut=clamp(seen-root.CFrame:PointToObjectSpace(anyC.LT.Position).Y,-.2,.2)
 end
 if pf.haut then
  shift+=pf.haut
  pf.haut*=math.exp(-dt*6.5)
  if abs(pf.haut)<.002 then pf.haut=nil end
 end
 local sansPli=shift+hp.drop*hp.k -- hip offset before any knee bend, to measure the need for one
 -- V14: on steps the hips sank and rose by 0.1 to 0.2 from one frame to the next. Their height in the world now moves like
 -- a damped weight that already knows the average speed of the climb, so it does not trail behind.
 do
  local ici=root.Position.Y+(M.avance and M.avance.Y or 0)
  local vise=ici+shift
  local rude=pf.perch and 1 or smooth(abs(hp.v)/1.2)
  hp.rude=math.max(rude,(hp.rude or 0)-dt*2)
  if not hp.wy or abs(vise-hp.wy)>.7 or hp.rude<=0 then hp.wy=vise hp.wv=hp.v end
  local w=13
  local n=2
  for _=1,n do
   local h=math.min(dt,.05)/n
   hp.wv+=(w*w*(vise-hp.wy)+2*w*(hp.v-hp.wv))*h
   hp.wy+=hp.wv*h
  end
  shift+=(hp.wy-vise)*hp.rude*hp.k
 end
 local wanted=0
 -- On two steps, the body settles between its feet.
 local lean=pf.perch and ((pf.L.w+pf.R.w)*.5-root.Position)*flat*.6 or Vector3.zero
 if lean.Magnitude>.32 then lean=lean.Unit*.32 end
 hp.lean=hp.lean:Lerp(lean,1-math.exp(-dt*8))
 local function level(k) local f=pf[k] return (k==pf.active and f.hold or f.w).Y end
 local uneven=smooth((abs(level("L")-level("R"))-.03)/.1)
 local goals={}
 local excess=0
 local far
 for k,c in C do
  local f=pf[k]
  local foot=c.ma.Part1
  local rot=f.rot*CFrame.Angles(f.pitch,0,f.roll or 0)
  local contact=if pf.active==k or f.rolled then f.sole else a.ancre[k].Position
  local ankle=contact+rot*(V(0,foot.Size.Y/2,0)+c.ma.C1.Position)
  local hip=(c.LT*c.mh.C0).Position+V(0,shift,0)+hp.lean
  local l1=(c.mk.C0.Position-c.mh.C1.Position).Magnitude
  local l2=(c.ma.C0.Position-c.mk.C1.Position).Magnitude
  if math.min(l1,l2)<.01 then return false end
  goals[k]={ankle,rot,l1,l2}
  -- Keep the knees bent when one foot stands, or is about to stand, below the other.
  if uneven>0 then
   local reach=ankle-hip
   local w=uneven
   if k==pf.active then
    reach+=((f.hold or f.w)-f.w)*(pf.ground and (f.u or 1) or smooth((f.u or 1)/.75))
    w*=smooth(((f.u or 1)-(pf.ground and .10 or 0))/.40)
   end
   if f.weight then w*=f.weight end
   local len=(l1+l2)*(pf.ground and .965 or pf.kind=="Rapier" and .93 or .945)
   local span=(reach*flat).Magnitude
   wanted=math.max(wanted,(-(reach.Y+shift-sansPli)-math.sqrt(math.max(.2,len*len-span*span)))*w)
  end
  if k~=pf.active and (f.weight or 1)>.5 then
   local dist=ankle-hip
   local y=math.sqrt(math.max(0,(l1+l2-.008)^2-(dist*flat).Magnitude^2))
   local over=-dist.Y-y
   if over>excess then excess=over far=k end
  end
 end
 if excess>.12 and far then
  pf.rescue=far
  if not pf.active and far~=pf.last then pf.delay=0 end
 end
 hp.drop+=(clamp(wanted,0,.8)-hp.drop)*(1-math.exp(-dt*(wanted>hp.drop and (hp.neuf and 12 or 30) or 4.5)))
 -- V14: a leg out of reach pulls the hips down gradually, not in one frame.
 local tire=math.min(.12,excess)
 if pf.ground or uneven>.01 then hp.tire=(hp.tire or 0)+(tire-(hp.tire or 0))*(1-math.exp(-dt*16)) else hp.tire=tire end
 if hp.tire>.0005 or abs(shift)>.0005 or hp.lean.Magnitude>.001 then
  local m=char.LowerTorso.Root
  m.Transform=m.Transform+ (root.CFrame*m.C0):VectorToObjectSpace((V(0,shift-hp.tire,0)+hp.lean)*blend)
  C.L=chain(char,"L") C.R=chain(char,"R")
 end
 for k,c in C do
  local goal=goals[k]
  local ankle,rot,l1,l2=table.unpack(goal)
  local hcf=c.LT*c.mh.C0
  local h=hcf.Position
  local line=ankle-h
  local d=clamp(line.Magnitude,math.abs(l1-l2)+.005,l1+l2-.005)
  if pf.ground or pf.fondu or uneven>.01 or (pf.vite or 0)>0 then
   -- Ease into full extension: no knee snap when a foot is just out of reach.
   local full,soft=l1+l2-.004,(l1+l2)*.955
   if line.Magnitude>soft then d=soft+(full-soft)*(1-math.exp(-(line.Magnitude-soft)/(full-soft))) end
  end
  if line.Magnitude<.001 then continue end
  local axis=line.Unit
  local pole=root.CFrame.LookVector:Lerp(rot.LookVector,pf.kind=="Rapier" and .65 or .80)
  if pf.side and pf.side>0 and pf.kind~="Rapier" then
   -- Aim the knees outward while the feet gather, relaxing as they open.
   local span=(pf.R.w-pf.L.w):Dot(root.CFrame.RightVector)
   local open=smooth((span-.90)/1.65)
   pole+=root.CFrame.RightVector*sign(k)*pf.side*(.17-.23*open)
  end
  local perp=pole-axis*pole:Dot(axis)
  if perp.Magnitude<.001 then continue end
  local along=(d*d+l1*l1-l2*l2)/(2*d)
  local thigh=axis*along+perp.Unit*math.sqrt(math.max(0,l1*l1-along*along))
  local upper=frame(thigh,perp)
  local lower=frame(axis*d-thigh,perp)
  if not upper or not lower then continue end
  local hipT=hcf.Rotation:Inverse()*upper*c.mh.C1.Rotation
  local kneeT=(upper*c.mk.C0.Rotation):Inverse()*lower*c.mk.C1.Rotation
  local ankleT=(lower*c.ma.C0.Rotation):Inverse()*rot*c.ma.C1.Rotation
  if pf.fondu or pf.ground or pf.perch or uneven>.01 or (pf.vite or 0)>0 then
   -- V10.8: right after a guard entry, no joint may jump from what was on screen the frame before.
   local function doux(m,goalT,deg)
    local was=m.C0:Inverse()*m.Part0.CFrame:Inverse()*m.Part1.CFrame*m.C1
    local _,ang=was.Rotation:ToObjectSpace(goalT.Rotation):ToAxisAngle()
    ang=abs(ang)
    local most=math.rad(deg)*clamp(math.min(dt,hp.dtm*1.15),.008,.034)*60
    return ang>most and was.Rotation:Lerp(goalT.Rotation,most/ang)+goalT.Position or goalT
   end
   -- (V13: on stairs and slopes too, with more room: a step met late made a knee jump by 30 to 50 degrees.)
   local v=(pf.ground or pf.perch) and (hp.neuf and 1.2 or 1.05) or (uneven>.01 or (pf.vite or 0)>0) and 1.15 or 1
   hipT=doux(c.mh,hipT,14*v) kneeT=doux(c.mk,kneeT,20*v) ankleT=doux(c.ma,ankleT,18*v)
  end
  c.mh.Transform=c.mh.Transform:Lerp(hipT,blend)
  c.mk.Transform=c.mk.Transform:Lerp(kneeT,blend)
  c.ma.Transform=c.ma.Transform:Lerp(ankleT,blend)
 end
 if pf.ground then
  -- V16: how far the joint limiter keeps the shown foot from the wanted one. The next frame clears the steps for the real foot.
  for k in C do
   local c=chain(char,k)
   local e=(c.LL*c.ma.C0).Position-goals[k][1]
   pf[k].ecart=e.Magnitude<.6 and e or nil
  end
 end
 if pf.fondu then pf.fondu-=dt if pf.fondu<=0 then pf.fondu=nil end end
 hp.feet=pf
 if blend>.6 then
  local hit=M.contacts[char] or {n=0}
  M.contacts[char]=hit hit.t=os.clock()
  if a.reception then
   hit.n+=1 hit.side=a.reception
   -- V13 (F01): how hard this foot lands, from the weapon carried and the speed. Read by the footstep dust and sound.
   local v=(root.AssemblyLinearVelocity*flat).Magnitude
   hit.force=clamp(.62+((creux[pf.kind] or .055)-.055)*9+(v-3)*.07,.4,1.5)
  end
 end
 return true
end
-- Free walk and run on slopes and steps. The captured motion is kept: each foot is only
-- carried by the ground it is over, and laid on it while it bears weight.
function M.terrain(char,root,mc,C,chain,dt,locks,allowed,stand)
 local pf=mc.sol8
 local now=os.clock()
 if not pf then
  local params=RaycastParams.new()
  params.FilterDescendantsInstances={char}
  params.RespectCanCollide=true
  pf={v8=true,ground=true,params=params,kind="Fists",k=0,L={},R={},flatFor=1}
  pf.state={pf=pf,appui={owner=pf,ancre={}}}
  mc.sol8=pf
 end
 if not pf.t or now-pf.t>.12 or ((root.Position-(pf.ou or root.Position))*flat).Magnitude>3 then
  pf.k=0 pf.flatFor=1
  -- Leaving two steps: take the feet over from where they stand.
  local from=mc.perch8
  from=from and from.t and now-from.t<.1 and from.k>.5 and allowed and from
  if from then pf.k=1 end
  for _,k in {"L","R"} do pf[k].y=nil pf[k].spot=nil pf[k].last=nil pf[k].seed=from and from[k].w or nil end
 end
 pf.t=now pf.ou=root.Position
 local cf=root.CFrame+(M.avance or Vector3.zero)
 local base=cf.Y-(stand or 3)
 local vel=root.AssemblyLinearVelocity*flat
 -- Is there anything but flat ground around the body?
 local rough=0
 if allowed then
  local go=vel.Magnitude>.5 and vel.Unit or cf.LookVector*flat
  for _,s in {-.9,0,.8,1.5+vel.Magnitude*.08} do
   local p,n=floorPoint(cf.Position+go*s,cf,pf.params,-3)
   if abs(p.Y-base)<1.7 then rough=math.max(rough,abs(p.Y-base),(1-n.Y)*4) end
  end
 end
 pf.flatFor=rough>.05 and 0 or pf.flatFor+dt
 local on=allowed and pf.flatFor<.25
 pf.k=clamp(pf.k+(on and dt/.10 or -dt/.18),0,1)
 if pf.k<=0 then pf.L.y=nil pf.R.y=nil return false end
 for k in C do C[k]=chain(char,k) end
 for _,k in {"L","R"} do
  local f=pf[k]
  local c=C[k]
  local foot=c.ma.Part1
  local half=foot.Size*.5
  local anim=c.FT.Rotation
  local s=c.sole
  -- Height of the lowest corner above the flat reference of the capture.
  local corner=abs(c.FT.RightVector.Y)*half.X+abs(c.FT.LookVector.Y)*half.Z
  local h=math.max(0,s.Y-base-corner)
  -- V13 (J02): the capture hovers 0.04 to 0.06 above the ground during a stance: a held foot settles for real.
  f.pose=(f.pose or 0)+((locks[k] and locks[k].p~=nil and h<.2 and 1 or 0)-(f.pose or 0))*(1-math.exp(-dt*26))
  h-=math.min(h,.085)*f.pose
  local held=locks[k] and locks[k].p~=nil and h<.2
  if f.seed then f.y=0 f.wy=f.seed.Y f.off=(f.seed-s)*flat f.seed=nil end
  local look=c.FT.LookVector*flat
  look=look.Magnitude>.05 and look.Unit or cf.LookVector*flat
  local last=f.last or s
  local move=(s-last)*flat/math.max(dt,.004)
  f.last=s
  -- Where the sole can stand. Kept for the whole stance.
  local spot,n
  if held then
   if not f.spot then
    spot,n=foothold(s,look,cf,pf.params,-3)
    if abs(spot.Y-base)>1.4 then spot,n=V(s.X,base,s.Z),Vector3.yAxis end
    f.spot=spot f.n=n f.gap=(spot-s)*flat
   end
   spot,n=f.spot,f.n
  else
   f.spot=nil
   -- Swinging: ride over the highest ground between here and just ahead.
   -- V14: look 0.10 s ahead (0.04 before): the foot starts to rise before it meets the next riser.
   local ahead=move*.10
   if ahead.Magnitude>.9 then ahead=ahead.Unit*.9 end
   local top
   for _,q in {s+look*.40,s-look*.40,s+ahead,s+ahead*.5+look*.37} do
    local p,m=floorPoint(q,cf,pf.params,-3)
    if abs(p.Y-base)<1.7 and (not top or p.Y>top.Y) then top=p n=m end
   end
   spot=top or V(s.X,base,s.Z)
   n=n or Vector3.yAxis
   -- On a slope use the height right under the sole.
   if n.Y<.985 then spot=floorPoint(s,cf,pf.params,-3) end
  end
  -- Eased in world height, so a planted foot does not trail behind the climbing body.
  f.wy=f.y and f.wy or base
  local rate=held and 34 or n.Y<.985 and 34 or spot.Y>f.wy and 28 or 15
  -- V16: a high step is climbed at a speed the knee can follow (the whole height used to be asked for in two frames).
  local saute=(spot.Y-f.wy)*(1-math.exp(-dt*rate))
  f.wy+=not held and n.Y>.985 and math.min(saute,dt*10) or saute
  f.y=f.wy-base
  f.off=(f.off or Vector3.zero):Lerp(held and f.gap or Vector3.zero,1-math.exp(-dt*(held and 28 or 12)))
  f.up=(f.up or Vector3.yAxis):Lerp(n,1-math.exp(-dt*22)).Unit
  -- The capture already leans the foot for heel and toe: the slope is added under it.
  f.rot=lay(anim,f.up)
  local x=s+f.off
  f.sole=V(x.X,base+f.y+h+corner,x.Z)
  -- Never inside a step.
  local need=0
  for _,z in {-.36,.36} do for _,w in {-.23,.23} do
   local e=f.sole+f.rot:VectorToWorldSpace(V(w,0,z))
   local g=floorPoint(e,cf,pf.params,-3).Y
   if f.ecart then g=math.max(g,floorPoint(e+f.ecart*flat,cf,pf.params,-3).Y) end
   if g-base<1.7 then need=math.max(need,g-e.Y) end
  end end
  f.lift=math.max(math.min(need,(f.lift or 0)+dt*17),(f.lift or 0)*math.exp(-dt*16))
  f.sole+=V(0,f.lift,0)
  f.sole+=recul(f,f.sole+V(0,math.min(held and 0 or -.12,f.ecart and f.ecart.Y or 0),0),f.rot,foot.Size,cf,pf.params,-3,dt)
  f.w=V(f.sole.X,base+f.y,f.sole.Z)
  f.pitch=0 f.roll=0 f.rolled=true f.u=1
  f.weight=held and 1 or 1-smooth((h-.05)/.35)
  pf.state.appui.ancre[k]=CFrame.new(f.w)*f.rot
 end
 M.finish(char,root,pf.state,C,chain,smooth(pf.k))
 return true
end
-- Standing on two steps, with or without a guard. Returns true while it holds the legs.
function M.perch(char,root,mc,C,chain,dt,still)
 local pf=mc.perch8
 local now=os.clock()
 local fresh=pf and pf.t and now-pf.t<.12 and ((root.Position-(pf.ou or root.Position))*flat).Magnitude<3
 if not still and not (fresh and pf.k>.01) then return false end
 if not pf then
  local params=RaycastParams.new()
  params.FilterDescendantsInstances={char}
  params.RespectCanCollide=true
  pf={v8=true,perch=true,params=params,L={},R={},k=0}
  pf.state={pf=pf,appui={owner=pf,ancre={}}}
  mc.perch8=pf
 end
 local cf=root.CFrame
 for k in C do C[k]=chain(char,k) end
 local steps
 if still then
  local guard=char:GetAttribute("Guarding")
  local known=guard and mc.home8 and mc.home8[M.homeKey(char)]
  local tool=char:FindFirstChildOfClass("Tool")
  local rap=guard and tool and tool:GetAttribute("WeaponType")=="Rapier"
  local home=known or rap and {L=V(-.45,0,.4),R=V(.45,0,-.4)} or guard and {L=V(-.5,0,-.28),R=V(.5,0,.28)} or {L=V(-.34,0,0),R=V(.34,0,0)}
  local turn=rap and {L=72,R=-8} or guard and {L=12,R=-12} or {L=8,R=-8}
  steps=stairs(mc,cf,pf.params,-3,{L=yaw(cf,turn.L).LookVector,R=yaw(cf,turn.R).LookVector},home,{L=C.L.sole,R=C.R.sole})
 -- V16: once faded out it must let the other solvers take the legs (it used to hold them for ever, invisible).
  if not steps and (not fresh or pf.k<=.01) then return false end
 end
 if not fresh then
  -- Start from wherever the feet really are.
  local hp=hips[char]
  local kept=hp and now-hp.t<.12 and hp.feet
  -- In free walk the shoe may still be in the air: start from the real one.
  if kept and kept.ground then kept=nil end
  for _,k in {"L","R"} do
   local f=pf[k]
   local foot=C[k].ma.Part1
   f.w=kept and kept[k].w or foot.CFrame*V(0,-foot.Size.Y/2,0) f.rot=kept and kept[k].rot or foot.CFrame.Rotation
   f.pitch=0 f.roll=0 f.hold=nil f.u=1
  end
  pf.active=nil pf.k=1
 end
 pf.t=now pf.ou=root.Position
 pf.kind=mc.pf and mc.pf.kind or "Fists"
 pf.k=clamp(pf.k+(steps and dt/.12 or -dt/.2),0,1)
 if steps then
  if not pf.active then
   local gL,gR=(steps.L.w-pf.L.w).Magnitude,(steps.R.w-pf.R.w).Magnitude
   if math.max(gL,gR)>.05 then
    local k=gL>gR and "L" or "R"
    local f=pf[k]
    pf.active=k f.time=0 f.from=f.w f.startRot=f.rot
   end
  end
 end
 if pf.active then
  local k=pf.active
  local f=pf[k]
  if steps then f.hold=steps[k].w f.endRot=lay(CFrame.lookAt(Vector3.zero,steps[k].look),steps[k].n) end
  f.hold=f.hold or f.from f.endRot=f.endRot or f.startRot
  f.time+=dt
  local gap=(f.hold-f.from).Magnitude
  local climb=f.hold.Y-f.from.Y
  local u=clamp(f.time/(clamp(.16+gap*.13,.16,.32)+.16*math.min(1,abs(climb))),0,1)
  -- V16: going down, the shoe is past the edge before it sinks.
  local p=f.from:Lerp(f.hold,climb<-.05 and smooth(u/.72) or u*u*(3-2*u))
  f.w=V(p.X,f.from.Y+climb*(climb>0 and smooth(u/.6) or smooth((u-.34)/.66)),p.Z)
  f.rot=f.startRot:Lerp(f.endRot,smooth(u))
  f.u=u
  f.sole=f.w+V(0,math.min(.16,.05+gap*.14)*math.sin(math.pi*u),0)
  -- V14: stay above the edge until the whole shoe has passed it (it used to sink through the corner of the step).
  local need=0
  for _,z in {-.37,.37} do for _,x in {-.24,.24} do
   local e=f.sole+f.rot:VectorToWorldSpace(V(x,0,z))
   local g=floorPoint(e,cf,pf.params,-3).Y
   if g-e.Y<1.1 then need=math.max(need,g-e.Y+.02) end
  end end
  if need<.03 then need=0 end
  f.clear=u<.03 and 0 or math.min(math.max(need,(f.clear or 0)*math.exp(-dt*14)),(f.clear or 0)+dt*9)
  f.sole+=V(0,f.clear*(1-smooth((u-.94)/.06)),0)
  if u>=1 then pf.active=nil f.hold=nil end
 end
 -- V16: a foot already in place still has to lie flat (it kept the tilt it had when the body stopped).
 if steps then
  local e=1-math.exp(-dt*14)
  for _,k in {"L","R"} do
   local f=pf[k]
   if k~=pf.active then
    f.rot=f.rot:Lerp(lay(CFrame.lookAt(Vector3.zero,steps[k].look),steps[k].n),e)
    if (steps[k].w-f.w).Magnitude<.06 then f.w=f.w:Lerp(steps[k].w,e) end
   end
  end
 end
 for _,k in {"L","R"} do pf.state.appui.ancre[k]=CFrame.new(pf[k].w)*pf[k].rot end
 return M.finish(char,root,pf.state,C,chain,pf.k)
end
-- Keep sole contact as the existing idle settle takes over, including its little recovery step.
function M.still(char,root,mc,C,chain,locks,stepTime,lift)
 local pf=mc.still8
 if not pf then
  local params=RaycastParams.new()
  params.FilterDescendantsInstances={char}
  params.RespectCanCollide=true
  pf={v8=true,params=params,L={},R={}}
  mc.still8=pf
  pf.state={pf=pf,appui={owner=pf,ancre={}}}
 end
 pf.active=nil
 for k in C do
  local c=chain(char,k)
  C[k]=c
  local f=pf[k]
  local foot=locks[k]
  local p=foot.p or c.sole
  if foot.pas or ((p-c.sole)*flat).Magnitude>.2 then p=c.sole end
  local n
  local flatRot=yaw(c.FT,0)
  f.w,n=floorPoint(p,root.CFrame,pf.params,-3)
  -- On steps, stand where the whole sole fits. The offset is eased and stays zero on open ground.
  local free,m=foothold(p,flatRot.LookVector,root.CFrame,pf.params,-3)
  local off=free-f.w
  local now=os.clock()
  if not f.seen or now-f.seen>.12 then f.off=off end
  f.off=f.off:Lerp(off,1-math.exp(-math.min(now-(f.seen or now),.05)*22))
  f.seen=now
  if off.Magnitude>.001 then n=m end
  f.w+=f.off
  f.rot=lay(flatRot,n)
  f.pitch=0
  pf.state.appui.ancre[k]=CFrame.new(f.w)*f.rot
  if foot.pas then
   pf.active=k
   f.sole=f.w+V(0,lift*math.sin(math.pi*clamp(foot.pas.t/stepTime,0,1)),0)
  end
 end
 M.finish(char,root,pf.state,C,chain,1)
end
return M

