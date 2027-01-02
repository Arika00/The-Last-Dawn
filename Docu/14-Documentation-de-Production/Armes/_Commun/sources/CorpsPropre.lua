-- 02/01/2027 : CORPS PROPRE, pour toutes les armes. Dernière passe sur la pose, juste avant l'affichage :
--   1) aucune articulation ne saute : au changement brutal de pose, on part de la pose et de la vitesse affichées (ressort amorti) ;
--   2) les pieds ne passent pas sous le sol (le bassin remonte si les deux y sont, sinon le genou plie) ;
--   3) le genou est une vraie charnière : la cuisse regarde là où le genou plie, le pied ne bouge pas ;
--   4) en garde, le buste reste tourné vers l'adversaire : en pas de côté le bassin pivote de 22°, le buste ne le suit plus ;
--   5) l'arme, les avant-bras et les mains n'entrent pas dans le corps ; le coude ne se replie pas à fond.
-- Rien n'est touché quand la pose est déjà bonne. Repère de travail : HumanoidRootPart.
local M = {}
local rad, abs, exp, clamp = math.rad, math.abs, math.exp, math.clamp
local V0, UN, PLAT = Vector3.zero, CFrame.identity, Vector3.new(1, 0, 1)
local function lisse(x, a, b) x = clamp((x - a) / (b - a), 0, 1) return x * x * (3 - 2 * x) end
local function rv(c) local axe, a = c:ToAxisAngle() return axe * a end
local function deRv(v) local m = v.Magnitude return m < 1e-6 and UN or CFrame.fromAxisAngle(v / m, m) end
local function borne(v, m) return v.Magnitude > m and v.Unit * m or v end
local function entre(a, b) -- plus petite rotation qui amène a sur b
	local u, v = a.Unit, b.Unit
	local x = u:Cross(v) local s = x.Magnitude
	if s < 1e-5 then return UN end
	return CFrame.fromAxisAngle(x / s, math.atan2(s, u:Dot(v)))
end
local function vers(v, but, dt, monte, baisse) return v:Lerp(but, 1 - exp(-dt * (but.Magnitude > v.Magnitude and monte or baisse))) end

-- ===== 1) sauts =====
local SEUIL = { Root = 9, RH = 11, RK = 12, RA = 14, LH = 11, LK = 12, LA = 14, Waist = 12, Neck = 14, RS = 18, RE = 18, RW = 22, LS = 18, LE = 18, LW = 22 } -- degrés par image (60 images/s)
local JAMBE = { Root = true, RH = true, RK = true, RA = true, LH = true, LK = true, LA = true }
local function sauts(cp, j, now, dt, typ, frappe)
	local st = cp.j
	if not st or now - cp.t > 0.12 or cp.typ ~= typ then st = {} cp.j = st end
	cp.t, cp.typ = now, typ
	local f60 = clamp(dt * 60, 0.6, 3)
	for nom, seuil in pairs(SEUIL) do
		local joint = j[nom]
		if joint then
			if frappe and not JAMBE[nom] then seuil *= 1.45 end -- épée longue et rapière : leurs coups ont déjà leurs raccords
			local cible = joint.Transform
			local e = st[nom]
			if not e then st[nom] = { c = cible, a = cible, va = V0 }
			else
				local vit = rv(e.c.Rotation:Inverse() * cible.Rotation) / dt
				local dp = (cible.Position - e.c.Position)
				local saut = e.vit and ((vit - e.vit).Magnitude * dt > rad(seuil) * f60 or (nom == "Root" and dp.Magnitude > 0.09 * f60))
				if saut and typ == "Hammer" and (nom == "RW" or nom == "LW") and vit.Magnitude * dt > rad(120) then saut = false end -- demi-tour du manche dans la main : invisible, on ne le fait pas tourner
				if saut then
					-- plusieurs sauts de suite (coups enchaînés très vite) : l'élan s'éteint, sinon il emporterait l'articulation
					local elan = borne(e.va, 9) * (now - (e.ts or 0) < 0.15 and 0.25 or 1)
					e.ts = now
					local prevu = e.a.Rotation * deRv(elan * dt)
					e.o = rv(cible.Rotation:Inverse() * prevu)
					e.v = elan
					e.po = borne(e.a.Position - cible.Position, 0.6)
					e.w = (JAMBE[nom] and 26 or 22) - 8 * lisse(e.o.Magnitude, rad(40), rad(110))
				end
				local aff = cible
				if e.o then
					if not saut then
						local w = e.w
						local k, q = e.v + e.o * w, exp(-w * dt)
						e.o, e.v = (e.o + k * dt) * q, (e.v - k * (w * dt)) * q
						e.po *= exp(-dt * 14)
					end
					aff = CFrame.new(cible.Position + e.po) * cible.Rotation * deRv(e.o)
					if e.o.Magnitude < 0.004 and e.po.Magnitude < 0.003 and e.v.Magnitude < 0.1 then e.o = nil end
				end
				if saut and not e.suite then e.suite = true else e.suite, e.vit = nil, vit end -- un saut étalé sur deux images reste un saut
				e.va = rv(e.a.Rotation:Inverse() * aff.Rotation) / dt
				e.c, e.a = cible, aff
				joint.Transform = aff
			end
		end
	end
end

-- ===== chaînes =====
local function os2(j, a, b, c, parent) -- racine, deux segments, bout ; rotations dans le repère du HumanoidRootPart
	local m1, m2, m3 = j[a], j[b], j[c]
	local p = parent * (m1.C0.Position + m1.Transform.Position)
	local r1 = parent.Rotation * m1.Transform.Rotation
	local v1 = r1 * (m2.C0.Position + m2.Transform.Position - m1.C1.Position)
	local r2 = r1 * m2.Transform.Rotation
	local v2 = r2 * (m3.C0.Position + m3.Transform.Position - m2.C1.Position)
	local r3 = r2 * m3.Transform.Rotation
	return { p = p, v1 = v1, v2 = v2, r0 = parent.Rotation, r1 = r1, r2 = r2, r3 = r3, m1 = m1, m2 = m2, m3 = m3, bout = -m3.C1.Position }
end
local function plier(o, but, pousse, avant) -- amène le bout (cheville, poignet) à « but », coude ou genou poussé par « pousse »
	local d = but - o.p
	local L1, L2 = o.v1.Magnitude, o.v2.Magnitude
	local n = clamp(d.Magnitude, abs(L1 - L2) + 0.15, (L1 + L2) * 0.9995)
	local u = d.Magnitude > 1e-4 and d.Unit or o.v1.Unit
	d = u * n
	local g = o.v1 + (pousse or V0)
	local pole = g - u * g:Dot(u)
	if pole.Magnitude < 0.06 then
		local k = pole.Magnitude / 0.06
		local z = avant - u * avant:Dot(u)
		pole = pole * k + z * (0.06 * (1 - k))
	end
	pole = pole.Unit
	local c = clamp((L1 * L1 + n * n - L2 * L2) / (2 * L1 * n), -1, 1)
	local v1 = u * (L1 * c) + pole * (L1 * math.sqrt(1 - c * c))
	local v2 = d - v1
	o.r1, o.r2 = entre(o.v1, v1) * o.r1, entre(o.v2, v2) * o.r2
	o.v1, o.v2 = v1, v2
end
local function ecrire(o)
	o.m1.Transform = (o.r0:Inverse() * o.r1).Rotation + o.m1.Transform.Position
	o.m2.Transform = (o.r1:Inverse() * o.r2).Rotation + o.m2.Transform.Position
	o.m3.Transform = (o.r2:Inverse() * o.r3).Rotation + o.m3.Transform.Position
end
local function genouDevant(o) -- élan d'un raccord : un genou qui plierait à l'envers repasse devant, hanche et pied en place
	local up = (o.r1:Inverse() * o.r2).UpVector
	local sin = math.sqrt(up.X * up.X + up.Z * up.Z)
	local k = sin < 1e-4 and 0 or lisse(abs(math.atan2(-up.X, -up.Z)), rad(70), rad(100))
	if k > 0 then plier(o, o.p + o.v1 + o.v2, o.r1.LookVector * (k * 1.6), o.r1.LookVector) end
end
local PLI = rad(56)
local FENTE = { DROITE = true, GAUCHE = true, HAUT = true }
local function cheville(o, dp, solY, lim) -- le pied ne se plie pas à fond sur le tibia : le talon se lève, la pointe reste au sol
	local bas, f = o.v2.Unit, -o.r3.UpVector
	local a = math.acos(clamp(bas:Dot(f), -1, 1))
	lim = lim or PLI
	if a <= lim then return end
	local axe = f:Cross(bas)
	if axe.Magnitude < 1e-3 then return end
	local neuf = CFrame.fromAxisAngle(axe.Unit, (a - lim) * 0.8) * o.r3
	local ch = o.p + o.v1 + o.v2
	local z = neuf.LookVector.Y < o.r3.LookVector.Y and -dp.Z or dp.Z
	local p = o.bout + Vector3.new(0, -dp.Y, z)
	local pointe = ch + o.r3 * p
	local sol = 1 - lisse(pointe.Y - solY, 0.15, 0.5) -- en l'air (coup de pied, foulée) : la cheville reste où elle est
	if sol > 0 then plier(o, ch:Lerp(pointe - neuf * p, sol), nil, o.r1.LookVector) end
	o.r3 = neuf.Rotation
end
local function charniere(o) -- genou : rotation autour de X seulement ; le reste passe dans la hanche et la cheville
	local rk = o.r1:Inverse() * o.r2
	local up = rk.UpVector
	local sin = math.sqrt(up.X * up.X + up.Z * up.Z)
	if sin < 1e-4 then return end
	local a = math.atan2(-up.X, -up.Z)
	local teta = -math.atan2(sin, up.Y)
	local reste = CFrame.Angles(-teta, 0, 0) * CFrame.Angles(0, -a, 0) * rk
	local b = math.atan2(-reste.LookVector.X, -reste.LookVector.Z)
	local w = lisse(sin, 0.17, 0.42) * (1 - lisse(abs(a), rad(50), rad(75)))
	o.r1 = o.r1 * CFrame.Angles(0, a * w, 0)
	o.r2 = o.r2 * CFrame.Angles(0, -b * w, 0)
end

-- ===== collisions =====
local function sortir(p, cf, demi, marge)
	local q = cf:PointToObjectSpace(p)
	local x, y, z = demi.X + marge - abs(q.X), demi.Y + marge - abs(q.Y), demi.Z + marge - abs(q.Z)
	if x <= 0 or y <= 0 or z <= 0 then return nil end
	if z <= x and z <= y then return cf:VectorToWorldSpace(Vector3.new(0, 0, q.Z < 0 and -z or z)) end
	if x <= y then return cf:VectorToWorldSpace(Vector3.new(q.X < 0 and -x or x, 0, 0)) end
	return cf:VectorToWorldSpace(Vector3.new(0, q.Y < 0 and -y or y, 0))
end
local AXES = { Vector3.xAxis, Vector3.yAxis, Vector3.zAxis }
local GAUCHES = { "DagueMainGauche", "HacheMainGauche" }
local PARTS = setmetatable({}, { __mode = "k" })
local function points(modele, main) -- points le long de chaque pièce visible, dans le repère de la main (l'arme y est soudée)
	local t = PARTS[modele]
	if not t or os.clock() - t.t > 3 then
		t = { t = os.clock(), p = {} }
		for _, d in ipairs(modele:GetDescendants()) do if d:IsA("BasePart") and d.Transparency < 0.5 then t.p[#t.p + 1] = d end end
		PARTS[modele] = t
	end
	local o, inv = {}, main.CFrame:Inverse()
	for _, d in ipairs(t.p) do
		local s = d.Size
		local i = (s.X >= s.Y and s.X >= s.Z) and 1 or (s.Y >= s.Z) and 2 or 3
		local l = i == 1 and s.X or i == 2 and s.Y or s.Z
		local rel, n = inv * d.CFrame, math.max(2, math.ceil(l / 0.2))
		for k = 0, n do o[#o + 1] = rel * (AXES[i] * (l * (k / n - 0.5) * 0.97)) end
	end
	return o
end
local rayons = RaycastParams.new()
rayons.RespectCanCollide = true
local DEMI = setmetatable({}, { __mode = "k" })
local function demi(char, nom)
	local t = DEMI[char] if not t then t = {} DEMI[char] = t end
	if not t[nom] then local p = char:FindFirstChild(nom) t[nom] = p and p.Size / 2 or V0 end
	return t[nom]
end
local FACE = {} -- orientation du buste à l'arrêt, par arme et par garde
local DEUX = { Sword = true, Hammer = true, Spear = true }
local SEGMENTS = { 0.1, 0.3, 0.55, 0.8, 1, 1.19 }

function M.reset(s, j)
	local cp = s.cp
	if not cp or not cp.ecrit then return end
	for nom, t in pairs(cp.ecrit) do
		local jt = j[nom]
		if jt and jt.Transform == t then jt.Transform = cp.avant[nom] end
	end
end

-- opt : sol (vrai = pieds au sol), bras (vrai = arme tenue, pas de dégainé ni d'emote), libre (roulade, saut d'obstacle), garde (poids de la garde, 0 à 1)
function M.apply(char, s, j, now, dt, opt)
	local root, hum = char:FindFirstChild("HumanoidRootPart"), char:FindFirstChildOfClass("Humanoid")
	if not (root and hum and j.Root and j.Waist and j.Neck and j.RS and j.RE and j.RW and j.LS and j.LE and j.LW and j.RH and j.RK and j.RA and j.LH and j.LK and j.LA) then return end
	local cam = workspace.CurrentCamera
	if cam and (cam.CFrame.Position - root.Position).Magnitude > 90 then s.cp = nil return end
	if opt.libre then s.cp = nil return end -- roulade, saut d'obstacle : la capture décide de tout
	dt = clamp(dt, 1 / 240, 0.05)
	local cp = s.cp
	if not cp then cp = { t = now, avant = {}, ecrit = {}, haut = 0, kSol = 0, kBras = 0, arme = V0, c = { R = V0, L = V0 }, m = { R = V0, L = V0 }, rc = { R = V0, L = V0 }, rm = { R = V0, L = V0 } } s.cp = cp end
	for nom, jt in pairs(j) do cp.avant[nom] = jt.Transform end
	local outil = char:FindFirstChildOfClass("Tool")
	local typ = outil and outil:GetAttribute("WeaponType") or "Fists"
	local an = s.action and s.action.anim
	-- 1) (l'épée d'armes a déjà RaccordDoux sur tout le corps)
	if typ ~= "ArmingSword" then sauts(cp, j, now, dt, typ, (typ == "Sword" or typ == "Rapier") and an ~= nil and an.dirAtk) else cp.j, cp.t = nil, now end

	-- 2) et 3) jambes
	local LT = j.Root.C0 * j.Root.Transform * j.Root.C1:Inverse()
	local R, L = os2(j, "RH", "RK", "RA", LT), os2(j, "LH", "LK", "LA", LT)
	cp.kSol += ((opt.sol and 1 or 0) - cp.kSol) * (1 - exp(-dt * 12))
	local solY = -(hum.HipHeight + root.Size.Y / 2)
	local dp = demi(char, "RightFoot")
	local function enfonce(o)
		if cp.kSol < 0.01 then return 0 end
		local cent = o.p + o.v1 + o.v2 + o.r3 * o.bout
		local u, v, w = o.r3.RightVector.Y * dp.X, o.r3.UpVector.Y * dp.Y, o.r3.LookVector.Y * dp.Z
		local bas = cent.Y - abs(u) - abs(v) - abs(w)
		local d = solY - 0.02 - bas
		if d <= 0 then return 0 end
		-- sous le plan du corps : le vrai sol à cet endroit (pente, marche : il peut être plus bas)
		rayons.FilterDescendantsInstances = { char }
		local r = workspace:Raycast(root.CFrame * Vector3.new(cent.X, solY + 1, cent.Z), Vector3.new(0, -2.5, 0), rayons)
		if not r then return 0 end
		local s2 = root.CFrame:PointToObjectSpace(r.Position).Y
		if s2 > solY + 0.3 then s2 = solY end -- bord de marche, caisse : le plan du corps
		return math.max(0, s2 - 0.02 - bas) * cp.kSol
	end
	local dR, dL = enfonce(R), enfonce(L)
	genouDevant(R) genouDevant(L)
	-- 2 bis) 02/01 : épée d'armes, coups droite, gauche et haut : le corps avance d'un stud pendant la frappe. Le pied arrière glissait avec lui : il reste planté dans le monde,
	-- la pointe ne traîne que si la jambe est tendue, puis il rejoint sa place d'un vrai pas.
	do
		local pp, act = cp.pasD, s.action
		local place = (root.Position + root.AssemblyLinearVelocity * dt) * PLAT -- là où la physique mettra le corps pour cette image
		local appui = typ == "ArmingSword" and an ~= nil and FENTE[an.epeeCourte] and opt.sol and now - act.start > 0.2 and now - act.start < 0.6
		if appui and not (pp and pp.act == act) then pp = { o = pp and pp.o or V0, place = place, act = act } cp.pasD = pp end
		if pp then
			local d = place - pp.place
			pp.place = place
			if d.Magnitude > 1.5 or not opt.sol then cp.pasD = nil else
				local leve = 0
				if appui and pp.act == act then pp.o -= d else
					pp.u = math.min((pp.u or 0) + dt / 0.24, 1)
					pp.de = pp.de or pp.o
					pp.o = pp.de * (1 - lisse(pp.u, 0, 1))
					leve = math.sin(math.pi * pp.u) * math.min(0.15, 0.3 * pp.de.Magnitude)
				end
				local bout = R.p + R.v1 + R.v2
				local o = root.CFrame:VectorToObjectSpace(pp.o)
				local long = (R.v1.Magnitude + R.v2.Magnitude) * 0.985
				for _ = 1, 14 do if (bout + o - R.p).Magnitude <= long then break end o *= 0.93 end
				if not pp.u then pp.o = root.CFrame:VectorToWorldSpace(o) end
				if o.Magnitude > 0.005 or leve > 0.005 then plier(R, bout + o + Vector3.new(0, leve, 0), nil, R.r1.LookVector) end
				if pp.u and pp.u >= 1 then cp.pasD = nil end
			end
		end
	end
	cp.chev = (cp.chev or 0) + ((cp.pasD and 1 or 0) - (cp.chev or 0)) * (1 - exp(-dt * 12)) -- pied planté puis pas : le talon se lève plus tôt
	if not s.action and opt.sol then -- demi-tour, départ brusque : un pied resté planté ne se retourne pas et ne passe pas devant l'autre
		for _, o in ipairs({ R, L }) do
			local rel = LT.Rotation:Inverse() * o.r3
			local y = math.atan2(-rel.LookVector.X, -rel.LookVector.Z)
			if abs(y) > rad(50) then o.r3 = LT.Rotation * CFrame.Angles(0, (y > 0 and rad(50) or -rad(50)) - y, 0) * rel end
		end
		local axe = (LT.RightVector * Vector3.new(1, 0, 1)).Unit
		local aR, aL = R.p + R.v1 + R.v2, L.p + L.v1 + L.v2
		local serre = 0.46 - (aR - aL):Dot(axe)
		if serre > 0.005 then
			serre = math.min(serre, 0.8) / 2
			plier(R, aR + axe * serre, nil, R.r1.LookVector)
			plier(L, aL - axe * serre, nil, L.r1.LookVector)
		end
	end
	cheville(R, dp, solY) cheville(L, dp, solY)
	dR, dL = enfonce(R), enfonce(L)
	local deux = math.min(dR, dL)
	for _, x in ipairs({ { R, dR }, { L, dL } }) do -- le genou ne se replie pas à fond : c'est le bassin qui remonte
		if x[2] > 0 then
			local o = x[1]
			local v = o.v1 + o.v2 + Vector3.new(0, x[2], 0)
			deux = math.max(deux, math.min(x[2], x[2] * lisse(0.98 - v.Magnitude, 0, 0.25)))
		end
	end
	cp.haut = deux >= cp.haut and deux or deux + (cp.haut - deux) * exp(-dt * 14)
	if cp.haut < 0.003 and deux == 0 then cp.haut = 0 end
	local monte = Vector3.new(0, cp.haut, 0)
	for _, x in ipairs({ { R, dR }, { L, dL } }) do
		local o, d = x[1], x[2]
		if d > 0.002 or cp.haut > 0 then
			local but = o.p + o.v1 + o.v2 + Vector3.new(0, d, 0)
			o.p += monte
			plier(o, but, nil, o.r1.LookVector)
		end
		if typ == "ArmingSword" and cp.chev > 0.01 then cheville(o, dp, solY, PLI - rad(16) * cp.chev) end
		charniere(o)
		ecrire(o)
	end
	if cp.haut > 0 then j.Root.Transform = j.Root.Transform + monte LT = LT + monte end

	-- 4) buste face à l'adversaire pendant les pas en garde (rapière : déjà fait par ses poses ; dagues : posture de marche à part)
	local plat = root.CFrame:VectorToObjectSpace(root.AssemblyLinearVelocity) * Vector3.new(1, 0, 1)
	local allure = plat.Magnitude
	local garde = char:GetAttribute("Guarding") == true and not s.action and not s.linger and (opt.garde or 0) > 0.98
	if not garde then cp.gT = now end
	if typ ~= "Rapier" and typ ~= "Dagger" and typ ~= "Fists" then
		local cle = typ .. (char:FindFirstChild("BouclierBras") and "+" or "") .. (char:GetAttribute("GardeDir") or "")
		if cp.gCle ~= cle then cp.gCle = cle cp.gT = now end
		local utR = (LT * j.Waist.Transform).Rotation
		local lacet = math.atan2(-utR.LookVector.X, -utR.LookVector.Z)
		if garde and allure < 0.3 and now - (cp.gT or now) > 0.6 then
			FACE[cle] = FACE[cle] and FACE[cle] + (lacet - FACE[cle]) * math.min(1, dt * 2) or lacet
		end
		local but = 0
		if garde and FACE[cle] and allure > 0.3 then
			local e = (lacet - FACE[cle] + math.pi) % (2 * math.pi) - math.pi
			but = e - clamp(e, -rad(6), rad(6))
		end
		cp.face = (cp.face or 0) + (but - (cp.face or 0)) * (1 - exp(-dt * 12))
		if abs(cp.face) > 0.002 then
			local tete = utR * j.Neck.Transform.Rotation
			local neuf = CFrame.Angles(0, -cp.face, 0) * utR
			j.Waist.Transform = (LT.Rotation:Inverse() * neuf).Rotation + j.Waist.Transform.Position
			j.Neck.Transform = (neuf:Inverse() * tete).Rotation + j.Neck.Transform.Position
		end
	end

	-- 4 bis) 02/01 : épée d'armes : buste très tourné, la tête ne se dévisse pas pour garder l'adversaire : au-delà de 58°, elle suit le buste (74° au plus)
	if typ == "ArmingSword" then
		local T = j.Neck.Transform
		local axe, a = T:ToAxisAngle()
		if a > 1.012 then j.Neck.Transform = CFrame.fromAxisAngle(axe, 1.012 + 0.28 * (1 - exp((1.012 - a) / 0.28))) + T.Position end
	end
	-- 5) bras et arme
	cp.kBras += ((opt.bras and 1 or 0) - cp.kBras) * (1 - exp(-dt * 10))
	if cp.kBras > 0.02 then
		local UT = LT * j.Waist.C0 * j.Waist.Transform * j.Waist.C1:Inverse()
		local TE = UT * j.Neck.C0 * j.Neck.Transform * j.Neck.C1:Inverse()
		local corps = { { UT, demi(char, "UpperTorso") }, { LT, demi(char, "LowerTorso") }, { TE, demi(char, "Head") } }
		local bD, bG = os2(j, "RS", "RE", "RW", UT), os2(j, "LS", "LE", "LW", UT)
		local bouclier = char:FindFirstChild("BouclierBras") ~= nil
		local gauchePrise = bouclier or char:FindFirstChild("DagueMainGauche") ~= nil or char:FindFirstChild("HacheMainGauche") ~= nil
		-- arme
		local zones = table.clone(corps)
		local dq, dt2 = demi(char, "RightUpperLeg"), demi(char, "RightLowerLeg")
		for _, o in ipairs({ R, L }) do
			zones[#zones + 1] = { CFrame.new(o.p + o.v1 * 0.5) * o.r1, dq }
			zones[#zones + 1] = { CFrame.new(o.p + o.v1 + o.v2 * 0.5) * o.r2, dt2 }
		end
		local mainG = bG.p + bG.v1 + bG.v2 + bG.r3 * bG.bout
		local function degager(b, modele, main)
			local h = CFrame.new(b.p + b.v1 + b.v2 + b.r3 * b.bout) * b.r3
			local P, W, pres = points(modele, main), V0, math.huge
			for tour = 1, 3 do
				local pire, pv = 0.004, nil
				for _, p in ipairs(P) do
					local q = h * p + W
					if tour == 1 and b == bD then pres = math.min(pres, (q - mainG).Magnitude) end
					for _, z in ipairs(zones) do
						if (q - z[1].Position).Magnitude < 1.15 then
							local v = sortir(q, z[1], z[2], 0.02)
							if v and v.Magnitude > pire then pire, pv = v.Magnitude, v end
						end
					end
				end
				if not pv then break end
				W += pv
			end
			-- pointe sous le sol (coup piqué vers un adversaire collé) : le poignet la relève
			local leve, axe = 0, nil
			if b == bD and opt.sol and not (an and an.akind == "signature") then
				local main0 = h.Position
				for _, p in ipairs(P) do
					local q = h * p + W
					local d, r = solY + 0.04 - q.Y, q - main0 - W
					if d > 0 and r.Magnitude > 0.6 then
						local a = math.asin(clamp(d / r.Magnitude, 0, 0.6))
						if a > leve then leve, axe = a, r:Cross(Vector3.yAxis) end
					end
				end
			end
			return borne(W, 0.45), pres, leve, axe
		end
		local W, deuxMains, WG = V0, false, V0
		if outil and typ ~= "Flail" and typ ~= "Bow" and char:FindFirstChild("RightHand") then
			local pres, leve, axe
			W, pres, leve, axe = degager(bD, outil, char.RightHand)
			if axe and axe.Magnitude > 1e-3 then cp.pAxe = axe.Unit end
			cp.pointe = (cp.pointe or 0) + (leve - (cp.pointe or 0)) * (1 - exp(-dt * (leve > (cp.pointe or 0) and 60 or 10)))
			deuxMains = DEUX[typ] and not gauchePrise and pres < 0.42
		end
		for _, nom in ipairs(GAUCHES) do
			local g = char:FindFirstChild(nom)
			if g and char:FindFirstChild("LeftHand") then WG = degager(bG, g, char.LeftHand) end
		end
		cp.arme, cp.armeG = vers(cp.arme, W, dt, 70, 10), vers(cp.armeG or V0, WG, dt, 70, 10)
		-- avant-bras
		local function bras(o)
			local C, H, mc, mh = V0, V0, 0, 0
			for _, u in ipairs(SEGMENTS) do
				local q = o.p + o.v1 + o.v2 * math.min(u, 1) + (u > 1 and o.r3 * o.bout or V0)
				for _, z in ipairs(corps) do
					local v = sortir(q, z[1], z[2], 0)
					if v then
						local m = v.Magnitude
						local u1 = math.min(u, 1)
						if m * (1 - u1) > mc then mc = m * (1 - u1) C = v * (1.35 - 0.35 * u1) end
						if m * u1 > mh then mh = m * u1 H = v * u1 end
					end
				end
			end
			return borne(C, 0.5), borne(H, 0.45)
		end
		for cote, o in pairs({ R = bD, L = bG }) do
			local C, H = V0, V0
			if not (cote == "L" and bouclier) then C, H = bras(o) end
			C, H = C + cp.rc[cote], H + cp.rm[cote]
			cp.c[cote], cp.m[cote] = vers(cp.c[cote], C, dt, 40, 10), vers(cp.m[cote], H, dt, 40, 10)
		end
		-- épée d'armes : en garde, le bras gauche accompagne les pas : le poing avance quand le pied droit avance, le coude s'ouvre et se referme
		local vieH, vieC = V0, V0
		if typ == "ArmingSword" and not bouclier then
			local dir = allure > 0.5 and plat.Unit or cp.dir or Vector3.new(0, 0, -1)
			cp.dir = dir
			local pied = ((L.p + L.v1 + L.v2) - (R.p + R.v1 + R.v2)):Dot(dir)
			cp.piedM = (cp.piedM or pied) + (pied - (cp.piedM or pied)) * (1 - exp(-dt * 1.6))
			cp.piedS = (cp.piedS or 0) + (clamp(pied - cp.piedM, -0.9, 0.9) - (cp.piedS or 0)) * (1 - exp(-dt * 11))
			local libre = not s.action and not s.linger
			cp.vie = (cp.vie or 0) + (((garde and allure > 0.6) and 1 or 0) - (cp.vie or 0)) * (1 - exp(-dt * 6))
			local marche = (libre and (opt.garde or 0) < 0.05) and lisse(allure, 1.5, 4) * (1 - lisse(allure, 11, 15)) * (char:GetAttribute("Crouching") and 0.6 or 1) or 0
			cp.vieM = (cp.vieM or 0) + (marche - (cp.vieM or 0)) * (1 - exp(-dt * 6))
			local q = cp.piedS * cp.vie
			vieH = dir * (-0.24 * q) + Vector3.new(-0.04 * q, 0.09 * q - 0.05 * abs(q), 0)
			vieC = Vector3.new(-0.22 * abs(q), 0.12 * q, 0.30 * q)
			if cp.vieM > 0.01 then -- marche épée en main : le bras libre balance depuis l'épaule, le coude plie en passant devant
				local w = cp.piedS * cp.vieM
				vieH += dir * (-0.50 * w) + Vector3.new(0, 0.30 * math.max(0, -w) + 0.06 * math.max(0, w), 0)
				vieC += dir * (0.20 * w)
			end
		end
		local k = cp.kBras
		local pD, pG = cp.arme + cp.m.R, cp.armeG + cp.m.L
		if deuxMains then pD = borne(cp.arme + cp.m.R + cp.m.L, 0.45) pG = pD end
		pG += vieH
		for _, x in ipairs({ { bD, pD, cp.c.R, true }, { bG, pG, cp.c.L + vieC, not bouclier } }) do
			local o, pousse, coude, act = x[1], x[2] * k, x[3] * k, x[4]
			if act then
				local but = o.p + o.v1 + o.v2 + pousse
				local d = but - o.p
				local plie = d.Magnitude
				if plie < 0.66 and not deuxMains then but = o.p + d.Unit * (plie + (0.66 - plie) * 0.9 * k) end
				local touche = pousse.Magnitude > 0.002 or coude.Magnitude > 0.002 or plie < 0.66
				if touche then plier(o, but, coude, UT.LookVector * -1) end
				if not deuxMains then -- ce qui reste dans le corps après le déplacement : ajouté petit à petit aux images suivantes
					local cote = o == bD and "R" or "L"
					local C, H = bras(o)
					local g, f = math.min(1, dt * 25), exp(-dt * 7)
					cp.rc[cote], cp.rm[cote] = borne(cp.rc[cote] * f + C * g, 0.3), borne(cp.rm[cote] * f + H * g, 0.3)
				end
				if o == bD and not deuxMains and cp.pAxe and (cp.pointe or 0) > 0.003 then o.r3 = (CFrame.fromAxisAngle(cp.pAxe, cp.pointe * k) * o.r3).Rotation touche = true end
				if o == bD and typ == "ArmingSword" then -- coup enchaîné paré très tôt : le poignet ne casse pas, la lame cède un peu
					local u, f = o.v2.Unit, -o.r3.UpVector
					local pli, axe = math.acos(clamp(u:Dot(f), -1, 1)), f:Cross(u)
					if pli > rad(46) and axe.Magnitude > 1e-3 then o.r3 = (CFrame.fromAxisAngle(axe.Unit, (pli - rad(46)) * 0.8 * k) * o.r3).Rotation touche = true end
				end
				if touche then ecrire(o) end
			end
		end
	else
		cp.arme, cp.armeG = V0, V0 cp.c.R, cp.c.L, cp.m.R, cp.m.L = V0, V0, V0, V0
	end
	for nom, jt in pairs(j) do cp.ecrit[nom] = jt.Transform end
end
return M
