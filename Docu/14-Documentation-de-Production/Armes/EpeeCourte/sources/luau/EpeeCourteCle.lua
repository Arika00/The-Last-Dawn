-- EpeeCourteCle : gestes de l'épée courte (Épée d'armes) à une main (28/12), dessinés dans Blender depuis la posture de repos (EpeePosture). Même calcul que Blender.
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
		if E.poids then -- la garde changeait d'axe : détours mêlés selon ce qu'il reste à faire
			bo = {}
			for n, p in pairs(E.poids) do for q, x in pairs(D.bosses["TARD_" .. n:gsub("^RENDU_", "") .. "_" .. vers] or {}) do bo[q] = (bo[q] or 0) + p * x end end
		end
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
		if E.poids then
			bo = table.clone(bo)
			for n, p in pairs(E.poids) do for i, x in ipairs(tIN and DB.bosses["TARD_" .. n:gsub("^RENDU_", "") .. "_" .. vers] or {}) do bo[PB[i]] = (bo[PB[i]] or 0) + p * x end end
		elseif a or b then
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
local RECUL = { BLOQUE_DROITE = .032, PARE_DROITE = .022 } -- 02/01 : le coup droit est plus vif, il revient moins loin en arrière et le bras gauche suit le buste
local BRAS_G = { "gx", "gy", "gz", "cl", "ci" }
local ELAN = { BLOQUE_DROITE = .085, PARE_DROITE = .13 } -- 02/01 : s : la vitesse du geste au moment du choc s'éteint sur ce temps au lieu de tomber à zéro d'un coup (la main tressautait)
function M.choc(v0, nom, tc, quoi, dur, vers) -- vers : garde (ou REPOS) où la lame revient
	local S = DC[quoi]
	local E = S and S[nom]
	if not E or nom ~= "GAUCHE" and tc < .42 then return end -- haut ou droite tout juste partis : l'avant-bras est encore à la verticale, rebond commun
	dur = dur or S.dur
	local rec = RECUL[quoi .. "_" .. nom]
	local tau = ELAN[quoi .. "_" .. nom]
	local e0, e1 = tau and clip(nom).v(tc - .003), tau and clip(nom).v(tc + .003)
	local k, vr, g, m = dur / S.dur, clip(nom).v(math.max(tc - (rec or S.rec), 0)), table.clone(G[vers]), #E
	vr.ro += 360 * math.round((v0.ro - vr.ro) / 360)
	g.ro += 360 * math.round((v0.ro - g.ro) / 360)
	local T, C = { 0 }, { v0 }
	for i, d in ipairs(E) do
		local v = table.clone(v0)
		if i > 1 then for _, q in ipairs(SUIVI) do v[q] = vr[q] end if rec then for _, q in ipairs(BRAS_G) do v[q] = vr[q] end end end
		local u = doux((i - 1) / m)
		for q in pairs(ARME) do v[q] = v0[q] + (g[q] - v0[q]) * u end
		for q, x in pairs(d) do v[q] += x end
		if quoi == "PARE" and i == m then for _, q in ipairs(PISTES) do if not ARME[q] then v[q] = .5 * v[q] + .5 * g[q] end end end
		T[i + 1], C[i + 1] = S.t[i] * (tau and k + (1 - k) * (1 - S.t[i] / S.dur) or k), v -- réaction courte : le rebond garde son temps, c'est le retour qui raccourcit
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
		local el = tau and t < tau and t * (1 - t / tau) ^ 2 / .006 or 0
		for q, f in pairs(F) do v[q] = f(t) + (el > 0 and (e1[q] - e0[q]) * el or 0) end
		local w1 = t < .6 * dur and math.sin(math.pi * t / (.6 * dur)) ^ 2 or 0
		local w2 = t > .3 * dur and math.sin(math.pi * (t - .3 * dur) / (.7 * dur)) ^ 2 or 0
		for q, x in pairs(b1) do v[q] += x * w1 end
		for q, x in pairs(b2) do v[q] += x * w2 end
		K[i + 1] = { i / (n - 1), {}, "lin", cf = avecPrise(pose(v)) }
	end
	return K, dur
end
-- ===== GARDE AFFICHÉE (GardesAxesR15) : elle suit l'axe demandé sans jamais s'arrêter ni repartir de zéro =====
-- 30/12 : chaque piste part de sa position, de sa vitesse et de son accélération du moment et rejoint la garde visée (quintique). Le buste part le premier,
-- le bras suit, la lame et le bras gauche finissent. Changer d'avis en route (troisième garde, retour) repart de là où est la lame.
local NOMS = { "GAUCHE", "DROITE", "HAUT" }
local TT, TA = .36, .11 -- s : passage entier ; délai minimal entre deux changements (plus court, le poignet plie)
local DUREES = {}
for _, k in ipairs(PISTES) do DUREES[k] = .31 end
for _, k in ipairs({ "bx","by","bz","ba","bb","bc","ca","cb","cc","na","nb","nc" }) do DUREES[k] = .25 end
for _, k in ipairs({ "th","psi","ro","pr" }) do DUREES[k] = .35 end
for _, k in ipairs({ "gx","gy","gz","cl","ci" }) do DUREES[k] = TT end
for _, k in ipairs(PB) do DUREES[k] = TT end
local function bossesDe(a, b) local o = table.clone(D.bossesAxes[a .. "_" .. b]) for i, k in ipairs(PB) do o[k] = DB.bossesAxes[a .. "_" .. b][i] end return o end
local function lireAxes(A, derivees) -- positions (et vitesses, accélérations) à l'instant A.t
	local t, x, v, a = A.t, {}, derivees and {}, derivees and {}
	local u = math.clamp(t / TT, 0, 1)
	local w, w1 = u * (1 - u), 1 - 2 * u
	local c0, c1, c2 = 64 * w ^ 3, 192 * w * w * w1 / TT, 384 * w * (w1 * w1 - w) / TT ^ 2
	for k, c in pairs(A.c) do
		local T, bo = DUREES[k], A.bo[k] or 0
		if t >= T then
			x[k] = c[7] + bo * c0
			if v then v[k], a[k] = bo * c1, bo * c2 end
		else
			local s = t / T
			x[k] = c[1] + s * (c[2] + s * (c[3] + s * (c[4] + s * (c[5] + s * c[6])))) + bo * c0
			if v then
				v[k] = (c[2] + s * (2 * c[3] + s * (3 * c[4] + s * (4 * c[5] + s * 5 * c[6])))) / T + bo * c1
				a[k] = (2 * c[3] + s * (6 * c[4] + s * (12 * c[5] + s * 20 * c[6]))) / T ^ 2 + bo * c2
			end
		end
	end
	return x, v, a
end
local function poidsAxes(A) -- de quelle garde vient la lame : choisit le détour
	local u = math.clamp(A.t / .31, 0, 1)
	local p, W = u ^ 3 * (10 - 15 * u + 6 * u * u), {}
	for n, x in pairs(A.W) do W[n] = x * (1 - p) end
	W[A.nom] = (W[A.nom] or 0) + p
	return W
end
local function viser(A, nom, E) -- E : la lame arrive d'un geste (M.rendre)
	local x, v, a
	if E then x, v = E.v, E.d elseif A.t < TT then x, v, a = lireAxes(A, true) A.W = poidsAxes(A) else x, A.W = G[A.nom], { [A.nom] = 1 } end
	local c, bo = {}, {}
	for _, k in ipairs(PISTES) do
		local T, x0, x1 = DUREES[k], x[k], G[nom][k]
		if k == "ro" then x1 += 360 * math.round((x0 - x1) / 360) end
		local V1, A1, d = v and v[k] * T or 0, a and a[k] * T * T or 0, x1 - x0
		c[k] = { x0, V1, A1 / 2, 10 * d - 6 * V1 - 1.5 * A1, -15 * d + 8 * V1 + 1.5 * A1, 6 * d - 3 * V1 - .5 * A1, x1 }
	end
	for n, p in pairs(A.W) do if n ~= nom then for k, b in pairs(bossesDe(n, nom)) do bo[k] = (bo[k] or 0) + p * b end end end
	A.nom, A.c, A.bo, A.t = nom, c, bo, 0
end
function M.rendre(b, E, nom) -- fin d'accompagnement : le coup confie la lame à la garde, qui la ramène d'un seul mouvement vers l'axe demandé
	b.ax = { t = 0, W = { ["RENDU_" .. nom] = 1 } }
	viser(b.ax, NOMS[b.dir], E)
end
function M.poseAxes(b)
	return avecPrise(pose(b.ax.t < TT and lireAxes(b.ax) or G[b.ax.nom]))
end
function M.calageAxes(vieux) -- calage du cycle de marche sur les pas réels (GardesAxesR15.suitLesPas)
	local a, b = 0, 0
	for i = 0, 15 do
		local d = vieux[4 + i][10]:ToEulerAnglesYXZ() - vieux[4 + i][13]:ToEulerAnglesYXZ()
		a += d * math.cos(2 * math.pi * i / 16) b += d * math.sin(2 * math.pi * i / 16)
	end
	return math.atan2(b, a) / (2 * math.pi)
end
local fixesAxes = {}
function M.tickAxes(b, dir, dt, bcl, prise) -- b.walk, b.phase : marche ; écrit b.pose (15 articulations, prise, place du bouclier)
	local A = b.ax
	if not A then A = { nom = NOMS[dir], t = 9, W = {} } b.ax = A end
	A.t += dt * b.guardTempo / 1.1
	if NOMS[dir] ~= A.nom and A.t >= TA then viser(A, NOMS[dir]) end
	b.dir = dir
	local v, cle = nil, A.nom .. (bcl and "B" or "")
	if A.t < TT then v = lireAxes(A) elseif b.walk > 0 or not fixesAxes[cle] then v = table.clone(G[A.nom]) end
	local t = v and table.create(17) or fixesAxes[cle]
	if v then
		if b.walk > 0 then -- petits pas glissés, le pied gauche reste devant ; la lame et le poing suivent à peine
			local w, m = 2 * math.pi * (b.phase - b.phi11), b.walk
			local s, k, k2 = m * math.sin(w), m * math.cos(w), m * math.cos(2 * w)
			v.rz -= .26 * k v.lz += .26 * k
			v.ry += .20 * math.max(0, s) v.ly += .20 * math.max(0, -s)
			v.by += -.02 * m + .025 * k2 v.bc += 2.5 * k v.cc += 2 * k v.cb += 1.2 * s
			v.py += .025 * k2 v.pz -= .03 * k v.gy += .03 * m * math.cos(2 * w + .6) v.gz += .05 * k v.th += 1.5 * s
		end
		local o = pose(v)
		for q, jn in ipairs(JN) do t[q] = o[jn] end
		if bcl then t[7], t[8], t[9], t[17] = o.BS, o.BE, o.BW, prise end
		t[16] = GRIP * CFrame.Angles(0, 0, rad(v.pr)) -- la prise des gestes, avec l'inclinaison de l'épée dans le poing
		if A.t >= TT and b.walk <= 0 then fixesAxes[cle] = t end
	end
	for q, c in ipairs(t) do b.pose[q] = c end
end
function M.etatAxes(b) -- la garde vraiment affichée, en route ou non : point de départ d'un coup
	local A = b.ax
	if not A then return nil end
	if A.t >= TT then return M.fixe(A.nom), A.nom end
	local x, v = lireAxes(A, true)
	return { v = x, d = v, src = "GARDE_" .. A.nom, poids = poidsAxes(A), pr = true }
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
		L.rayonPres = dir == "HAUT" and 1.5 or nil -- de très près, l'abattage touche aussi une cible décalée (CombatServer)
		L.rayonTouche = ({ DROITE = .55, GAUCHE = .7, HAUT = .6 })[dir] -- 28/12 : le bras va plus loin à une main : marge réduite pour garder la portée d'avant (5,2 studs)
		A["dir_ArmingSword_light_" .. dir] = L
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
	-- tenues hors garde (repos : EpeePosture ; en marche : les deux bras, le poing gauche fermé)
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
	-- 02/01 : E remis : direct du gauche qui ouvre la garde, puis taille montante de la hanche droite à l'épaule gauche
	if D.clips.E then
		local T = CR.timing("ArmingSword", "technique")
		A.dir_ArmingSword_technique_DROITE = geste(A.dir_ArmingSword_light_DROITE, "E", { dur = T.total, fw = T.fw, fa = T.fa, akind = "technique" })
	end
end
return M
