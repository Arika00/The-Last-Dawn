local P={} local RS=game:GetService("RunService") local pl=game.Players.LocalPlayer
local N={"HumanoidRootPart","LowerTorso","UpperTorso","Head","RightUpperArm","RightLowerArm","RightHand","LeftUpperArm","LeftLowerArm","LeftHand","RightUpperLeg","RightLowerLeg","RightFoot","LeftUpperLeg","LeftLowerLeg","LeftFoot"}
local J={RightUpperArm="UpperTorso",RightLowerArm="RightUpperArm",RightHand="RightLowerArm",LeftUpperArm="UpperTorso",LeftLowerArm="LeftUpperArm",LeftHand="LeftLowerArm",UpperTorso="LowerTorso",RightUpperLeg="LowerTorso",RightLowerLeg="RightUpperLeg",RightFoot="RightLowerLeg",LeftUpperLeg="LowerTorso",LeftLowerLeg="LeftUpperLeg",LeftFoot="LeftLowerLeg"}
local JB={RightUpperLeg=true,RightLowerLeg=true,RightFoot=true,LeftUpperLeg=true,LeftLowerLeg=true,LeftFoot=true}
local rec,marks,con={},{},nil
function P.go() rec,marks={},{} if con then con:Disconnect() end con=RS.PostSimulation:Connect(function(dt) local c=pl.Character local b={} for _,n in N do b[n]=c[n].CFrame end rec[#rec+1]={t=os.clock(),dt=dt,b=b} end) end
function P.marque(n) marks[#marks+1]={n=n,t=os.clock()} end
function P.rec() return rec end
function P.t0(n) for _,m in marks do if m.n==n then return m.t end end end
function P.act(k) pl:SetAttribute("DH_ACT",k.." "..os.clock()) end
function P.dir(d) pl:SetAttribute("DH_DIR",d.." "..os.clock()) end
local D={D="DROITE",G="GAUCHE",H="HAUT"}
function P.chaine(l,pas) local f=true for i=1,#l do P.dir(D[l:sub(i,i)]) if i==1 then task.wait(.6) P.marque(l) end P.act("light") task.wait(pas or .62) end task.wait(1.1) end
function P.choc(k,t,d) P.dir(d or "DROITE") task.wait(.5) P.marque(k.." "..(d or "DROITE"):sub(1,1)..t) P.act("light") local a=os.clock() while os.clock()-a<t do task.wait() end P.act(k) task.wait(1.2) end
function P.image(n,t) local a=P.t0(n) for _,f in rec do if f.t-a>=t then return f end end return rec[#rec] end
local function ang(r) local _,a=r:ToAxisAngle() return math.deg(a) end
function P.fin() if con then con:Disconnect() con=nil end local o={#rec.." images"}
 for mi,m in marks do local t1=marks[mi+1] and marks[mi+1].t or 1e9 local pv,pr={},nil local H,G,cD,cG,pD,pG={0},{0},{0},{0},{0},{0} local al={} local sol={0}
  for _,f in rec do if f.t>=m.t and f.t<t1 then local t=f.t-m.t
   if pr then local k=f.dt*60 for n,p in J do local a=ang((pr.b[p]:ToObjectSpace(pr.b[n])).Rotation:Inverse()*(f.b[p]:ToObjectSpace(f.b[n])).Rotation)/k local d=pv[n] and math.abs(a-pv[n]) or 0 pv[n]=a local w=JB[n] and G or H if d>w[1] then w[1]=d w[2]=t w[3]=n end if d>15 then al[#al+1]=string.format("%s %d@%.2f",n,d,t) end end end
   local function pli(a,b,w) local x=math.deg(math.acos(math.clamp(f.b[a].UpVector:Dot(f.b[b].UpVector),-1,1))) if x>w[1] then w[1]=x w[2]=t end if x>58 then w.n=(w.n or 0)+1 end end
   pli("RightLowerLeg","RightFoot",cD) pli("LeftLowerLeg","LeftFoot",cG) pli("RightLowerArm","RightHand",pD) pli("LeftLowerArm","LeftHand",pG) pr=f end end
  local function s(n,w) return string.format("%s %d@%.2f%s",n,w[1],w[2] or 0,w.n and " x"..w.n or "") end
  o[#o+1]="["..m.n.."] "..s("haut",H).." "..s("jambes",G).." "..s("chevD",cD).." "..s("chevG",cG).." "..s("poigD",pD).." "..s("poigG",pG).."  "..table.concat(al,"; ") end return table.concat(o,"\n") end
function P.pieds(n,a,b,pas) local t0=P.t0(n) local o={n} local r0 local pr=-1 for _,f in rec do local t=f.t-t0 if t>=a and t<=b and t-pr>=(pas or .05) then pr=t r0=r0 or f.b.HumanoidRootPart local function w(x) local p=f.b[x] local c=pl.Character[x].Size/2 local bas=math.abs(p.RightVector.Y)*c.X+math.abs(p.UpVector.Y)*c.Y+math.abs(p.LookVector.Y)*c.Z return string.format("%.2f/%.2f",r0:PointToObjectSpace(p.Position).Z,p.Position.Y-bas-119.64) end o[#o+1]=string.format("%.2f corps %.2f G %s D %s",t,r0:PointToObjectSpace(f.b.HumanoidRootPart.Position).Z,w("LeftFoot"),w("RightFoot")) end end return table.concat(o,"\n") end
function P.cam(on) local c=workspace.CurrentCamera if on then c.CameraType=Enum.CameraType.Scriptable c.CFrame=CFrame.lookAt(Vector3.new(-12000,123.5,-8545),Vector3.new(-12000,122,-8529)) else c.CameraType=Enum.CameraType.Custom end end
function P.rangee(fr,deg) local m=workspace:FindFirstChild("DHPL") if m then m:Destroy() end m=Instance.new("Model") m.Name="DHPL" m.Parent=workspace local c=pl.Character
 for i,f in fr do local r=f.b.HumanoidRootPart local dst=CFrame.new(-12000+(i-(#fr+1)/2)*4.6,r.Y,-8529)*CFrame.Angles(0,math.rad(deg or 0),0)
  local function met(src,cf) local q=src:Clone() for _,d in q:GetDescendants() do if not(d:IsA("SurfaceAppearance") or d:IsA("Decal") or d:IsA("DataModelMesh")) then d:Destroy() end end q.Anchored=true q.CanCollide=false q.CanQuery=false q.Transparency=0 q.CFrame=dst*r:ToObjectSpace(cf) q.Parent=m end
  for n,cf in f.b do if n~="HumanoidRootPart" then met(c[n],cf) end end
  local t=c:FindFirstChildOfClass("Tool") if t then for _,d in t:GetDescendants() do if d:IsA("BasePart") and d.Transparency<.5 then met(d,f.b.RightHand*c.RightHand.CFrame:ToObjectSpace(d.CFrame)) end end end end end
return P
