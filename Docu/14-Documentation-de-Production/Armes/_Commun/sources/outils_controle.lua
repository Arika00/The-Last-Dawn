-- DHTEST : enregistre le personnage image par image puis cherche pliures, collisions, à-coups
local P={} local RS=game:GetService("RunService") local pl=game.Players.LocalPlayer
local CORPS={"Head","UpperTorso","LowerTorso","RightUpperArm","RightLowerArm","RightHand","LeftUpperArm","LeftLowerArm","LeftHand","RightUpperLeg","RightLowerLeg","RightFoot","LeftUpperLeg","LeftLowerLeg","LeftFoot","HumanoidRootPart"}
local LIENS={{"LowerTorso","HumanoidRootPart"},{"UpperTorso","LowerTorso"},{"Head","UpperTorso"},{"RightUpperArm","UpperTorso"},{"RightLowerArm","RightUpperArm"},{"RightHand","RightLowerArm"},{"LeftUpperArm","UpperTorso"},{"LeftLowerArm","LeftUpperArm"},{"LeftHand","LeftLowerArm"},{"RightUpperLeg","LowerTorso"},{"RightLowerLeg","RightUpperLeg"},{"RightFoot","RightLowerLeg"},{"LeftUpperLeg","LowerTorso"},{"LeftLowerLeg","LeftUpperLeg"},{"LeftFoot","LeftLowerLeg"}}
local rec,con,marques
local function armes(c)
	local t={} for _,d in ipairs(c:GetDescendants()) do
		if d:IsA("BasePart") and d.Transparency<.5 and not table.find(CORPS,d.Name) then
			local n=d:GetFullName():lower()
			if not (n:find("fourreau") or n:find("etui") or n:find("visage") or n:find("rangee") or n:find("dos_") or n:find("^.-%.cou$") or d:FindFirstAncestorWhichIsA("Accessory") or d.Name=="Eyes" or d.Name=="Eyebrows" or d.Name=="Cou") then
				local dans=d:FindFirstAncestorWhichIsA("Tool") or d:FindFirstAncestorWhichIsA("Model")
				local r=d.AssemblyRootPart
				if d.Size.Magnitude>.25 then t[#t+1]=d end
			end
		end
	end return t
end
function P.armes() local o={} for _,d in ipairs(armes(pl.Character)) do o[#o+1]=(d:GetFullName():gsub("^.-"..pl.Name.."%.","")).." "..string.format("%.2f/%.2f/%.2f",d.Size.X,d.Size.Y,d.Size.Z) end return table.concat(o,"\n") end
function P.go() if con then con:Disconnect() end rec={} marques={} local c=pl.Character local parts={} for _,n in ipairs(CORPS) do parts[n]=c[n] end
	rec.c=c local A=armes(c) rec.A=A con=RS.Heartbeat:Connect(function(dt) local f={t=os.clock(),dt=dt,b={},a={}} for n,p in pairs(parts) do f.b[n]=p.CFrame end for i,p in ipairs(A) do f.a[i]=p.Parent and p.CFrame end rec[#rec+1]=f end) end
function P.marque(n) marques[#marques+1]={os.clock(),n} end
local function ang(R) local _,a=R:ToAxisAngle() return math.deg(math.abs(a)) end
local function dans(cf,s,p,mx,my,mz) local q=cf:PointToObjectSpace(p) return math.min(s.X/2*(mx or 1)-math.abs(q.X),s.Y/2*(my or 1)-math.abs(q.Y),s.Z/2*(mz or 1)-math.abs(q.Z)) end
local function pts(cf,s) local d={s.X,s.Y,s.Z} local L=math.max(s.X,s.Y,s.Z) local i=table.find(d,L) local V={Vector3.xAxis,Vector3.yAxis,Vector3.zAxis} local j,k=i%3+1,(i+1)%3+1 if d[k]>d[j] then j,k=k,j end local o={} local n=math.clamp(math.ceil(L/.18),3,16)
	for u=0,n do for _,w in ipairs(d[j]>.3 and {-.42,0,.42} or {0}) do o[#o+1]=cf*(V[i]*(L*(u/n-.5)*.96)+V[j]*(d[j]*w)) end end return o end
local SOL
function P.fin(seuil) if con then con:Disconnect() con=nil end
	local S={} for _,n in ipairs(CORPS) do S[n]=rec.c[n].Size end
	local out={} local function seg(t) local n="-" for _,m in ipairs(marques) do if m[1]<=t then n=m[2] end end return n end
	local function deb(t) local n=rec[1].t for _,m in ipairs(marques) do if m[1]<=t then n=m[1] end end return t-n end
	local R={} local function note(t,cle,v) local g=seg(t) R[g]=R[g] or {} local x=R[g][cle] if not x then R[g][cle]={v,deb(t),1} else x[3]+=1 if v>x[1] then x[1],x[2]=v,deb(t) end end end
	local prev,pv
	for i,f in ipairs(rec) do local b=f.b local t=f.t
		local rel={} for _,l in ipairs(LIENS) do rel[l[1]]=(b[l[2]]:ToObjectSpace(b[l[1]])).Rotation end
		for _,s in ipairs({"Right","Left"}) do local k=s=="Right" and "D" or "G"
			local x,y,z=rel[s.."LowerLeg"]:ToEulerAnglesXYZ() x,y,z=math.deg(x),math.deg(y),math.deg(z)
			if x>6 then note(t,"genou"..k.." à l'envers",x) end if -x>125 then note(t,"genou"..k.." trop plié",-x) end
			if math.max(math.abs(y),math.abs(z))>12 then note(t,"genou"..k.." tordu",math.max(math.abs(y),math.abs(z))) end
			local a=ang(rel[s.."Foot"]) if a>48 then note(t,"cheville"..k,a) end
			a=ang(rel[s.."Hand"]) if a>52 then note(t,"poignet"..k,a) end
			a=math.deg(math.acos(math.clamp(rel[s.."LowerArm"].UpVector.Y,-1,1))) if a>140 then note(t,"coude"..k.." trop plié",a) end
			local pf=b[s.."Foot"] local m=math.huge for _,zz in ipairs({-1,1}) do for _,xx in ipairs({-1,1}) do m=math.min(m,(pf*Vector3.new(xx*.25,-.19,zz*.375)).Y) end end
			if SOL and SOL-m>.07 then note(t,"pied"..k.." sous le sol",SOL-m) end
			f["bas"..k]=m
			-- avant-bras et main dans le corps
			local cf=b[s.."LowerArm"] for u=-4,5 do local q=cf*Vector3.new(0,-u*.1,0) for _,n in ipairs({"UpperTorso","LowerTorso","Head"}) do local d=dans(b[n],S[n],q) if d>.06 then note(t,"bras"..k.." dans "..n,d) end end end
			-- jambes l'une dans l'autre
			local o=s=="Right" and "Left" or "Right"
			if s=="Right" then for u=-5,5 do for _,n in ipairs({"RightUpperLeg","RightLowerLeg"}) do local q=b[n]*Vector3.new(0,u*.1,0) for _,m2 in ipairs({"LeftUpperLeg","LeftLowerLeg","LeftFoot"}) do if not(n=="RightUpperLeg" and m2=="LeftUpperLeg" and u>0) then local d=dans(b[m2],S[m2],q) if d>.05 then note(t,"jambes croisées l'une dans l'autre",d) end end end end end
				for _,zz in ipairs({-.3,0,.3}) do local d=dans(b.LeftFoot,S.LeftFoot,b.RightFoot*Vector3.new(0,0,zz)) if d>.04 then note(t,"pieds l'un dans l'autre",d) end end end
		end
		local _,yw,_ = rel.UpperTorso:ToEulerAnglesYXZ() local px,py,pz=rel.UpperTorso:ToEulerAnglesYXZ() px,py,pz=math.deg(px),math.deg(py),math.deg(pz)
		if math.abs(py)>62 then note(t,"buste vrillé",math.abs(py)) end if math.abs(pz)>32 then note(t,"buste penché côté",math.abs(pz)) end if px<-48 or px>28 then note(t,"buste plié",math.abs(px)) end
		local a=ang(rel.Head) if a>75 then note(t,"cou",a) end
		for j,p in ipairs(rec.A) do local cf=f.a[j] if cf and p.Parent then
			local nom=p.Name for _,q in ipairs(pts(cf,p.Size)) do
				for _,n in ipairs({"Head","UpperTorso","LowerTorso","RightUpperLeg","LeftUpperLeg","RightLowerLeg","LeftLowerLeg","RightFoot","LeftFoot"}) do local d=dans(b[n],S[n],q) if d>.04 then note(t,nom.." dans "..n,d) end end
				if SOL and SOL-q.Y>.08 then note(t,nom.." sous le sol",SOL-q.Y) end end end end
		if prev then local dt=math.max(f.dt,1/240) local k=math.min(1,(1/60)/dt) local v={}
			for _,l in ipairs(LIENS) do v[l[1]]=ang(prev[l[1]]:Inverse()*rel[l[1]])*k if v[l[1]]>34 and dt<.03 then note(t,"vif "..l[1],v[l[1]]) end
				if pv and dt<.03 and f.dt<.03 then local ac=math.abs(v[l[1]]-pv[l[1]]) local lim=(l[1]:find("Leg") or l[1]:find("Foot")) and 11 or 15 if ac>lim then note(t,"à-coup "..l[1],ac) end end end pv=v end
		prev=rel
	end
	local noms={} for g in pairs(R) do noms[#noms+1]=g end table.sort(noms)
	for _,g in ipairs(noms) do local L={} for k,v in pairs(R[g]) do L[#L+1]={k,v} end table.sort(L,function(x,y) return x[2][3]>y[2][3] end) local o={} for _,x in ipairs(L) do o[#o+1]=string.format(x[2][1]<3 and "%s %.2f@%.2f x%d" or "%s %.0f@%.2f x%d",x[1],x[2][1],x[2][2],x[2][3]) end out[#out+1]="["..g.."] "..table.concat(o," ; ") end
	return #rec.." images\n"..table.concat(out,"\n") end
function P.sol(y) SOL=y end
function P.bas() local m=math.huge for _,n in ipairs({"RightFoot","LeftFoot"}) do m=math.min(m,(pl.Character[n].CFrame*Vector3.new(0,-.19,0)).Y) end return m end
function P.rec() return rec end
function P.act(k) P.n=(P.n or 0)+1 pl:SetAttribute("DH_ACT",k..P.n) end
function P.dir(d) P.n=(P.n or 0)+1 pl:SetAttribute("DH_DIR",d..P.n) end
-- planche : fige des copies du personnage aux instants voulus
function P.clones(frames,pas,ecart) local m=workspace:FindFirstChild("DHPL") if m then m:Destroy() end m=Instance.new("Model") m.Name="DHPL" m.Parent=workspace
	local c=pl.Character local base=c.HumanoidRootPart.Position
	for i,f in ipairs(frames) do local r=f.b.HumanoidRootPart local dst=CFrame.new(base.X+(i-(#frames+1)/2)*(ecart or 5),r.Y,base.Z-7)*(pas or CFrame.identity) local function met(src,cf) local q=src:Clone() for _,d in ipairs(q:GetDescendants()) do if not(d:IsA("SurfaceAppearance") or d:IsA("Decal") or d:IsA("DataModelMesh")) then d:Destroy() end end q.Anchored=true q.CanCollide=false q.CanQuery=false q.CFrame=dst*r:ToObjectSpace(cf) q.Parent=m end
		for _,n in ipairs(CORPS) do if n~="HumanoidRootPart" then met(c[n],f.b[n]) end end for j,p in ipairs(rec.A) do if f.a[j] then met(p,f.a[j]) end end end return m end
function P.image(nom,t) local t0=rec[1].t for _,m in ipairs(marques) do if m[2]==nom then t0=m[1] break end end for _,f in ipairs(rec) do if f.t-t0>=t then return f end end return rec[#rec] end
function P.cam(a,b,fov) P.camOff() P.kk=RS:BindToRenderStep("DHTESTcam",3000,function() local C=workspace.CurrentCamera C.CFrame=CFrame.lookAt(a,b) C.FieldOfView=fov or 45 end) P.kk=true end
function P.camOff() if P.kk then RS:UnbindFromRenderStep("DHTESTcam") P.kk=nil end end
return P
