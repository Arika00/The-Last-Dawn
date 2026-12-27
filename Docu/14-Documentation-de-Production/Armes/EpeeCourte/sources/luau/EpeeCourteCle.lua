-- EpeeCourteCle : gestes de l'épée courte (Épée d'armes) façon Centurion, dessinés dans Blender (cc.py et suivants). Même calcul que Blender.
-- Pied gauche devant partout. Une seule fonction de pose pour les gardes, les tenues, les coups, les esquives et la course : tout part d'une pose et revient à une pose du même calcul.
-- Le roulis de la lame est une piste (ro) : la main ne tourne jamais toute seule. pr : inclinaison de l'épée dans le poing (l'avant-bras passe derrière la lame à l'estoc).
local D = require(script.Parent:WaitForChild("EpeeCourteCourbes"))
local DR = require(script.Parent:WaitForChild("EpeeCourteRelatifs"))
local DC = require(script.Parent:WaitForChild("EpeeCourteChocs")) -- coup bloqué ou paré
local DB = require(script.Parent:WaitForChild("EpeeCourteBouclier")) -- bras gauche avec le bouclier
local courbe = require(script.Parent:WaitForChild("GrandeEpeeCle")).courbe
local M = {}
local CF, V, rad, deg = CFrame.new, Vector3.new, math.rad, math.deg
local GRIP = CFrame.new(0, -.06, .0864, 0, 0, -1, 1, 0, 0, 0, -1, 0)
local GI = GRIP:Inverse().Rotation
local PRISE = nil -- Tool.Grip de l'arme (CombatConfig), pour l'inclinaison dans le poing
local MAIN_G = CFrame.fromEulerAnglesYXZ(rad(-8), 0, rad(4))
local JN = { "Root", "Waist", "Neck", "RS", "RE", "RW", "LS", "LE", "LW", "RH", "RK", "RA", "LH", "LK", "LA" }
local PISTES = { "bx","by","bz","ba","bb","bc","ca","cb","cc","na","nb","nc","px","py","pz","th","psi","ro","pr","gx","gy","gz","rx","ry","rz","rp","rl","lx","ly","lz","lp","ll","cr","cl","ce","ci" }
local PB = { "ux","uy","uz","us","ut","uw" } -- bouclier : poignet (depuis le bassin), bascule du coude, pronation, inclinaison du poignet
for _, k in ipairs(PB) do PISTES[#PISTES + 1] = k end
local function avecU(v, u) for i, k in ipairs(PB) do v[k] = u[i] end return v end
local function rot(x, y, z) return CFrame.Angles(0, rad(z), 0) * CFrame.Angles(0, 0, -rad(y)) * CFrame.Angles(rad(x), 0, 0) end
local function orient(v)
	local u = v.Unit
	local a = V(-u.Z, 0, u.X)
	if a.Magnitude < 1e-6 then return CFrame.identity end
	return CFrame.fromAxisAngle(a.Unit, math.acos(math.clamp(-u.Y, -1, 1)))
end
local function segment(u, x) local y = -u.Unit return CFrame.fromMatrix(Vector3.zero, x, y, x:Cross(y)) end
local function doux(x) x = math.clamp(x, 0, 1) return x * x * (3 - 2 * x) end
M.doux = doux
local LMAX, LJ = 1.9375 * .985, 2.25 * .9995
local function baseLame(v) return CFrame.Angles(0, rad(v.psi), 0) * CFrame.Angles(rad(v.th - 90), 0, 0) end
local function bras(sh, but, h)
	local vv = but - sh
	local L = math.clamp(vv.Magnitude, .2, LMAX)
	local u = vv.Unit
	vv = u * L
	local pole = (h - u * h:Dot(u)).Unit
	local x = (.9375 ^ 2 - 1 + L * L) / (2 * L)
	local e = u * x + pole * math.sqrt(math.max(0, .9375 ^ 2 - x * x))
	return e, vv - e
end
-- bras qui porte le bouclier : vraie charnière au coude ; la face du bouclier est l'extérieur de la main
local function brasBouclier(v, B, chest)
	local sh = (B * CF(-.8125, 1.3125, 0)).Position
	local vv = V(v.bx + v.ux, v.by + v.uy, v.bz + v.uz) - sh
	local L = math.clamp(vv.Magnitude, .35, LMAX)
	local u = vv.Unit
	vv = u * L
	local h = chest:VectorToWorldSpace(V(-.74, -1, .45))
	h = CFrame.fromAxisAngle(u, rad(v.us)):VectorToWorldSpace((h - u * h:Dot(u)).Unit)
	local x = (.9375 ^ 2 - 1 + L * L) / (2 * L)
	local e = u * x + h * math.sqrt(math.max(0, .9375 ^ 2 - x * x))
	local f = vv - e
	local axe = e.Unit:Cross(f.Unit).Unit
	local A, F = segment(e, axe), segment(f, axe)
	return chest:Inverse() * A, A:Inverse() * F, CFrame.Angles(0, rad(v.ut), 0) * CFrame.Angles(0, 0, rad(v.uw))
end
local function pose(v, roulis)
	local o = {}
	local root = CF(v.bx, v.by, v.bz) * rot(v.ba, v.bb, v.bc)
	local chest = rot(v.ca, v.cb, v.cc)
	o.Root, o.Waist, o.Neck = root, root.Rotation:Inverse() * chest, chest:Inverse() * rot(v.na, v.nb, v.nc)
	local B = CF(root.Position) * chest
	local c, ce = v.cr, v.ce
	local e, f = bras((B * CF(.8125, 1.3125, 0)).Position, V(v.px, v.py, v.pz), chest:VectorToWorldSpace(V(.74 + .5 * c - .5 * ce, -1 + .9 * c + .4 * ce, .45 - .2 * c - 1.4 * ce)))
	local b = baseLame(v)
	if roulis then -- prise naturelle : le tranchant dans le plan de l'avant-bras
		local d, fu = b.UpVector, f.Unit
		local q = b:VectorToObjectSpace(-(fu - d * fu:Dot(d)))
		return deg(math.atan2(-q.Z, q.X))
	end
	local H = b * CFrame.Angles(0, rad(v.ro), 0) * CFrame.Angles(0, 0, -rad(v.pr)) * GI
	local A, F = orient(e), orient(f)
	o.RS, o.RE, o.RW = chest:Inverse() * A, A:Inverse() * F, F:Inverse() * H
	c = v.cl
	local ci = v.ci -- coude gauche ramené derrière, près du corps
	e, f = bras((B * CF(-.8125, 1.3125, 0)).Position, B * V(v.gx, v.gy, v.gz), chest:VectorToWorldSpace(V(-.74 - .5 * c + .45 * ci, -1 + .9 * c - .3 * ci, .45 - .2 * c + 1.6 * ci)))
	A, F = orient(e), orient(f)
	o.LS, o.LE, o.LW = chest:Inverse() * A, A:Inverse() * F, MAIN_G
	if v.ux ~= 0 then o.BS, o.BE, o.BW = brasBouclier(v, B, chest) end
	for _, x in ipairs({ { "R", "r", 1 }, { "L", "l", -1 } }) do
		local s, k, i = x[1], x[2], x[3]
		local hip = (root * CF(.3125 * i, -.375, 0)).Position
		local pp = rad(v[k .. "p"])
		local y = math.max(v[k .. "y"], .42 * math.abs(math.sin(pp)) - .375 * (1 - math.cos(pp))) -- la semelle ne passe jamais sous le sol
		local vv = V(v[k .. "x"], -2.625 + y, v[k .. "z"]) - hip
		if vv.Magnitude > LJ then vv = vv.Unit * LJ end
		local u, la = vv.Unit, rad(v[k .. "l"])
		local h = V(-math.sin(la) + i * .18, 0, -math.cos(la))
		local pole = (h - u * h:Dot(u)).Unit
		local x2 = vv.Magnitude / 2
		local e2 = u * x2 + pole * math.sqrt(math.max(0, 1.125 ^ 2 - x2 * x2))
		local axe = u:Cross(pole).Unit -- vraie charnière : la cuisse regarde où le genou plie
		local A2, F2 = segment(e2, axe), segment(vv - e2, axe)
		o[s .. "H"], o[s .. "K"], o[s .. "A"] = root.Rotation:Inverse() * A2, A2:Inverse() * F2, F2:Inverse() * rot(v[k .. "p"], 0, v[k .. "l"])
	end
	if math.abs(v.pr) > .05 and PRISE then o.Grip = PRISE:Inverse() * CFrame.Angles(0, 0, -rad(v.pr)) * PRISE end
	return o
end
M.poseDe = pose
local function plein(t) local v = {} for _, k in ipairs(PISTES) do v[k] = t[k] or 0 end return v end
local G = {}
for k, t in pairs(D.gardes) do G[k] = avecU(plein(t), DB.gardes[k]) end
local function tenueDe(nom) return avecU(plein(D.tenues[nom]), DB.tenues[nom]) end
local affichees = {}
function M.gardeAffichee(dir)
	if not affichees[dir] and G[dir] then affichees[dir] = pose(G[dir]) end
	return affichees[dir]
end
-- ===== GESTES RELATIFS À LA GARDE (esquives, retraite, F, défense) =====
local COMMUNES = { by = true, ry = true, ly = true, rp = true, lp = true, py = true, na = true, ca = true, gx = true, gy = true, gz = true, th = true }
local relF = {}
local function relatif(nom) -- un geste, ou deux esquives ajoutées (« EsqAvant+EsqDroite ») pour les diagonales
	local r = relF[nom]
	if r then return r end
	local a, b = nom:match("^(%w+)%+(%w+)$")
	local function lire(n)
		local f = {}
		for k, c in pairs(DR[n]) do if k ~= "dur" then f[k] = courbe(c) end end
		return f, DR[n].dur
	end
	if not a then
		local f, dur = lire(nom)
		r = { dur = dur, v = function(k, t) return f[k] and f[k](t) or 0 end, cles = f }
	else
		local fa, da = lire(a)
		local fb, db = lire(b)
		local cles = {}
		for k in pairs(fa) do cles[k] = true end
		for k in pairs(fb) do cles[k] = true end
		r = { dur = da, cles = cles, v = function(k, t)
			local m = (fa[k] and fb[k] and COMMUNES[k]) and .5 or .72
			return m * ((fa[k] and fa[k](t) or 0) + (fb[k] and fb[k](t * db / da) or 0))
		end }
	end
	relF[nom] = r
	return r
end
function M.poseRel(nom, dir, t)
	local r = relatif(nom)
	local v = table.clone(G[dir])
	for k in pairs(r.cles) do v[k] += r.v(k, t) end
	return pose(v)
end
function M.clesRel(nom, dir)
	local dur = relatif(nom).dur
	local n, K = math.round(dur * 60) + 1, {}
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = M.poseRel(nom, dir, i / (n - 1) * dur) } end
	return K, dur
end
-- ===== GESTES =====
local clips = {}
local function clip(nom)
	local c = clips[nom]
	if c then return c end
	local d = D.clips[nom] or DB.gestes[nom]
	local g = G[d.g0]
	c = { dur = d.dur, f = {}, pr = d.pr ~= nil }
	for _, k in ipairs(PISTES) do
		local base, p, t = g[k], d[k], nil
		t = {}
		if not p or p[1] > 0 then t = { 0, base } end
		if p then for i = 1, #p, 2 do t[#t + 1] = p[i] t[#t + 1] = p[i + 1] == 1e9 and base or p[i + 1] end end
		if t[#t - 1] < d.dur - 1e-3 then t[#t + 1] = d.dur t[#t + 1] = base end
		c.f[k] = courbe(t)
	end
	local b = DB.clips[nom]
	if b then for i, k in ipairs(PB) do
		local t = {}
		for _, x in ipairs(b) do t[#t + 1] = x[1] t[#t + 1] = x[i + 1] end
		c.f[k] = courbe(t)
	end end
	function c.v(t) local o = {} t = math.clamp(t, 0, c.dur) for k, f in pairs(c.f) do o[k] = f(t) end return o end
	clips[nom] = c
	return c
end
local function avecPrise(o) o.Grip = o.Grip or CFrame.identity return o end
function M.pose(nom, t)
	local c = clip(nom)
	local o = pose(c.v(t))
	return c.pr and avecPrise(o) or o
end
function M.duree(nom) return clip(nom).dur end
function M.cles(nom)
	local c = clip(nom)
	local n, K = math.round(c.dur * 60) + 1, {}
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = M.pose(nom, i / (n - 1) * c.dur) } end
	return K
end
-- ===== PASSAGES DIRECTS : d'où qu'en soit la lame, vers la suite ; position et vitesse continues =====
function M.etat(nom, t)
	local c = clip(nom)
	local t0, t1 = math.max(t - .002, 0), math.min(t + .002, c.dur)
	local a, b, d = c.v(t0), c.v(t1), {}
	for k in pairs(a) do d[k] = (b[k] - a[k]) / math.max(t1 - t0, .002) end
	return { v = c.v(t), d = d, src = nom, pr = c.pr, t = t }
end
function M.fixe(nom) -- garde ou tenue de repos, immobile : point de départ ou d'arrivée d'un passage
	local d = {}
	for _, k in ipairs(PISTES) do d[k] = 0 end
	return { v = table.clone(G[nom]), d = d, src = nom == "REPOS" and nom or "GARDE_" .. nom }
end
function M.repos() return M.fixe("REPOS") end
local ORDRE = { GAUCHE = 1, DROITE = 2, HAUT = 3 }
local function entreAxes(a, b, u) -- garde qui passe d'un axe à l'autre (u : 0 à 1), dans l'ordre GAUCHE, DROITE, HAUT
	local A, B, bo = G[a], table.clone(G[b]), D.bossesAxes[a .. "_" .. b] or {}
	B.ro += 360 * math.round((A.ro - B.ro) / 360)
	local s, w, v = doux(u), math.sin(math.pi * u) ^ 2, {}
	for _, k in ipairs(PISTES) do v[k] = A[k] + (B[k] - A[k]) * s + (bo[k] or 0) * w end
	for i, k in ipairs(PB) do v[k] += DB.bossesAxes[a .. "_" .. b][i] * w end
	return v
end
function M.entre(a, b, t) -- la garde affichée pendant qu'elle change d'axe : point de départ d'un passage
	local E = M.fixe(b)
	E.v = ORDRE[a] < ORDRE[b] and entreAxes(a, b, t) or entreAxes(b, a, 1 - t)
	return E
end
function M.gardeDe(nom) return (D.clips[nom] or DB.gestes[nom]).g0 end
function M.passage(E, vers, tIN, T, bosse, kF) -- kF : vitesse du geste d'arrivée (coup ralenti ou riposte)
	local F = tIN and M.etat(vers, tIN) or M.fixe(vers) -- sans instant : une garde ou la tenue de repos
	if tIN and kF and math.abs(kF - 1) > .01 then for k, x in pairs(F.d) do F.d[k] = x * kF end end
	local bo = bosse
	if not bo then -- détour de la lame : réglé pour un enchaînement au plus tôt ; plus le coup est fini, moins il en faut
		local tot, axe = D.bosses[E.src .. "_" .. ((tIN or vers == "REPOS") and vers or "GARDE_" .. vers)] or {}, E.src:gsub("^GARDE_", "")
		local k = E.src ~= axe and 0 or (axe == "DROITE" or axe == "GAUCHE" or axe == "HAUT") and math.clamp((.72 - (E.t or 1)) / .1, 0, 1) or 1
		local tard = D.bosses["TARD_" .. axe .. "_" .. vers] or {}
		bo = {}
		for q, x in pairs(tot) do bo[q] = x * k end
		for q, x in pairs(tard) do bo[q] = (bo[q] or 0) + x * (1 - k) end
		if E.retour then -- E, deux clics ou estoc déjà presque revenus : le détour prévu pour la fin du geste retournait le coude, on passe à celui de la tenue
			local w = doux(E.retour)
			for q, x in pairs(bo) do bo[q] = x * (1 - w) end
			for q, x in pairs(E.versRepos and D.bosses["REPOS_" .. vers] or {}) do bo[q] = (bo[q] or 0) + x * w end
		end
	end
	do -- bouclier : son propre détour, pour laisser passer la lame
		local cle = E.src .. "_" .. ((tIN or vers == "REPOS") and vers or "GARDE_" .. vers)
		local axe = E.src:gsub("^GARDE_", "")
		local k = E.src ~= axe and 0 or (axe == "DROITE" or axe == "GAUCHE" or axe == "HAUT") and tIN and math.clamp((.72 - (E.t or 1)) / .1, 0, 1) or 1
		local a, b = DB.bosses[cle], tIN and DB.bosses["TARD_" .. axe .. "_" .. vers]
		if a or b then
			bo = table.clone(bo)
			for i, n in ipairs(PB) do bo[n] = (a and a[i] or 0) * k + (b and b[i] or 0) * (1 - k) end
		end
	end
	T = math.max(T, .08)
	F.v.ro += 360 * math.round((E.v.ro - F.v.ro) / 360)
	local pas = {}
	for _, s in ipairs({ "r", "l" }) do -- le pied qui change de place se lève
		local d = math.sqrt((F.v[s .. "x"] - E.v[s .. "x"]) ^ 2 + (F.v[s .. "z"] - E.v[s .. "z"]) ^ 2)
		if d > .12 then pas[s .. "y"] = math.min(.14, .3 * d) end
	end
	local R = { T = T, vers = vers }
	local function v(t)
		local u = math.clamp(t / T, 0, 1)
		local u2, u3 = u * u, u * u * u
		local h0, h1, h2, h3 = 2 * u3 - 3 * u2 + 1, u3 - 2 * u2 + u, 3 * u2 - 2 * u3, u3 - u2
		local bm, o = math.sin(math.pi * u) ^ 2, {}
		for k, x in pairs(E.v) do o[k] = h0 * x + h1 * T * E.d[k] + h2 * F.v[k] + h3 * T * F.d[k] + ((bo[k] or 0) + (pas[k] or 0)) * bm end
		return o
	end
	local pr = E.pr or F.pr
	function R.pose(t) local o = pose(v(t)) return pr and avecPrise(o) or o end
	function R.etat(t)
		local t0, t1, d = math.max(t - .002, 0), math.min(t + .002, T), {}
		local a, b = v(t0), v(t1)
		for k in pairs(a) do d[k] = (b[k] - a[k]) / (t1 - t0) end
		return { v = v(t), d = d, src = E.src, pr = pr, versRepos = vers == "REPOS", retour = not tIN and E.src ~= "DROITE" and E.src ~= "GAUCHE" and E.src ~= "HAUT" and math.clamp(t / T, 0, 1) or nil }
	end
	return R
end
-- ===== COUP ARRÊTÉ : la réaction part de la pose vraiment affichée. BLOQUE : la lame bute, rebondit, revient. PARE : la lame est chassée, le corps est emporté, le pied droit rattrape =====
local ARME = { cr = true, ce = true, pr = true, ro = true, ux = true, uy = true, uz = true, us = true, ut = true, uw = true }
local SUIVI = { "px", "py", "pz", "th", "psi", "ro", "cc", "bc", "ca" } -- pris un peu en arrière sur le geste : la lame repart d'où elle vient
function M.choc(v0, nom, tc, quoi, dur, vers) -- vers : garde (ou REPOS) où la lame revient
	local S = DC[quoi]
	local E = S and S[nom]
	if not E then return end
	dur = dur or S.dur
	local k, vr, g, m = dur / S.dur, clip(nom).v(math.max(tc - S.rec, 0)), table.clone(G[vers]), #E
	vr.ro += 360 * math.round((v0.ro - vr.ro) / 360)
	g.ro += 360 * math.round((v0.ro - g.ro) / 360)
	local T, C = { 0 }, { v0 }
	for i, d in ipairs(E) do
		local v = table.clone(v0)
		if i > 1 then for _, q in ipairs(SUIVI) do v[q] = vr[q] end end
		local u = doux((i - 1) / m)
		for q in pairs(ARME) do v[q] = v0[q] + (g[q] - v0[q]) * u end
		for q, x in pairs(d) do v[q] += x end
		if quoi == "PARE" and i == m then for _, q in ipairs(PISTES) do if not ARME[q] then v[q] = .5 * v[q] + .5 * g[q] end end end
		T[i + 1], C[i + 1] = S.t[i] * k, v
	end
	T[m + 2], C[m + 2] = dur, g
	local F = {}
	for _, q in ipairs(PISTES) do
		local t = {}
		for i, x in ipairs(T) do t[#t + 1] = x t[#t + 1] = C[i][q] end
		F[q] = courbe(t)
	end
	local b1, b2 = E.b1, E.b2
	if vers == "REPOS" then b1, b2 = E.r1, E.r2 end
	local n, K = math.round(dur * 60) + 1, {}
	for i = 0, n - 1 do
		local t, v = i / (n - 1) * dur, {}
		for q, f in pairs(F) do v[q] = f(t) end
		local w1 = t < .6 * dur and math.sin(math.pi * t / (.6 * dur)) ^ 2 or 0
		local w2 = t > .3 * dur and math.sin(math.pi * (t - .3 * dur) / (.7 * dur)) ^ 2 or 0
		for q, x in pairs(b1) do v[q] += x * w1 end
		for q, x in pairs(b2) do v[q] += x * w2 end
		K[i + 1] = { i / (n - 1), {}, "lin", cf = avecPrise(pose(v)) }
	end
	return K, dur
end
-- ===== GARDES AFFICHÉES (GardesAxesR15) : même découpage que l'ancien clip : 3 gardes, 3 marches de 16 images, 3 passages d'un axe à l'autre =====
function M.clipAxes(vieux, bcl, prise) -- bcl : avec le bouclier (bras gauche, et place du bouclier dans la main)
	local dirs = { "GAUCHE", "DROITE", "HAUT" }
	local c = table.create(126)
	local a, b = 0, 0
	for i = 0, 15 do -- même calage que l'ancien cycle : GardesAxesR15 le cale sur les pas réels
		local p = vieux[4 + i]
		local d = p[10]:ToEulerAnglesYXZ() - p[13]:ToEulerAnglesYXZ()
		a += d * math.cos(2 * math.pi * i / 16) b += d * math.sin(2 * math.pi * i / 16)
	end
	local phi = math.atan2(b, a)
	local function image(i, v)
		local o, t = pose(v), table.create(16)
		for q, jn in ipairs(JN) do t[q] = o[jn] end
		if bcl then t[7], t[8], t[9], t[17] = o.BS, o.BE, o.BW, prise end
		t[16] = GRIP -- la prise des gestes : l'ancienne garde inclinait l'épée de 25° dans le poing, elle sautait au départ d'un coup
		c[i] = t
	end
	for q, d in ipairs(dirs) do
		image(q, G[d])
		for i = 0, 15 do -- pas de garde : petits pas glissés, le pied gauche reste devant ; la lame et le poing suivent à peine
			local w = 2 * math.pi * i / 16 - phi
			local v, s, k = table.clone(G[d]), math.sin(w), math.cos(w)
			v.rz -= .26 * k v.lz += .26 * k
			v.ry += .20 * math.max(0, s) v.ly += .20 * math.max(0, -s)
			v.by += -.02 + .025 * math.cos(2 * w) v.bc += 2.5 * k v.cc += 2 * k v.cb += 1.2 * s
			v.py += .025 * math.cos(2 * w) v.pz -= .03 * k v.gy += .03 * math.cos(2 * w + .6) v.gz += .05 * k v.th += 1.5 * s
			image(3 + (q - 1) * 16 + i + 1, v)
		end
	end
	for _, x in ipairs({ { "GAUCHE", "DROITE", 52, 81 }, { "DROITE", "HAUT", 82, 112 }, { "GAUCHE", "HAUT", 113, 126 } }) do
		for i = x[3], x[4] do image(i, entreAxes(x[1], x[2], (i - x[3]) / (x[4] - x[3]))) end
	end
	return c
end
-- ===== COURSE : foulée lourde et basse, un seul pli du genou par foulée, le poing gauche pompe, l'épée est tenue basse à droite, pointe vers l'avant. Phase 0 = pose du pied droit =====
local function periodique(c)
	local t = {}
	for k = -1, 1 do for i = 1, #c, 2 do t[#t + 1] = c[i] + k t[#t + 1] = c[i + 1] end end
	t[#t + 1] = 2 + c[1] t[#t + 1] = c[2]
	return courbe(t)
end
-- bras de coureur : épaule (balancement, écart), coude plié ; le poignet reste dans l'axe de l'avant-bras, la lame est portée devant, vers le haut
local function mainBras(cote, sw, co, ouv, ren)
	local s, e, o, r = rad(sw), rad(sw + co), rad(ouv), rad(ren)
	local a, b = math.sin(e) * math.cos(r), -math.cos(e) * math.cos(r)
	return V(cote * (math.sin(o) - .9375 * math.sin(r)), -math.cos(s) * math.cos(o) + .9375 * b, -math.sin(s) - .9375 * a), V(-cote * math.sin(r), b, -a)
end
local function brasCourse(v, R, L, poign, deh)
	poign, deh = rad(poign or 16), rad(deh or 10)
	local chest = rot(v.ca, v.cb, v.cc)
	local B = CF(v.bx, v.by, v.bz) * chest
	local m, f = mainBras(1, R[1], R[2], R[3], R[4])
	local p = B * (V(.8125, 1.3125, 0) + m)
	v.px, v.py, v.pz = p.X, p.Y, p.Z
	f = chest:VectorToWorldSpace(f).Unit
	local lat = (chest.RightVector * .35 + V(.65, 0, 0)).Unit
	local n = lat:Cross(f).Unit
	if n.Y <= 0 and f.Y <= .99 then n = -n end
	local d = n * math.cos(poign) + f * math.sin(poign)
	d = (d * math.cos(deh) + lat * math.sin(deh)).Unit
	v.th, v.psi = deg(math.asin(math.clamp(d.Y, -1, 1))), deg(math.atan2(-d.X, -d.Z))
	v.cr, v.ce, v.pr = -1.3, -.7, 0
	m = mainBras(-1, L[1], L[2], L[3], L[4])
	v.gx, v.gy, v.gz, v.cl, v.ci = -.8125 + m.X, 1.3125 + m.Y, m.Z, -1.1, .75
	v.ro = pose(v, true)
	return v
end
local function brasDePhase(ph, k)
	local a, b, h = math.cos(2 * math.pi * (ph - .03)), math.cos(2 * math.pi * (ph - .07)), math.cos(4 * math.pi * (ph - .14))
	return { -9 - 29 * k * b, 86 + 8 * b + 3 * h, 10, 1 }, { -4 + 41 * k * a, 92 + 15 * a + 3 * h, 9, 8 + 8 * a }, 17 - 13 * b, 8 -- le poignet amortit : la lame hoche moins que l'avant-bras
end
local APPUI, Z0 = .22, -.88 -- 27/12 : foulée de 12 studs, bassin haut, la jambe se tend à la poussée (course7.py)
local function jambesDe(foulee, amp)
	local z1 = Z0 + APPUI * foulee
	local function m(u) return Z0 + u * foulee end
	return periodique({ 0, Z0, APPUI * .3, m(APPUI * .3), APPUI * .6, m(APPUI * .6), APPUI * .8, m(APPUI * .8) - .10, APPUI, z1 - .42, .30, 1.60, .40, 1.32, .52, .50, .64, -.40, .76, -.94, .87, -1.10, .94, -1.03 }),
		periodique({ 0, 0, APPUI * .3, 0, APPUI * .55, .02, APPUI * .8, .19, APPUI, .46, .30, .84 * amp, .40, 1.14 * amp, .52, 1.14 * amp, .64, .92 * amp, .76, .60, .87, .30, .94, .11 }),
		periodique({ 0, 6, APPUI * .22, 0, APPUI * .5, 0, APPUI * .8, -24, APPUI, -52, .30, -74, .40, -78, .52, -58, .64, -32, .76, -6, .86, 11, .94, 12 })
end
local function bouclierCourse(v, U, ph)
	local c1, s1 = math.cos(2 * math.pi * ph), math.sin(2 * math.pi * ph)
	for i, k in ipairs(PB) do v[k] = U[1][i] + U[2][i] * c1 + U[3][i] * s1 end
	return v
end
local function foulee(long, ca, by, amp, k, U) -- valeurs des courbes à la phase ph (sans les bras)
	local Z, Y, P = jambesDe(long, amp)
	local H = periodique({ .10, by - .12, .36, by + .06, .60, by - .12, .86, by + .06 })
	return function(ph)
		local function S(d) return math.cos(2 * math.pi * (ph - d)) end
		local v = plein({})
		v.by, v.bz, v.bx = H(ph % 1), -.06 + .03 * math.cos(4 * math.pi * (ph - .30)), .045 * S(.11)
		for c, d in pairs({ r = 0, l = .5 }) do
			local q = (ph - d) % 1
			v[c .. "x"], v[c .. "l"] = c == "r" and .23 or -.23, c == "r" and -4 or 4
			v[c .. "z"], v[c .. "y"], v[c .. "p"] = Z(q), math.max(0, Y(q)), P(q)
		end
		v.ba, v.bb, v.bc = ca * .55, -3.2 * S(.11), 10 * S(-.02)
		v.ca, v.cb, v.cc = ca + 1.8 * math.cos(4 * math.pi * (ph - .12)), 2.2 * S(.11), -1 - 16 * S(.03)
		v.na, v.nc = ca * .22, 0
		return bouclierCourse(v, U, ph)
	end, function(ph) return brasDePhase(ph, k) end, H, Z, Y, P
end
function M.course(n)
	local function cycle(long, ca, by, amp, k, U)
		local base, bras2 = foulee(long, ca, by, amp, k, U)
		local frames = {}
		for i = 0, n - 1 do frames[i + 1] = pose(brasCourse(base(i / n), bras2(i / n))) end
		return { f = frames, n = n, c = { stride = long, plein = true } }
	end
	return cycle(12, -12.5, -.12, 1, 1, DB.course), cycle(12.8, -17, -.16, 1.05, 1.1, DB.sprint)
end
-- ===== SAUT EN COURANT : la foulée qui s'envole. appel : dernier appui (cycle) ; saut : 0 = le pied quitte le sol, 1 = l'autre pied se pose ; amorti : les jambes plient, la foulée reprend =====
function M.sautCourse()
	local by, ca = -.12, -12.5
	local base, bras2, H, Z, Y, P = foulee(12, ca, by, 1, 1, DB.course)
	local function rail(...) return courbe({ ... }) end
	local AB, AC = rail(0, 0, .09, -.13, .16, -.05, APPUI, .12, .35, .04, .5, 0), rail(0, 0, .09, -2, APPUI, 5, .5, 0)
	local R = { appel = { f = {}, n = 32 } }
	for i = 0, 31 do
		local ph = i / 32
		local v = base(ph)
		v.by += AB(ph % .5) v.ca += AC(ph % .5)
		R.appel.f[i + 1] = pose(brasCourse(v, bras2(ph)))
	end
	local Lz, Ly, Lp = rail(0, Z(.5 + APPUI), .30, -1.05, .62, -1.36, .86, -1.22, 1, Z0), rail(0, Y(.5 + APPUI), .30, 1.05, .62, .92, .86, .36, 1, 0), rail(0, P(.5 + APPUI), .30, -8, .62, 8, .86, 13, 1, 6)
	local Tz, Ty, Tp = rail(0, Z(APPUI), .22, 1.60, .52, 1.44, .80, 1.02, 1, Z(.5)), rail(0, Y(APPUI), .22, .74, .52, 1.06, .80, 1.16, 1, Y(.5)), rail(0, P(APPUI), .22, -66, .52, -72, .80, -66, 1, P(.5))
	local By, Ca = rail(0, H(APPUI) + .12, .25, .06, .55, .03, .85, -.08, 1, H(.5)), rail(0, ca + 5, .35, -4, .65, -7, 1, ca - 1)
	for _, cote in ipairs({ "D", "G" }) do -- D : le pied droit pousse
		local S, A = { f = {}, n = 25 }, { f = {}, n = 17 }
		for i = 0, 24 do
			local u = i / 24
			local ph, e = APPUI + (.5 - APPUI) * u, math.sin(math.pi * u) ^ 2
			local b, v, c = base(ph), plein({}), Ca(u)
			v.by, v.bz, v.bx = By(u), b.bz * (1 - e) - .10 * e, b.bx * (1 - e)
			local t, l = cote == "D" and "r" or "l", cote == "D" and "l" or "r"
			v[t .. "z"], v[t .. "y"], v[t .. "p"], v[l .. "z"], v[l .. "y"], v[l .. "p"] = Tz(u), Ty(u), Tp(u), Lz(u), Ly(u), Lp(u)
			v.rx, v.lx, v.rl, v.ll = .23, -.23, -4, 4
			v.ba, v.bb, v.bc, v.ca, v.cb, v.cc = c * .5, b.bb * (1 - e), b.bc - 3 * e, c, b.cb * (1 - e), b.cc + 4 * e
			v.na, v.nc = c * .22 - 3 * e, 0
			if cote == "G" then
				v.bx, v.bb, v.bc, v.cb, v.cc = -v.bx, -v.bb, -v.bc, -v.cb, -2 - v.cc
				ph += .5
			end
			local r, g, pg = bras2(ph)
			local s = math.sin(math.pi * u)
			bouclierCourse(v, DB.course, ph)
			S.f[i + 1] = pose(brasCourse(v, { r[1] + 8 * s, r[2] - 6 * s, r[3] + 13 * s, r[4] - 8 * s }, { g[1] + 10 * s, g[2] - 22 * s, g[3] + 20 * s, g[4] - 14 * s }, pg + 6 * s, 8 + 4 * s))
		end
		for i = 0, 16 do
			local q = i / 16
			local w = q < .8 and math.sin(math.pi * math.min(1, q * 1.25)) ^ 2 or 0
			local ph = .5 + .5 * q + (cote == "G" and .5 or 0)
			local v = base(ph % 1)
			v.by -= .24 * w v.ca -= 7 * w v.ba -= 3 * w v.na += 4 * w
			local r, g, pg = bras2(ph)
			A.f[i + 1] = pose(brasCourse(v, { r[1] - 4 * w, r[2] - 10 * w, r[3] + 3 * w, r[4] }, { g[1] - 6 * w, g[2] - 14 * w, g[3] + 5 * w, g[4] }, pg, 8))
		end
		R["saut" .. cote], R["amorti" .. cote] = S, A
	end
	return R
end
-- ===== BOUCLIER AU BRAS (CombatClient.bouclierPost) : bras gauche des tenues, de la garde et des réactions =====
local bras3 = {}
local function brasDe(cle, v)
	if not bras3[cle] then local o = pose(v) bras3[cle] = { LS = o.BS, LE = o.BE, LW = o.BW } end
	return bras3[cle]
end
M.bcl = {
	repos = function() return brasDe("repos", G.REPOS) end,
	marche = function() return brasDe("marche", tenueDe("marche")) end,
	garde = function(dir) return brasDe(dir, G[dir]) end,
	reaction = function(nom, dir) return brasDe(nom .. dir, avecU(table.clone(G[dir]), DB.reactions[nom .. "_" .. dir])) end, -- ENCAISSE, DEVIE, BAISSE
}
-- pose les gestes dans CombatAnims
function M.installer(A)
	local CR = require(script.Parent.CombatRules)
	PRISE = CR.Config.WEAPONS.ArmingSword.grip or GRIP
	-- avec le bouclier au bras : les mêmes gestes ; seul le bras gauche change (BS, BE, BW dans chaque pose)
	local function geste(anim, nom, plus)
		local a = table.clone(anim)
		a.keys, a.cfKeys, a.epeeCourte, a.blendIn, a.blendOut, a.mocap, a.linger, a.lingerVals = M.cles(nom), true, nom, .05, .08, nil, nil, nil
		for k, v in pairs(plus or {}) do a[k] = v end
		return a
	end
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
		local L = geste(A["dir_ArmingSword_light_" .. dir], dir)
		A["dir_ArmingSword_light_" .. dir] = L
		if dir ~= "HAUT" then L.rayonTouche = 1.1 end -- même distance touchée qu'avant (5,2 studs) : le serveur voit l'élan avec un léger retard
		local r0 = A["dir_ArmingSword_riposte_" .. dir]
		if r0 then
			local a1, a2, b1, b2 = L.fw, L.fw + L.fa, r0.fw, r0.fw + r0.fa
			local function recale(u, x1, x2, y1, y2)
				if u <= x1 then return u / x1 * y1 elseif u <= x2 then return y1 + (u - x1) / (x2 - x1) * (y2 - y1) end
				return y2 + (u - x2) / (1 - x2) * (1 - y2)
			end
			local r = table.clone(L)
			r.dur, r.fw, r.fa, r.akind, r.keys = r0.dur, r0.fw, r0.fa, r0.akind, {}
			for i, k in ipairs(L.keys) do r.keys[i] = { recale(k[1], a1, a2, b1, b2), k[2], k[3], cf = k.cf } end
			r.enLeger = function(p) return recale(p, b1, b2, a1, a2) end
			r.enRiposte = function(p) return recale(p, a1, a2, b1, b2) end
			A["dir_ArmingSword_riposte_" .. dir] = r
		end
	end
	-- X : bras droit redessiné entre le fourreau et la tenue (la lame traversait la hanche) ; rengainer = le même geste à l'envers
	do
		local kd, ks = A.arming_draw.keys, A.arming_sheathe.keys
		local n = #kd
		local n0 = n - #D.degaine
		for i, v in ipairs(D.degaine) do
			for _, k in ipairs({ kd[n0 + i], ks[n + 1 - (n0 + i)] }) do
				k[2], k.cf = table.clone(k[2]), k.cf and table.clone(k.cf) or nil
				for q, jn in ipairs({ "RS", "RE", "RW" }) do
					local e = { v[q * 3 - 2], v[q * 3 - 1], v[q * 3] }
					k[2][jn] = e
					if k.cf then k.cf[jn] = CFrame.fromEulerAnglesYXZ(rad(e[1]), rad(e[2]), rad(e[3])) end
				end
			end
		end
	end
	-- tenues hors garde (repos complet ; en marche : les deux bras, le poing gauche fermé)
	do
		local function tenue(nom, cf)
			local p = {}
			cf = table.clone(cf)
			cf.BS, cf.BE, cf.BW = nil, nil, nil
			for j, c in pairs(cf) do
				local x, y, z = c:ToEulerAnglesYXZ()
				p[j] = { deg(x), deg(y), deg(z), c.X * 100, c.Y * 100, c.Z * 100 }
			end
			A[nom] = { pose = p, cf = cf }
		end
		local function haut(t, liste)
			local o, r = pose(plein(t)), {}
			for _, j in ipairs(liste) do r[j] = o[j] end
			return r
		end
		local BRAS = { "RS", "RE", "RW", "LS", "LE", "LW" }
		tenue("dir_ArmingSword_tenue", pose(G.REPOS))
		do -- repos vivant : le poids passe lentement d'une jambe à l'autre, deux souffles par passage ; pieds plantés (6,4 s, en boucle)
			local r, n = A.dir_ArmingSword_tenue, 64
			r.loop, r.dur, r.keys, r.cfKeys = true, 6.4, {}, true
			for i = 0, n do
				local w = 2 * math.pi * i / n
				local s, h = math.sin(w), math.sin(2 * w)
				local v = table.clone(G.REPOS)
				v.bx += .05 * s v.by += .012 * h - .012 * s * s v.bc += 1.6 * s v.cc += 1.2 * s v.cb -= 1.4 * s v.nb += 1 * s
				v.ca += .6 * h v.py += .018 * math.sin(2 * w - .5) v.px += .03 * s v.gy += .025 * math.sin(2 * w - .8) v.gx += .012 * h v.th += 1.2 * math.sin(2 * w - .9)
				r.keys[i + 1] = { i / n, {}, "lin", cf = pose(v) }
			end
		end
		tenue("dir_ArmingSword_marcheTenue", haut(D.tenues.marche, BRAS))
		tenue("dir_ArmingSword_marche", haut(D.tenues.prete, BRAS))
		tenue("arming_hold", haut(D.tenues.marche, BRAS))
		-- X : la fin du dégainé (et le début du rengainé) rejoint la nouvelle tenue
		for _, nom in ipairs({ "arming_draw", "arming_sheathe" }) do
			local a = A[nom]
			local b = table.clone(a)
			b.keys = table.clone(a.keys)
			for i, k in ipairs(b.keys) do
				local u = nom == "arming_draw" and k[1] or 1 - k[1]
				local w = doux((u - .72) / .28)
				if w > 0 then
					local n = table.clone(k)
					n.cf, n[2] = table.clone(k.cf), table.clone(k[2])
					for j, c in pairs(A.arming_hold.cf) do
						n.cf[j] = n.cf[j]:Lerp(c, w)
						local x, y, z = n.cf[j]:ToEulerAnglesYXZ()
						n[2][j] = { deg(x), deg(y), deg(z) }
					end
					b.keys[i] = n
				end
			end
			A[nom] = b
		end
	end
	-- esquives, retraite, coup de pied, défense : dessinés sur la garde tenue (elles la reprennent exactement)
	for nom, r in pairs({
		pas_right = { "EsqDroite", true }, pas_left = { "EsqGauche", true }, esqAv = { "EsqAvant", true }, recul = { "Recul", true },
		diag_right = { "Recul+EsqDroite", true }, diag_left = { "Recul+EsqGauche", true }, diagav_right = { "EsqAvant+EsqDroite", true }, diagav_left = { "EsqAvant+EsqGauche", true },
		pied = { "Pied" }, ebranle = { "Ebranle" }, bloc = { "Bloc" }, parade = { "Parade" }, touche = { "Touche" }, ressaisir = { "Ressaisir" },
		epaule = { "Epaule", true }, chasse = { "Ebranle", nil, .95 },
	}) do
		for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
			local k, dur = M.clesRel(r[1], dir)
			A["dir_ArmingSword_" .. nom .. "_" .. dir] = { dur = r[3] or dur, keys = k, cfKeys = true, blendIn = .05, blendOut = .1, reactionEpee = nom ~= "pied" or nil,
				bond = r[2], brise = nom == "pied" or nil, cancel = nom == "recul" and .8 or nil, dir = dir }
		end
	end
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
		local E = A["dir_ArmingSword_epaule_" .. dir]
		E.brise, E.armor, E.armorFin = true, true, .38
		-- anciens gestes : le rebond suit la lame (rebondLame), le blocage de dos se retourne puis bloque
		A["dir_ArmingSword_rebond_" .. dir] = nil
		for _, c in ipairs({ "D_", "G_" }) do A["dir_ArmingSword_blocDos_" .. c .. dir], A["dir_ArmingSword_paradeDos_" .. c .. dir] = nil, nil end
	end
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
		-- F avec le bouclier : un pas, le corps derrière, le bouclier projeté devant (contact à 0,30 s)
		local nb = "BASH_" .. dir
		A["dir_ArmingSword_bash_" .. dir] = { dur = M.duree(nb), keys = M.cles(nb), cfKeys = true, blendIn = .05, blendOut = .1, brise = true, bash = true, dir = dir }
		-- feinte : le coup est retenu, le poids recule, garde tenue ; coup qui arrive : la lame se met en travers, mêmes appuis que la garde
		local k, dur = M.clesRel("Feinte", dir)
		A["dir_ArmingSword_feinte_" .. dir] = { dur = dur, keys = k, cfKeys = true, blendIn = .001, blendOut = .1, feinte = true, reactionEpee = true, dir = dir }
		A["dir_ArmingSword_pare_" .. dir] = { cf = M.poseRel("Bloc", dir, .03) }
	end
	-- attaque en pleine course et coup vers l'arrière : partent de la tenue de repos et y reviennent
	A.dir_ArmingSword_saut_HAUT = geste(A.dir_ArmingSword_saut_HAUT, "SAUT", { blendIn = .14, blendOut = .14 })
	local tour = {} -- il se retourne par la gauche : la lame, restée à droite, suit le corps et file dans le même sens (fini à .48 s, avant le contact)
	for i = 0, 71 do tour[i + 1] = -180 * doux((i / 71 * 1.18 - .05) / .43) end
	A.dir_ArmingSword_dos_DROITE = geste(A.dir_ArmingSword_dos_DROITE, "DOS", { blendIn = .12, blendOut = .14, courbe = tour })
	A.dir_ArmingSword_epaule = A.dir_ArmingSword_epaule_HAUT
	A.dir_ArmingSword_signature_HAUT = geste(A.dir_ArmingSword_signature_HAUT, "IMPARABLE", { blendIn = .2 })
	A.dir_ArmingSword_thrust_ESTOC = geste(A.dir_ArmingSword_thrust_ESTOC, "ESTOC")
	local T = CR.timing("ArmingSword", "technique")
	A.dir_ArmingSword_technique_DROITE = geste(A.dir_ArmingSword_light_DROITE, "E", { dur = T.total, fw = T.fw, fa = T.fa, akind = "technique" })
end
return M
