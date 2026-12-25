-- Banc de mesure de la locomotion (outil de test, jamais chargé par le jeu)
local B={}
local RS=game:GetService("RunService")
local V=Vector3.new
if RS:IsServer() then
 function B.serveur()
  local e=Instance.new("RemoteEvent") e.Name="Test9" e.Parent=game.ReplicatedStorage
  local SS=game:GetService("ServerStorage")
  local function src(n,typ)
   for _,d in {SS.ArmesAncienDepart,SS.Armes} do for _,x in ipairs(d:GetDescendants()) do
    if x:IsA("Tool") and x.Name==n then return x:Clone() end end end
  end
  e.OnServerEvent:Connect(function(p,n,pos,gauche)
   local h=p.Character.Humanoid h:UnequipTools()
   for _,t in ipairs(p.Backpack:GetChildren()) do t:Destroy() end
   if pos then p.Character:PivotTo(typeof(pos)=="CFrame" and pos or CFrame.new(pos)) end
   task.wait(.15)
   if n and n~="" then
    local t=src(n) t:SetAttribute("Equipe","MainDroite") t.Parent=p.Backpack
    if gauche then local g=src(gauche) g:SetAttribute("Equipe","MainGauche") g.Parent=p.Backpack end
    task.wait(.3) h:EquipTool(t)
   end
  end)
 end
 return B
end
local pl=game:GetService("Players").LocalPlayer
local PAR={UpperTorso="LowerTorso",Head="UpperTorso",RightUpperArm="UpperTorso",RightLowerArm="RightUpperArm",RightHand="RightLowerArm",LeftUpperArm="UpperTorso",LeftLowerArm="LeftUpperArm",LeftHand="LeftLowerArm",RightUpperLeg="LowerTorso",RightLowerLeg="RightUpperLeg",RightFoot="RightLowerLeg",LeftUpperLeg="LowerTorso",LeftLowerLeg="LeftUpperLeg",LeftFoot="LeftLowerLeg"}
local CORPS={"UpperTorso","LowerTorso","Head","RightUpperLeg","LeftUpperLeg","RightLowerLeg","LeftLowerLeg"}
B.ax=CFrame.identity B.marche=nil B.D=nil
local last={}
local function c() return B.cible or pl.Character end
B.char=c
local function sol(p)
 local ps=RaycastParams.new() ps.FilterDescendantsInstances={c()} ps.RespectCanCollide=true
 local r=workspace:Raycast(p+V(0,1.2,0),V(0,-6,0),ps) return r and r.Position.Y or p.Y-9
end
function B.arme()
 local ch=c() local best,vol
 local t=ch:FindFirstChildOfClass("Tool") if not t then return end
 for _,q in t:GetDescendants() do if q:IsA("BasePart") and q.Transparency<1 then local v=q.Size.X*q.Size.Y*q.Size.Z if not vol or v>vol then best,vol=q,v end end end
 return best
end
function B.init()
 RS:BindToRenderStep("mv9",100,function()
  local d=B.marche if d==nil then return end
  local h=c().Humanoid
  if d==false then h:Move(Vector3.zero) return end
  local a=math.rad(d) h:Move(B.ax:VectorToWorldSpace(V(math.sin(a),0,-math.cos(a))))
 end)
 RS:BindToRenderStep("rec9",10000,function(dt)
  local D=B.D if not D then last={} return end
  local ch=c() local h=ch.HumanoidRootPart local H=h.CFrame
  local x={T=os.clock()-D.t0,dt=dt,H=H,v=(h.AssemblyLinearVelocity*V(1,0,1)).Magnitude,m=0,mn=""}
  for a,b in pairs(PAR) do
   local r=ch[b].CFrame:ToObjectSpace(ch[a].CFrame)
   if last[a] then local _,q=last[a]:ToObjectSpace(r):ToAxisAngle() q=math.deg(math.abs(q))/math.max(dt,.014)/60 if q>x.m then x.m=q x.mn=a end end
   last[a]=r
  end
  for _,k in {"R","L"} do
   local ft=ch[k=="R" and "RightFoot" or "LeftFoot"]
   local toe,heel=ft.CFrame*V(0,-ft.Size.Y/2,-ft.Size.Z/2),ft.CFrame*V(0,-ft.Size.Y/2,ft.Size.Z/2)
   local bas=toe.Y<heel.Y and toe or heel
   x[k]={toe=toe,heel=heel,h=bas.Y-sol(bas),p=H:PointToObjectSpace((toe+heel)/2),pt=math.deg(math.asin(math.clamp(ft.CFrame.LookVector.Y,-1,1)))}
   local _,kn=last[k=="R" and "RightLowerLeg" or "LeftLowerLeg"]:ToAxisAngle() x[k].kn=math.deg(math.abs(kn))
  end
  local lt,ut=H:ToObjectSpace(ch.LowerTorso.CFrame),H:ToObjectSpace(ch.UpperTorso.CFrame)
  local function ang(q) local a,b,z=q:ToEulerAnglesYXZ() return V(math.deg(a),math.deg(b),math.deg(z)) end
  x.lt=lt.Position x.la=ang(lt) x.ua=ang(ut) x.tete=H:PointToObjectSpace(ch.Head.Position)
  local U=ch.UpperTorso.CFrame
  local function ep(n) local v=U:VectorToObjectSpace(-ch[n].CFrame.UpVector) return math.deg(math.atan2(-v.Z,-v.Y)) end
  x.ar,x.al=ep("RightUpperArm"),ep("LeftUpperArm")
  local w=B.arme()
  if w then
   x.w=H:ToObjectSpace(w.CFrame)
   if #D%3==0 then
    local low=9
    for _,sx in {-1,1} do for _,sy in {-1,1} do for _,sz in {-1,1} do low=math.min(low,(w.CFrame*(w.Size/2*V(sx,sy,sz))).Y) end end end
    x.wbas=low-(H.Y-3)
    local op=OverlapParams.new() op.FilterType=Enum.RaycastFilterType.Include
    local L={} for _,n in CORPS do L[#L+1]=ch[n] end op.FilterDescendantsInstances=L
    D.n+=1
    local objs={{w,"arme"}}
    for _,n in {"BouclierBras","DagueMainGauche","HacheMainGauche","ArcMainGauche"} do local mm=ch:FindFirstChild(n) if mm then for _,q in mm:GetDescendants() do if q:IsA("BasePart") and q.Transparency<1 then objs[#objs+1]={q,n} end end end end
    for _,q in objs do for _,t in workspace:GetPartsInPart(q[1],op) do local kk=q[2]..">"..t.Name D.K[kk]=(D.K[kk] or 0)+1 end end
   end
  end
  D[#D+1]=x
 end)
end
function B.debut() B.D={t0=os.clock(),n=0,K={}} return B.D end
function B.fin() local D=B.D B.D=nil return D end
local function serie(D,t0,t1,f)
 local s={} for _,x in ipairs(D) do if x.T>=t0 and x.T<=t1 then s[#s+1]={x.T,f(x)} end end
 if #s<5 then return {0},0,0 end
 local r,k={},1
 for t=s[1][1],s[#s][1],.01 do while s[k+1] and s[k+1][1]<t do k+=1 end local a,b=s[k],s[k+1] or s[k] r[#r+1]=a[2]+(b[2]-a[2])*(b[1]>a[1] and (t-a[1])/(b[1]-a[1]) or 0) end
 local m,mn,mx=0,1e9,-1e9 for _,v in r do m+=v/#r mn=math.min(mn,v) mx=math.max(mx,v) end
 for i,v in r do r[i]=v-m end
 return r,mx-mn,m,mn,mx
end
B.serie=serie
function B.cor(R,L,M)
 M=M or 22 local b,bl,w,wl=-9,0,9,0
 for l=-M,M do local s,a,q=0,0,0 for i=M+1,math.min(#R,#L)-M do s+=R[i]*L[i+l] a+=R[i]^2 q+=L[i+l]^2 end
  local z=s/math.sqrt(a*q+1e-9) if z>b then b=z bl=l end if z<w then w=z wl=l end end
 return b,bl*10,w,wl*10
end
-- glisse d'un pied posé, double appui, écartement, etc.
function B.analyse(D,t0,t1)
 local R={}
 local mx,mn=0,"" for _,x in ipairs(D) do if x.T>.05 and x.m>mx then mx=x.m mn=x.mn..("+%.2f"):format(x.T) end end R.saut=mx R.ou=mn
 local gl,ng,gm=0,0,0 local cur={R=0,L=0} local on={R=0,L=0} local dbl,tot,sous,flot=0,0,0,0 local pas=0 local jit,jm,jn=0,0,0 local cur2={}
 local prev
 for _,x in ipairs(D) do if x.T>=t0 and x.T<=t1 then
  tot+=1
  local a,b=x.R.h<.035,x.L.h<.035
  if a and b then dbl+=1 end
  if not a and not b then flot+=1 end
  sous=math.min(sous,x.R.h,x.L.h)
  if prev then for _,k in {"R","L"} do
   if x[k].h<.03 and prev[k].h<.03 then
    -- le bord en contact : pointe levée -> talon, talon levé -> pointe ; tremblement = écart d'une image à l'autre
    local flat=V(1,0,1)
    local e=(x[k].pt>3 and "heel") or (x[k].pt<-3 and "toe") or nil
    local pts=e and {e} or {"toe","heel"}
    local d=9 for _,n in pts do d=math.min(d,((x[k][n]-prev[k][n])*flat).Magnitude) end
    jit=math.max(jit,d) jm+=d jn+=1
    local st=cur2[k] if not st then st={} cur2[k]=st end st[#st+1]=x[k]
    on[k]+=1
   elseif on[k]>0 then
    if on[k]>=5 then local st=cur2[k] local function et(n) local a,b=st[3],st[#st-1] return a and b and ((a[n]-b[n])*V(1,0,1)).Magnitude or 0 end local d=math.min(et("toe"),et("heel")) gl=math.max(gl,d) gm+=d ng+=1 end
    if on[k]>=2 then pas+=1 end cur2[k]=nil on[k]=0
   end
  end end
  prev=x
 end end
 R.jit,R.jmoy=jit,jn>0 and jm/jn or 0
 R.glmax,R.glmoy=gl,ng>0 and gm/ng or 0 R.dbl=100*dbl/math.max(1,tot) R.vol=100*flot/math.max(1,tot) R.sous=sous R.cad=pas/(t1-t0)
 local _,_,_,emin,emax=serie(D,t0,t1,function(x) return x.R.p.X-x.L.p.X end) R.emin,R.emax=emin or 0,emax or 0
 local _,tr=serie(D,t0,t1,function(x) return x.tete.Y end) R.tete=tr
 local _,br=serie(D,t0,t1,function(x) return x.lt.Y end) R.bas=br
 local _,kr,km,kmin,kmax=serie(D,t0,t1,function(x) return x.R.kn end) local _,_,km2=serie(D,t0,t1,function(x) return x.L.kn end)
 R.gen=(km+km2)/2 R.gmin,R.gmax=kmin or 0,kmax or 0
 local A,aA,mA=serie(D,t0,t1,function(x) return x.ar end) local L,aL,mL=serie(D,t0,t1,function(x) return x.al end)
 local F=serie(D,t0,t1,function(x) return x.R.p.Z-x.L.p.Z end)
 R.aD,R.aG,R.mD,R.mG=aA,aL,mA,mL
 local _,_,w,wl=B.cor(A,L) R.mir,R.mirL=w,wl local b,bl=B.cor(F,A) R.bp,R.bpL=b,bl
 local Y=serie(D,t0,t1,function(x) return x.la.Y end) local U,uY=serie(D,t0,t1,function(x) return x.ua.Y end) local b2,l2=B.cor(Y,U) R.byb,R.bybL,R.uy=b2,l2,uY
 local _,uP,mP=serie(D,t0,t1,function(x) return x.ua.X end) R.up,R.upm=uP,mP
 local low=9 for _,x in ipairs(D) do if x.wbas then low=math.min(low,x.wbas) end end R.wbas=low
 R.K=D.K R.n=D.n
 return R
end
function B.txt(n,R)
 local k="" for a,b in pairs(R.K) do k..=" "..a.."="..b.."/"..R.n end
 return ("%-9s saut %2.0f° %s | glisse %.3f/%.3f tremble %.3f/%.3f | dbl %2.0f%% vol %2.0f%% sous %.2f cad %.1f | écart %.2f-%.2f | tête %.3f bassin %.3f genou %2.0f(%2.0f-%2.0f) | bras D%.0f G%.0f mir %.2f%+d pied %.2f%+d | buste lacet %.1f (%.2f %+dms) tangage moy %.1f ±%.1f | arme bas %.2f%s"):format(n,R.saut,R.ou,R.glmoy,R.glmax,R.jmoy,R.jit,R.dbl,R.vol,R.sous,R.cad,R.emin,R.emax,R.tete,R.bas,R.gen,R.gmin,R.gmax,R.aD,R.aG,R.mir,R.mirL,R.bp,R.bpL,R.uy,R.byb,R.bybL,R.upm,R.up/2,R.wbas,k)
end
B.POS=CFrame.new(-40,4,3)
function B.poste(n,g,pos) B.D=nil B.marche=nil game.ReplicatedStorage.Test9:FireServer(n,pos or B.POS,g) task.wait(2.4) B.ax=CFrame.lookAt(Vector3.zero,V(0,0,-1)) end
function B.dirs(L,dur) local o={} dur=dur or 2.4
 for _,d in L or {0,180,90,270,45} do
  local D=B.debut() task.wait(.08) B.marche=d task.wait(dur) local e=os.clock()-D.t0 B.marche=false task.wait(.8) B.fin()
  o[#o+1]=B.txt(tostring(d),B.analyse(D,.9,e)) task.wait(.15)
 end
 return table.concat(o,"\n")
end
-- inversion : ordre d'arrivée bassin, buste, bras, arme. a puis b (directions en degrés)
function B.inv(a,b)
 local D=B.debut() B.marche=a task.wait(1.3) local t0=os.clock()-D.t0 B.marche=b task.wait(1) B.marche=false task.wait(.4) B.fin()
 local s=(a==90 or a==270) and "X" or "Z"
 local sig={
  vitesse=function(x,p) return p and (x.H.Position-p.H.Position)[s]/math.max(x.dt,.005) or 0 end,
  bassin=function(x) return x.lt[s] end,
  buste=function(x) return s=="X" and x.ua.Z or x.ua.X end,
  tete=function(x) return x.tete[s] end,
  arme=function(x) if not x.w then return 0 end local u=x.w return (u.Position+u.UpVector*2)[s] end}
 local o={}
 for _,n in {"bassin","buste","arme","tete"} do
  local pre,np=0,0 local best,bt=0,0 local p
  for _,x in ipairs(D) do if x.T>t0-.25 and x.T<t0 then pre+=sig[n](x) np+=1 end end pre/=math.max(1,np)
  for _,x in ipairs(D) do if x.T>=t0 and x.T<t0+.6 then local q=sig[n](x)-pre if math.abs(q)>best then best=math.abs(q) bt=x.T-t0 end end end
  o[#o+1]=("%s %.3f à %.0f ms"):format(n,best,bt*1000)
 end
 local lo,lt=9,0 for _,x in ipairs(D) do if x.T>=t0 and x.T<t0+.6 and x.lt.Y<lo then lo=x.lt.Y lt=x.T-t0 end end
 local R=B.analyse(D,.5,2.2)
 return ("inv %d>%d : %s | creux à %.0f ms | saut %.0f° glisse max %.3f écart min %.2f"):format(a,b,table.concat(o,", "),lt*1000,R.saut,R.glmax,R.emin)
end
function B.lent(ms) RS:UnbindFromRenderStep("lent9") if ms then local t=os.clock() RS:BindToRenderStep("lent9",50,function() while os.clock()-t<ms/1000 do end t=os.clock() end) end end
function B.bouclier() -- écart du centre du bouclier par rapport au buste
 local ch=c() local b=ch:FindFirstChild("BouclierBras") local p,vol for _,q in b:GetDescendants() do if q:IsA("BasePart") then local v=q.Size.X*q.Size.Y*q.Size.Z if not vol or v>vol then p,vol=q,v end end end
 local o={} for _,d in {0,180,90,270,45,225,135,315} do B.marche=d task.wait(.8) local mn,mx=V(9,9,9),V(-9,-9,-9) local t=os.clock() while os.clock()-t<1.2 do RS.RenderStepped:Wait() local q=ch.UpperTorso.CFrame:PointToObjectSpace(p.Position) mn=V(math.min(mn.X,q.X),math.min(mn.Y,q.Y),math.min(mn.Z,q.Z)) mx=V(math.max(mx.X,q.X),math.max(mx.Y,q.Y),math.max(mx.Z,q.Z)) end B.marche=false task.wait(.5) o[#o+1]=("%d: écart max du centre %.3f, centre (%.2f %.2f %.2f)"):format(d,(mx-mn).Magnitude/2,((mn+mx)/2).X,((mn+mx)/2).Y,((mn+mx)/2).Z) end return table.concat(o,"\n") end
-- signature des jambes seules : cadence, levée du pied, écart, rebond du bassin, genou, balancement
function B.jambes(d,dur)
 local D=B.debut() B.marche=d task.wait(dur or 3.4) local e=os.clock()-D.t0 B.marche=false task.wait(.6) B.fin()
 local F=serie(D,.9,e,function(x) return x.R.p.Z-x.L.p.Z end)
 local best,bt=-9,0 for l=25,95 do local s,a,b=0,0,0 for i=1,#F-l do s+=F[i]*F[i+l] a+=F[i]^2 b+=F[i+l]^2 end local z=s/math.sqrt(a*b+1e-9)-l*.0004 if z>best then best=z bt=l end end
 local _,_,_,_,h1=serie(D,.9,e,function(x) return x.R.h end) local _,_,_,_,h2=serie(D,.9,e,function(x) return x.L.h end)
 local _,_,ec=serie(D,.9,e,function(x) return x.R.p.X-x.L.p.X end) local _,bo=serie(D,.9,e,function(x) return x.lt.Y end) local _,_,k1=serie(D,.9,e,function(x) return x.R.kn end) local _,_,k2=serie(D,.9,e,function(x) return x.L.kn end)
 local tal=0 for _,x in ipairs(D) do if x.T>.9 and x.T<e then tal=math.max(tal,x.R.pt) end end
 return {200/bt,(h1+h2)/2,ec,bo,(k1+k2)/2,tal}
end
function B.vue(n,esp,d2)
 local g=Instance.new("ScreenGui") g.Name="Vue9" g.IgnoreGuiInset=true g.DisplayOrder=999 g.Parent=pl.PlayerGui
 local bg=Instance.new("Frame") bg.Size=UDim2.fromScale(1,1) bg.BackgroundColor3=Color3.fromRGB(150,155,165) bg.Parent=g
 c().Archivable=true
 for k=1,n do for v=0,1 do
  local vp=Instance.new("ViewportFrame") vp.Size=UDim2.fromScale(1/n,.5) vp.Position=UDim2.fromScale((k-1)/n,v*.5) vp.BackgroundTransparency=1 vp.Ambient=Color3.fromRGB(170,170,170) vp.Parent=bg
  local q=c():Clone() for _,x in q:GetDescendants() do if x:IsA("LuaSourceContainer") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end
  local wm=Instance.new("WorldModel") wm.Parent=vp q.Parent=wm
  local cam=Instance.new("Camera") local r=q.HumanoidRootPart.CFrame local ds=d2 or 11
  cam.CFrame=CFrame.lookAt((r*CFrame.new(v==0 and 0 or ds,.2,v==0 and -ds or 0)).Position,r.Position-V(0,.2,0)) cam.FieldOfView=40 cam.Parent=vp vp.CurrentCamera=cam
 end task.wait(esp) end
end
function B.efface() local g=pl.PlayerGui:FindFirstChild("Vue9") if g then g:Destroy() end end
B.ARMES={{"mains nues",""},{"épée d'armes","Épée d'armes"},{"épée+bouclier","Épée d'armes","Bouclier nordique"},{"lance","Lance nordique"},{"lance+bouclier","Lance nordique","Bouclier nordique"},{"grande épée","Grande épée nordique"},{"haches","Hache à une main","Hache à une main"},{"dagues","Dague d'Aldrenord","Dague d'Aldrenord"},{"marteau","Marteau de recrue"},{"bâton","Bâton de mage"},{"rapière","Rapière"},{"arc","Arc nordique"}}
-- planche : une colonne par arme (ou par instant), face / côté / dos
function B.planche(L,dir,n,esp,vues)
 B.efface() vues=vues or {{0,-1},{1,0}}
 local g=Instance.new("ScreenGui") g.Name="Vue9" g.IgnoreGuiInset=true g.DisplayOrder=999 g.Enabled=false g.Parent=pl.PlayerGui
 local bg=Instance.new("Frame") bg.Size=UDim2.fromScale(1,1) bg.BackgroundColor3=Color3.fromRGB(150,155,165) bg.Parent=g
 local cols=#L*(n or 1) local col=0
 for _,i in L do local a=B.ARMES[i] B.poste(a[2],a[3]) B.marche=dir task.wait(1.1)
  c().Archivable=true
  for k=1,n or 1 do
   for v,w in vues do
    local vp=Instance.new("ViewportFrame") vp.Size=UDim2.fromScale(1/cols,1/#vues) vp.Position=UDim2.fromScale(col/cols,(v-1)/#vues) vp.BackgroundTransparency=1 vp.Ambient=Color3.fromRGB(170,170,170) vp.Parent=bg
    local q=c():Clone() for _,x in q:GetDescendants() do if x:IsA("LuaSourceContainer") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end
    local wm=Instance.new("WorldModel") wm.Parent=vp q.Parent=wm
    local cam=Instance.new("Camera") local r=q.HumanoidRootPart.CFrame
    cam.CFrame=CFrame.lookAt((r*CFrame.new(w[1]*12,.3,w[2]*12)).Position,r.Position-V(0,.1,0)) cam.FieldOfView=42 cam.Parent=vp vp.CurrentCamera=cam
   end col+=1 task.wait(esp or .1)
  end
  B.marche=false task.wait(.3)
 end
 g.Enabled=true
end
return B
