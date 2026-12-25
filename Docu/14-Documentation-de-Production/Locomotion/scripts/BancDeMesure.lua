-- Banc de mesure (outil de test, retiré à la fin)
local B={} local RS=game:GetService("RunService") local V=Vector3.new
if RS:IsServer() then
 function B.serveur()
  local e=Instance.new("RemoteEvent") e.Name="Test9" e.Parent=game.ReplicatedStorage local SS=game:GetService("ServerStorage")
  local function src(n) for _,d in {SS.ArmesAncienDepart,SS.Armes} do for _,x in ipairs(d:GetDescendants()) do if x:IsA("Tool") and x.Name==n then return x:Clone() end end end end
  e.OnServerEvent:Connect(function(p,n,pos,g) local h=p.Character.Humanoid h:UnequipTools() for _,t in ipairs(p.Backpack:GetChildren()) do t:Destroy() end if pos then p.Character:PivotTo(pos) end task.wait(.15)
   if n and n~="" then local t=src(n) t:SetAttribute("Equipe","MainDroite") t.Parent=p.Backpack if g then local q=src(g) q:SetAttribute("Equipe","MainGauche") q.Parent=p.Backpack end task.wait(.3) h:EquipTool(t) end end)
  local pl=game.Players:GetPlayers()[1] pl.Character.Archivable=true local n=pl.Character:Clone() n.Name="PNJ_Test9" for _,x in n:GetDescendants() do if x:IsA("LuaSourceContainer") then x:Destroy() end end n.Parent=workspace n:PivotTo(CFrame.new(-60,4,20))
  for _,x in n:GetDescendants() do if x:IsA("BasePart") and x:CanSetNetworkOwnership() then pcall(function() x:SetNetworkOwner(nil) end) end end
  local r=Instance.new("RemoteEvent") r.Name="PNJ9" r.Parent=game.ReplicatedStorage local dir local h=n.Humanoid
  r.OnServerEvent:Connect(function(_,d,v,pos) if pos then n:PivotTo(pos) end dir=d and V(math.sin(math.rad(d)),0,-math.cos(math.rad(d))) or Vector3.zero h.WalkSpeed=v or 5.9 end) RS.Heartbeat:Connect(function() if dir then h:Move(dir) end end)
  local F=Instance.new("Folder") F.Name="Rampes9" F.Parent=workspace local function P(s,c) local q=Instance.new("Part") q.Anchored=true q.Size=s q.CFrame=c q.Material=Enum.Material.Slate q.Parent=F end
  P(V(60,2,80),CFrame.new(-200,99,0)) for i,a in {20,30} do P(V(10,1,24),CFrame.new(-215+(i-1)*15,100,-5)*CFrame.Angles(math.rad(a),0,0)*CFrame.new(0,-.5,-12)) end
  for i=1,14 do P(V(10,.5*i,1.3),CFrame.new(-183,100+.25*i,-5-1.3*(i-1)-.65)) end P(V(10,7,12),CFrame.new(-183,103.5,-29.2))
 end
 return B
end
local pl=game:GetService("Players").LocalPlayer
local PAR={UpperTorso="LowerTorso",Head="UpperTorso",RightUpperArm="UpperTorso",RightLowerArm="RightUpperArm",RightHand="RightLowerArm",LeftUpperArm="UpperTorso",LeftLowerArm="LeftUpperArm",LeftHand="LeftLowerArm",RightUpperLeg="LowerTorso",RightLowerLeg="RightUpperLeg",RightFoot="RightLowerLeg",LeftUpperLeg="LowerTorso",LeftLowerLeg="LeftUpperLeg",LeftFoot="LeftLowerLeg"}
local last={} local function c() return B.cible or pl.Character end B.char=c
local function sol(p) local ps=RaycastParams.new() ps.FilterDescendantsInstances={c()} ps.RespectCanCollide=true local r=workspace:Raycast(p+V(0,.9,0),V(0,-6,0),ps) return r and r.Position.Y or p.Y-9 end
function B.init()
 RS:BindToRenderStep("mv9",100,function() local d=B.marche if d==nil then return end local h=c().Humanoid if d==false then h:Move(Vector3.zero) return end local a=math.rad(d) h:Move(V(math.sin(a),0,-math.cos(a))) end)
 RS:BindToRenderStep("rec9",10000,function(dt) local D=B.D if not D then last={} return end
  local ch=c() local h=ch.HumanoidRootPart local H=h.CFrame local x={T=os.clock()-D.t0,dt=dt,H=H,v=(h.AssemblyLinearVelocity*V(1,0,1)).Magnitude,m=0,mn="",j={}}
  for a,b in PAR do local r=ch[b].CFrame:ToObjectSpace(ch[a].CFrame) if last[a] then local _,q=last[a]:ToObjectSpace(r):ToAxisAngle() q=math.deg(math.abs(q))/math.max(dt,.014)/60 x.j[a]=q if q>x.m then x.m=q x.mn=a end end last[a]=r end
  for _,k in {"R","L"} do local ft=ch[k=="R" and "RightFoot" or "LeftFoot"] local toe,heel=ft.CFrame*V(0,-ft.Size.Y/2,-ft.Size.Z/2),ft.CFrame*V(0,-ft.Size.Y/2,ft.Size.Z/2) local bas=toe.Y<heel.Y and toe or heel
   x[k]={toe=toe,heel=heel,h=math.min(toe.Y-sol(toe),heel.Y-sol(heel)),p=H:PointToObjectSpace((toe+heel)/2),pt=math.deg(math.asin(math.clamp(ft.CFrame.LookVector.Y,-1,1)))} local _,kn=last[k=="R" and "RightLowerLeg" or "LeftLowerLeg"]:ToAxisAngle() x[k].kn=math.deg(math.abs(kn))
   if B.mord then local op=OverlapParams.new() op.FilterDescendantsInstances={ch} op.RespectCanCollide=true x[k].mord=#workspace:GetPartBoundsInBox(ft.CFrame*CFrame.new(0,.03,0),ft.Size-V(.08,.1,.08),op)>0 end end
  x.lt=H:ToObjectSpace(ch.LowerTorso.CFrame).Position x.tete=H:PointToObjectSpace(ch.Head.Position) x.ty=ch.Head.Position.Y D[#D+1]=x end)
end
function B.debut() B.D={t0=os.clock()} return B.D end function B.fin() local D=B.D B.D=nil return D end
function B.analyse(D,t0,t1)
 local R={saut=0,ou="",sous=0,vol=0,mord=0,cad=0,gmax=0} local g,ng,n,dbl=0,0,0,0 local on={R=0,L=0} local st={R={},L={}} local prev local em,eM,k1,kn,kx,ty0,ty1=9,-9,0,999,0,9e9,-9e9 local glis={}
 for _,x in ipairs(D) do if x.T>.05 and x.m>R.saut then R.saut=x.m R.ou=x.mn..("+%.2f"):format(x.T) end if x.T>=t0 and x.T<=t1 then n+=1
  local a,b=x.R.h<.035,x.L.h<.035 if a and b then dbl+=1 end if not a and not b then R.vol+=1 end R.sous=math.min(R.sous,x.R.h,x.L.h) if x.R.mord or x.L.mord then R.mord+=1 end
  em=math.min(em,x.R.p.X-x.L.p.X) eM=math.max(eM,x.R.p.X-x.L.p.X) k1+=x.R.kn+x.L.kn kn=math.min(kn,x.R.kn,x.L.kn) kx=math.max(kx,x.R.kn,x.L.kn) ty0=math.min(ty0,x.tete.Y) ty1=math.max(ty1,x.tete.Y)
  if prev then for _,k in {"R","L"} do if x[k].h<.012 and prev[k].h<.012 then local s=st[k] s[#s+1]=x[k] s.T=s.T or x.T else local s=st[k] if #s>=5 then local function et(q) return ((s[3][q]-s[#s-1][q])*V(1,0,1)).Magnitude end local d=math.min(et("toe"),et("heel")) g+=d ng+=1 glis[#glis+1]=("%s%.2f:%.3f"):format(k,s.T,d) if d>R.gmax then R.gmax=d end R.cad+=1 end st[k]={} end end end prev=x end end
 R.gl=g/math.max(1,ng) R.cad/=(t1-t0) R.vol*=100/math.max(1,n) R.dbl=100*dbl/math.max(1,n) R.em,R.eM,R.gen,R.gn,R.gx,R.tete=em,eM,k1/2/math.max(1,n),kn,kx,ty1-ty0 R.liste=table.concat(glis," ") return R
end
function B.txt(R) return ("saut %.0f° %s | glisse %.3f/%.3f cad %.1f | dbl %.0f%% vol %.0f%% sous %.2f mord %d | écart %.2f-%.2f | tête %.3f genou %.0f(%.0f-%.0f)"):format(R.saut,R.ou,R.gl,R.gmax,R.cad,R.dbl,R.vol,R.sous,R.mord,R.em,R.eM,R.tete,R.gen,R.gn,R.gx) end
function B.poste(n,g,pos) B.D=nil B.marche=nil game.ReplicatedStorage.Test9:FireServer(n,pos or CFrame.new(-40,4,60),g) task.wait(2.4) end
function B.va(d,dur,t0) local D=B.debut() task.wait(.08) B.marche=d task.wait(dur or 2.2) local e=os.clock()-D.t0 B.marche=false task.wait(.7) B.fin() return B.analyse(D,t0 or .8,e),D end
function B.dirs(L,dur,det) local o={} for _,d in L do local R=B.va(d,dur) o[#o+1]=d.." "..B.txt(R)..(det and "\n    "..R.liste or "") task.wait(.15) end return table.concat(o,"\n") end
function B.inv(a,b) local D=B.debut() B.marche=a task.wait(1.3) B.marche=b task.wait(1.2) B.marche=false task.wait(.5) B.fin() return a..">"..b.." "..B.txt(B.analyse(D,.5,2.4)) end
-- escaliers et pentes : n passages par sens ; x = place de la rampe
function B.esc(armes,n,dur,x) B.R={} B.mord=true local L=game.ReplicatedStorage.Combat.Locomotion for _,arme in armes do for _,sens in {"monte","descend"} do local mx,sm,sous,mord,gl,nf,big,dy,cr=0,0,0,0,0,0,0,0,0 local rms,rn=0,0 local who,m={},"" for k=1,n do local px=x or -183 local p=sens=="monte" and CFrame.new(px,103.2,-3) or CFrame.new(px,x and (x==-200 and 112.5 or 109) or 110.2,x and -20 or -25)*CFrame.Angles(0,math.pi,0) if k==1 then B.poste(arme,nil,p) else pl.Character:PivotTo(p) task.wait(1.1) end local R,D=B.va(sens=="monte" and 0 or 180,(dur or 2.6)+(k-1)*.17,.3) mx=math.max(mx,R.saut) sm+=R.saut/n sous=math.min(sous,R.sous) mord+=R.mord gl=math.max(gl,R.gmax)
 for q,x in ipairs(D) do nf+=1 if x.m>28 and x.T>.05 then m..=("{%d %.2f %s %.0f v%.1f}"):format(k,x.T,x.mn,x.m,x.v) end for _,k2 in {"R","L"} do if x[k2].mord then cr+=1 if cr<9 then m..=("[%d %s %.2f h%.2f z%.2f pt%.0f v%.1f]"):format(k,k2,x.T,x[k2].h,x[k2].toe.Z,x[k2].pt,x.v) end end end if x.T>.05 and x.m>20 then big+=1 who[x.mn]=(who[x.mn] or 0)+1 end
 if q>2 and x.T>.3 then local a,b=D[q-1],D[q-2] local e=(x.ty-a.ty)-(a.ty-b.ty) dy=math.max(dy,math.abs(e)) rms+=e*e rn+=1 end end end
 local w="" for k,v in who do w..=k..v.." " end B.R[#B.R+1]=("%s %s max %.0f moy %.0f sous %.2f mord %d glisse %.3f à-coup tête %.3f moy %.4f, >20°: %d/%d %s"):format(arme,sens,mx,sm,sous,mord,gl,dy,math.sqrt(rms/math.max(1,rn)),big,nf,w)..m end end return table.concat(B.R,"\n") end
function B.tour(L,dirs,dur) local o={} for _,i in L do local a=B.ARMES[i] B.poste(a[2],a[3]) o[#o+1]="## "..a[1].."\n"..B.dirs(dirs,dur) end return table.concat(o,"\n") end
function B.saut() local o={} for k=1,3 do B.poste("Épée d'armes") local D=B.debut() B.marche=0 task.wait(1) pl.Character.Humanoid.Jump=true pl.Character.Humanoid:ChangeState(Enum.HumanoidStateType.Jumping) task.wait(1.2) B.marche=false task.wait(.6) B.fin() local mx,mt,e=0,0,0 for i,x in ipairs(D) do if i>2 then local q=math.abs((x.lt.Y-D[i-1].lt.Y)) if q>e then e=q end if x.T>.9 and x.m>mx then mx=x.m mt=x.T end end end o[#o+1]=("saut : bassin/racine bouge au plus %.3f par image, articulation %.0f° à %.2f"):format(e,mx,mt) end return table.concat(o,"\n") end
function B.lent(ms) RS:UnbindFromRenderStep("lent9") if ms then local t=os.clock() RS:BindToRenderStep("lent9",50,function() while os.clock()-t<ms/1000 do end t=os.clock() end) end end
function B.pnj(vs) local o={} local n=workspace.PNJ_Test9 local ev=game.ReplicatedStorage.PNJ9 B.cible=n for _,v in vs do for k=1,2 do ev:FireServer(nil,v,CFrame.new(-60,4,k==1 and 40 or 5)*CFrame.Angles(0,k==1 and 0 or math.pi,0)) task.wait(1.3) local D=B.debut() ev:FireServer(k==1 and 0 or 180,v) task.wait(3.6) local e=os.clock()-D.t0 ev:FireServer(nil) task.wait(.4) B.fin() local R=B.analyse(D,.9,e) o[#o+1]="PNJ "..v.." "..B.txt(R) end end B.cible=nil return table.concat(o,"\n") end
function B.fond(f) B.OK=nil task.spawn(function() B.OK=f() or "?" end) end function B.att(n) for i=1,n or 115 do if B.OK then break end task.wait(1) end return B.OK or "en cours" end
B.ARMES={{"mains nues",""},{"épée d'armes","Épée d'armes"},{"épée+bouclier","Épée d'armes","Bouclier nordique"},{"lance","Lance nordique"},{"lance+bouclier","Lance nordique","Bouclier nordique"},{"grande épée","Grande épée nordique"},{"haches","Hache à une main","Hache à une main"},{"dagues","Dague d'Aldrenord","Dague d'Aldrenord"},{"marteau","Marteau de recrue"},{"bâton","Bâton de mage"},{"rapière","Rapière"},{"arc","Arc nordique"}}
return B
