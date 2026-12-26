-- Calcul du retour de balayette (0,90 -> 1,27 s) de l'IMPARABLE à la lance. À lancer dans le client, sur l'ancienne animation.
-- Table RETOUR en jeu : M.faire({ bd = Vector3.new(0,.15,0), bp = Vector3.new(-.2,.4,-.25), plMax = 15, k2 = 400, cont = 12,
--   cMax = 60, torsK = 40, torsMax = 90, dur = 181 }), une clé par image, angles YXZ en degrés.
local M={}
local CR=require(game.ReplicatedStorage.Combat.CombatRules) local A=require(game.ReplicatedStorage.Combat.CombatAnims) local I=CFrame.identity
local G=CFrame.new(0,.15,-.2) local rad,deg=math.rad,math.deg
local function sm(x) x=math.clamp(x,0,1) return x*x*x*(x*(x*6-15)+10) end
local function ang(a,b) local _,x=(a:Inverse()*b):ToAxisAngle() return math.abs(x) end
local JL={"Root","Waist","Neck","LS","LE","LW","RH","RK","RA","LH","LK","LA"}
local function arme(p) local ut=CR.upperTorso(p.Root,p.Waist) local h=CR.handFK(ut,"R",p.RS,p.RE,p.RW) local g=h*CR.GRIPC0 return ut,g.Position,g*(G*p.Grip):Inverse(),h end
function M.faire(o) o=o or {} local an=o.an or A.dir_Spear_signature_HAUT_BCL local D=an.dur
 local t0,t1,tau,tB=o.t0 or .90,o.t1 or 1.27,o.tau or .07,o.tB or 1.18
 local n=math.floor((t1-t0)*60+.5) local R={}
 for i=0,n do local t=t0+(t1-t0)*i/n local w=sm(i/n) local wa=sm((i/n)^(o.exA or 1)) local wp=sm((i/n)^(o.exP or 1))
  local pa=CR.samplePose(an,(t0+tau*(1-math.exp(-(t-t0)/tau)))/D) local pb=CR.samplePose(an,math.max(t,tB)/D) local q={}
  for _,j in JL do q[j]=pa[j]:Lerp(pb[j],w) end
  local _,p1,h1=arme(pa) local _,p2,h2=arme(pb)
  local d1,d2=h1.UpVector,h2.UpVector local d=CFrame.fromRotationBetweenVectors(d1,d2) d=(I:Lerp(d,wa)*d1).Unit
  local bul=math.sin(math.pi*wa)^2 local bup=math.sin(math.pi*wp)^2
  d=(d+(o.bd or Vector3.zero)*bul).Unit
  local p=p1:Lerp(p2,wp)+(o.bp or Vector3.zero)*bup
  R[i]={t=t,q=q,p=p,d=d,gr=pa.Grip:Lerp(pb.Grip,w),w=w,ut=CR.upperTorso(q.Root,q.Waist),pa=pa,pb=pb} end
 local function etat(r,rl,tw) local perp=r.d:Cross(math.abs(r.d.Y)<.95 and Vector3.yAxis or Vector3.zAxis).Unit perp=CFrame.fromAxisAngle(r.d,rad(rl))*perp
  local hr=CFrame.fromMatrix(Vector3.zero,perp,r.d,perp:Cross(r.d)) local gg=CFrame.new(r.p)*(hr*(G*r.gr).Rotation) local h=gg*CR.GRIPC0:Inverse()
  local S,E,W=CR.solveArm(r.ut,"R",h,tw) local pl=deg(math.acos(math.clamp(W.UpVector.Y,-1,1))) local c=(math.max(0,pl-(o.plMax or 25))/20)^2
  local ax,ty=W:ToAxisAngle() local sg=deg(2*math.atan2(ax.Y*math.sin(ty/2),math.cos(ty/2))) if sg>180 then sg-=360 elseif sg<-180 then sg+=360 end
  if math.abs(sg)>(o.dur or 125) then c+=500 end c+=(math.max(0,math.abs(sg)-(o.torsMax or 90))/(o.torsK or 12))^2
  local J=r.ut*CR.M6.RS*S*CR.M6.SC1:Inverse() local el=J*CR.M6.EC0 local av=el*E
  for _,q in {el*Vector3.new(0,0,.1),av*Vector3.new(0,-.35,0),av*Vector3.new(0,-.7,0),(h).Position,J*Vector3.new(0,-.35,0)} do local z=r.ut:PointToObjectSpace(q) local m=math.min(.8-math.abs(z.X),.85-math.abs(z.Y),.55-math.abs(z.Z)) if m>0 then c+=m*30 end
   local z2=(r.ut*CFrame.new(0,.8,0)*r.q.Neck*CFrame.new(0,.375,0)):PointToObjectSpace(q) local m2=math.min(.55-math.abs(z2.X),.6-math.abs(z2.Y),.6-math.abs(z2.Z)) if m2>0 then c+=m2*30 end end
  local ex=(J*CR.M6.EC0*E*CR.M6.EC1:Inverse()*CR.M6.WC0).Position local err=(ex-(h*CR.M6.WC1).Position).Magnitude c+=err*20
  return {S=S,E=E,W=W,c=c,pl=pl,err=err,h=h,rl=rl,tw=tw,tors=sg} end
 local lay={} local a0=R[0].pa local bn=R[n].pb
 lay[0]={{S=a0.RS,E=a0.RE,W=a0.RW,c=0,cum=0,pl=0,err=0}}
 for i=1,n-1 do lay[i]={} for rl=0,345,15 do for tw=-180,165,15 do local e=etat(R[i],rl,tw) if e.c<(o.cMax or 14) then table.insert(lay[i],e) end end end if i%4==0 then task.wait() end end
 lay[n]={{S=bn.RS,E=bn.RE,W=bn.RW,c=0,pl=0,err=0}}
 for i=1,n do for _,b in lay[i] do local bc,ba=1e9,nil for _,a in lay[i-1] do if a.cum then local x=ang(a.S,b.S) local y=ang(a.W,b.W) local z=a.cum+(x*x+y*y*.6)*(o.cont or 60) if z<bc then bc,ba=z,a end end end b.cum=bc+b.c b.prev=ba end if i%3==0 then task.wait() end end
 M.cout=lay[n][1].cum
 local e=lay[n][1] for i=n,0,-1 do R[i].e=e e=e.prev end
 -- affinage
 local function ex(t) local p=CR.samplePose(an,t/D) return {S=p.RS,E=p.RE,W=p.RW} end
 local T={} for i=0,n do T[i]=R[i].e end T[-1]=ex(t0-1/60) T[n+1]=ex(t1+1/60)
 local k2=o.k2 or 1200
 local function loc(i) local s=0 for j=math.max(0,i-1),math.min(n,i+1) do local a,b,c=T[j-1],T[j],T[j+1] local x=ang(a.S:Lerp(c.S,.5),b.S) local y=ang(a.W:Lerp(c.W,.5),b.W) local z=ang(a.E:Lerp(c.E,.5),b.E) s+=k2*(x*x+.7*y*y+.5*z*z) end return s+T[i].c end
 for it=1,(o.it or 60) do local st=it<20 and 6 or it<40 and 2.5 or 1 for i=1,n-1 do local cur=T[i] local best,bc=cur,loc(i) for _,v in {{st,0},{-st,0},{0,st},{0,-st},{st,st},{-st,-st},{st,-st},{-st,st}} do local e2=etat(R[i],cur.rl+v[1],cur.tw+v[2]) T[i]=e2 local c=loc(i) if c<bc then best,bc=e2,c end end T[i]=best end if it%10==0 then task.wait() end end
 for i=0,n do R[i].e=T[i] end
 M.R=R M.n=n return R,n end
-- cinématique complète depuis le perso, format du mouchard
local J={Root="LowerTorso",Waist="UpperTorso",Neck="Head",RS="RightUpperArm",RE="RightLowerArm",RW="RightHand",LS="LeftUpperArm",LE="LeftLowerArm",LW="LeftHand",RH="RightUpperLeg",RK="RightLowerLeg",RA="RightFoot",LH="LeftUpperLeg",LK="LeftLowerLeg",LA="LeftFoot"}
local MN={Root="Root",Waist="Waist",Neck="Neck",RS="RightShoulder",RE="RightElbow",RW="RightWrist",LS="LeftShoulder",LE="LeftElbow",LW="LeftWrist",RH="RightHip",RK="RightKnee",RA="RightAnkle",LH="LeftHip",LK="LeftKnee",LA="LeftAnkle"}
local OR={"Root","Waist","Neck","RS","RE","RW","LS","LE","LW","RH","RK","RA","LH","LK","LA"}
function M.frame(t,p) local c=game.Players.LocalPlayer.Character local f={t=t,P={HumanoidRootPart=I}} for _,j in OR do local m=c[J[j]][MN[j]] f.P[J[j]]=f.P[m.Part0.Name]*m.C0*(p[j] or I)*m.C1:Inverse() end
 f.ep=f.P.RightHand*CR.GRIPC0*(G*(p.Grip or I)):Inverse() f.bc=f.P.LeftHand*CFrame.fromMatrix(Vector3.new(-.22,0,0),Vector3.new(0,0,-1),Vector3.yAxis)*CFrame.new(0,0,-.11) return f end
function M.pose(t) local an=A.dir_Spear_signature_HAUT_BCL local R,n=M.R,M.n if R and t>=R[0].t and t<=R[n].t then local x=(t-R[0].t)/(R[n].t-R[0].t)*n local i=math.min(math.floor(x),n-1) local a,b=R[i],R[i+1] local q={} for _,j in JL do q[j]=a.q[j]:Lerp(b.q[j],x-i) end q.RS=a.e.S:Lerp(b.e.S,x-i) q.RE=a.e.E:Lerp(b.e.E,x-i) q.RW=a.e.W:Lerp(b.e.W,x-i) q.Grip=a.gr:Lerp(b.gr,x-i) return q end return CR.samplePose(an,t/an.dur) end
function M.film(a,b,vieux) local F={} local R=M.R if vieux then M.R=nil end for i=0,math.floor((b-a)*60) do local t=a+i/60 F[#F+1]=M.frame(t,M.pose(t)) end M.R=R return F end
function M.table(F) local o={} local pt,pv for i,f in F do local tip=f.ep*Vector3.new(0,5,0) local v=pt and (tip-pt)*60 or Vector3.zero
 local bas=9 for y=-1.8,5,.4 do bas=math.min(bas,(f.ep*Vector3.new(0,y,0)).Y) end
 -- hampe contre bouclier et corps
 local mb,mc,qui=9,0,"" for y=-1.8,5,.1 do local p=f.ep*Vector3.new(0,y,0) local q=f.bc:PointToObjectSpace(p) if math.sqrt(q.X^2+q.Y^2)<1.1 then mb=math.min(mb,math.abs(q.Z)) end for _,k in {"UpperTorso","LowerTorso","Head","LeftUpperArm","LeftLowerArm","LeftHand","LeftUpperLeg","RightUpperLeg","LeftLowerLeg","RightLowerLeg","LeftFoot","RightFoot"} do local s=game.Players.LocalPlayer.Character[k].Size local z=f.P[k]:PointToObjectSpace(p) local m=math.min(s.X/2-math.abs(z.X),s.Y/2-math.abs(z.Y),s.Z/2-math.abs(z.Z)) if m>mc then mc=m qui=k end end end
 local wd=math.deg(math.acos(math.clamp(f.P.RightLowerArm.UpVector:Dot(f.P.RightHand.UpVector),-1,1)))
 local pg,pd=f.P.LeftFoot.Position,f.P.RightFoot.Position
 o[#o+1]=string.format("%.3f tip(%.1f %.1f %.1f) v%.0f a%.0f bas%.2f plie%.0f bcl%.2f corps%.2f%s G(%.2f %.2f %.2f) D(%.2f %.2f %.2f)",f.t,tip.X,tip.Y,tip.Z,v.Magnitude,pv and (v-pv).Magnitude or 0,bas,wd,mb,mc,qui,pg.X,pg.Y,pg.Z,pd.X,pd.Y,pd.Z) pt=tip pv=i>1 and v or nil end return table.concat(o,"\n") end
return M
