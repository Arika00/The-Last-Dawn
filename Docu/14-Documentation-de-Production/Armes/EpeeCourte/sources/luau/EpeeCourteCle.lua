-- EpeeCourteCle : gestes de l'épée courte (Épée d'armes) faits dans Blender (ea_clip.py, gestes.py, passages.py, relatifs.py, fourreau.py, tenues.py, course.py). Même calcul que Blender.
-- Une seule main sur l'épée : la prise du jeu ne bouge pas, la lame suit l'avant-bras (poignet le moins plié). Les gestes partent des gardes du jeu et y reviennent.
local D = require(script.Parent:WaitForChild("EpeeCourteCourbes"))
local courbe = require(script.Parent:WaitForChild("GrandeEpeeCle")).courbe
local M = {}
local CF, V, rad, deg = CFrame.new, Vector3.new, math.rad, math.deg
local GRIP = CFrame.new(0, -.06, .0864, 0, 0, -1, 1, 0, 0, 0, -1, 0)
local GI = GRIP:Inverse().Rotation
local MAIN_G = CFrame.fromEulerAnglesYXZ(rad(-10), 0, rad(5))
local JN = { "Root", "Waist", "Neck", "RS", "RE", "RW", "LS", "LE", "LW", "RH", "RK", "RA", "LH", "LK", "LA" }
local PISTES = { "bx","by","bz","ba","bb","bc","ca","cb","cc","na","nb","nc","px","py","pz","th","psi","gx","gy","gz","rx","ry","rz","rp","rl","lx","ly","lz","lp","ll","cr","cl" }
local function rot(x, y, z) return CFrame.Angles(0, rad(z), 0) * CFrame.Angles(0, 0, -rad(y)) * CFrame.Angles(rad(x), 0, 0) end
local function Ry(a) return CFrame.Angles(0, rad(a), 0) end
local function orient(v)
	local u = v.Unit
	local a = V(-u.Z, 0, u.X)
	if a.Magnitude < 1e-6 then return CFrame.identity end
	return CFrame.fromAxisAngle(a.Unit, math.acos(math.clamp(-u.Y, -1, 1)))
end
local function vrille(c)
	local axe, a = c:ToAxisAngle()
	return deg(2 * math.atan2(axe.Y * math.sin(a / 2), math.cos(a / 2)))
end
local function pres(x) return (x + 180) % 360 - 180 end
local function doux(x) x = math.clamp(x, 0, 1) return x * x * (3 - 2 * x) end
M.doux = doux
-- garde du jeu (posée par CombatAnims) : main, coudes, vrilles des bras, dans le repère du buste
local gardes = {}
-- dl : dans les gardes du jeu, l'avant-bras gauche est tourné d'un demi-tour (180), gardé pendant tout le geste ; pas dans la tenue de repos (0), comme dans la marche
local function brasGarde(q, dl)
	local DEMI = { R = 0, L = dl }
	local ch = q.Root.Rotation * q.Waist.Rotation
	local r = { q = q, dl = dl }
	for _, s in ipairs({ "R", "L" }) do
		local A = ch * q[s .. "S"].Rotation
		local F = A * q[s .. "E"].Rotation
		local H = F * q[s .. "W"].Rotation
		local e, f = -A.UpVector, -F.UpVector
		local u = (e * .9375 + f).Unit
		r[s] = { H = ch:Inverse() * H, pole = ch:VectorToObjectSpace((e - u * e:Dot(u)).Unit), a = pres(vrille(orient(e):Inverse() * A)), f = pres(vrille(orient(f):Inverse() * F) - DEMI[s]) + DEMI[s] }
	end
	return r
end
function M.garde(nom, q) gardes[nom] = brasGarde(q, nom == "REPOS" and 0 or 180) end
function M.gardeAffichee(dir) return gardes[dir] and gardes[dir].q end
local LMAX = 1.9375 * .985
-- v : pistes ; g0, w0 / g1, w1 : garde de départ / d'arrivée et leur poids (orientation des mains, coudes)
local function pose(v, g0, w0, g1, w1, dl)
	dl = dl or g0.dl
	local o = {}
	local root = CF(v.bx, v.by, v.bz) * rot(v.ba, v.bb, v.bc)
	local chest = rot(v.ca, v.cb, v.cc)
	o.Root, o.Waist, o.Neck = root, root.Rotation:Inverse() * chest, chest:Inverse() * rot(v.na, v.nb, v.nc)
	local B = CF(root.Position) * chest
	local function bras(s, i, but, c, d)
		local sh = (B * CF(.8125 * i, 1.3125, 0)).Position
		local h = chest:VectorToWorldSpace(V((.74 + .5 * c) * i, -1 + .9 * c, .45 - .2 * c)).Unit
		if w0 > 0 then h = h:Lerp(chest:VectorToWorldSpace(g0[s].pole), w0) end
		if w1 > 0 then h = h:Lerp(chest:VectorToWorldSpace(g1[s].pole), w1) end
		local vv = but - sh
		local L = math.min(vv.Magnitude, LMAX)
		local u = vv.Unit
		vv = u * L
		local pole = (h - u * h:Dot(u)).Unit
		local x = (.9375 ^ 2 - 1 + L * L) / (2 * L)
		local e = u * x + pole * math.sqrt(math.max(0, .9375 ^ 2 - x * x))
		local f = vv - e
		local H
		if d then
			local fu = f.Unit
			local X = -(fu - d * fu:Dot(d)).Unit
			H = CFrame.fromMatrix(Vector3.zero, X, d, X:Cross(d)) * GI
		else H = orient(f) * Ry(dl) * MAIN_G end
		local K = s == "L" and dl or 0
		local ta, tf = 0, K
		if w0 > 0 then H = H:Lerp(chest * g0[s].H, w0) ta += g0[s].a * w0 tf += (g0[s].f - K) * w0 end
		if w1 > 0 then H = H:Lerp(chest * g1[s].H, w1) ta += g1[s].a * w1 tf += (g1[s].f - K) * w1 end
		local A, F = orient(e) * Ry(ta), orient(f) * Ry(tf)
		o[s .. "S"], o[s .. "E"], o[s .. "W"] = chest:Inverse() * A, A:Inverse() * F, F:Inverse() * H
	end
	local lame = (Ry(v.psi) * CFrame.Angles(rad(v.th - 90), 0, 0)).UpVector
	bras("R", 1, V(v.px, v.py, v.pz), v.cr, lame)
	bras("L", -1, B * V(v.gx, v.gy, v.gz), v.cl)
	for _, x in ipairs({ { "R", "r", 1 }, { "L", "l", -1 } }) do
		local s, k, i = x[1], x[2], x[3]
		local hip = (root * CF(.3125 * i, -.375, 0)).Position
		local vv = V(v[k .. "x"], -2.625 + v[k .. "y"], v[k .. "z"]) - hip
		if vv.Magnitude > 2.25 * .9995 then vv = vv.Unit * (2.25 * .9995) end
		local u, la = vv.Unit, rad(v[k .. "l"])
		local h = V(-math.sin(la) + i * .18, 0, -math.cos(la))
		local pole = (h - u * h:Dot(u)).Unit
		local x2 = vv.Magnitude / 2
		local e = u * x2 + pole * math.sqrt(math.max(0, 1.125 ^ 2 - x2 * x2))
		local A, F = orient(e), orient(vv - e)
		o[s .. "H"], o[s .. "K"], o[s .. "A"] = root.Rotation:Inverse() * A, A:Inverse() * F, F:Inverse() * rot(v[k .. "p"], 0, v[k .. "l"])
	end
	return o
end
-- ===== GESTES RELATIFS À LA GARDE (esquives, retraite, coup de pied, défense) : prise, coudes et vrilles de la garde tenue =====
local DR = require(script.Parent:WaitForChild("EpeeCourteRelatifs"))
local function direction(v) return (Ry(v.psi) * CFrame.Angles(rad(v.th - 90), 0, 0)).UpVector end
local function versLame(a, b) -- plus petite rotation de a vers b
	local n = a:Cross(b)
	if n.Magnitude < 1e-6 then return CFrame.identity end
	return CFrame.fromAxisAngle(n.Unit, math.acos(math.clamp(a:Dot(b), -1, 1)))
end
local function poseRel(v, g, z)
	local o = pose(v, g, 1, g, 0) -- corps et jambes
	local root, chest = o.Root, rot(v.ca, v.cb, v.cc)
	local B = CF(root.Position) * chest
	for s, i in pairs({ R = 1, L = -1 }) do
		local sh = (B * CF(.8125 * i, 1.3125, 0)).Position
		local vv = (i == 1 and V(v.px, v.py, v.pz) or B * V(v.gx, v.gy, v.gz)) - sh
		local L = math.min(vv.Magnitude, LMAX)
		local u = vv.Unit
		vv = u * L
		local h = chest:VectorToWorldSpace(g[s].pole)
		local pole = (h - u * h:Dot(u)).Unit
		local x = (.9375 ^ 2 - 1 + L * L) / (2 * L)
		local e = u * x + pole * math.sqrt(math.max(0, .9375 ^ 2 - x * x))
		local A, F = orient(e) * Ry(g[s].a), orient(vv - e) * Ry(g[s].f)
		o[s .. "S"], o[s .. "E"] = chest:Inverse() * A, A:Inverse() * F
		o[s .. "W"] = i == 1 and F:Inverse() * (versLame(z.d, direction(v)) * z.H) or g.q.LW.Rotation
	end
	return o
end
local axes, relF = {}, {}
local function axe(dir)
	local z = axes[dir]
	if z then return z end
	local v = {}
	for _, k in ipairs(PISTES) do v[k] = D.gardes[dir][k] or 0 end
	local g = gardes[dir]
	z = { v = v, d = direction(v), H = g.q.Root.Rotation * g.q.Waist.Rotation * g.R.H, c = {} }
	local o = poseRel(v, g, z)
	for _, j in ipairs(JN) do z.c[j] = o[j]:Inverse() * g.q[j] end
	axes[dir] = z
	return z
end
-- nom : un geste, ou deux esquives ajoutées (« EsqAvant+EsqDroite ») pour les diagonales
local COMMUNES = { by = true, ry = true, ly = true, rp = true, lp = true, py = true, na = true, ca = true, gx = true, gy = true, gz = true, th = true }
local function relatif(nom)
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
-- le poignet ne plie jamais au-delà de 86° : passé 78°, la lame cède un peu
local function poignet(w)
	local u = w.UpVector
	local a = math.acos(math.clamp(u.Y, -1, 1))
	local d = a - rad(78)
	if d <= 0 then return w end
	return CFrame.fromAxisAngle(u:Cross(Vector3.yAxis).Unit, d - rad(8) * (1 - math.exp(-d / rad(8)))) * w
end
function M.poseRel(nom, dir, t)
	local r, z, g = relatif(nom), axe(dir), gardes[dir]
	local v = table.clone(z.v)
	for k in pairs(r.cles) do v[k] += r.v(k, t) end
	local o = poseRel(v, g, z)
	for _, j in ipairs(JN) do o[j] = o[j] * z.c[j] end
	o.RW = poignet(o.RW)
	return o
end
function M.clesRel(nom, dir)
	local dur = relatif(nom).dur
	local n, K = math.round(dur * 60) + 1, {}
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = M.poseRel(nom, dir, i / (n - 1) * dur) } end
	return K, dur
end
local clips = {}
local function clip(nom)
	local c = clips[nom]
	if c then return c end
	local d = D.clips[nom]
	local g = D.gardes[d.g0]
	c = { dur = d.dur, r0 = d.r0, r1 = d.r1, f = {}, g = gardes[d.g0] }
	for _, k in ipairs(PISTES) do
		local base, p, t = g[k] or 0, d[k], nil
		t = { 0, base }
		if p then for i = 1, #p, 2 do t[#t + 1] = p[i] t[#t + 1] = p[i + 1] == 1e9 and base or p[i + 1] end end
		t[#t + 1] = d.dur t[#t + 1] = base
		c.f[k] = courbe(t)
	end
	local function v(t) local o = {} t = math.clamp(t, 0, c.dur) for k, f in pairs(c.f) do o[k] = f(t) end return o end
	c.v = v
	c.d0, c.d1 = {}, {}
	local a, b = pose(v(0), c.g, 1, c.g, 0), pose(v(c.dur), c.g, 0, c.g, 1)
	for _, j in ipairs(JN) do c.d0[j], c.d1[j] = a[j]:Inverse() * c.g.q[j], b[j]:Inverse() * c.g.q[j] end
	clips[nom] = c
	return c
end
function M.pose(nom, t)
	local c = clip(nom)
	local a, b = 1 - doux(t / c.r0), doux((t - (c.dur - c.r1)) / c.r1)
	local o = pose(c.v(t), c.g, a, c.g, b)
	for _, j in ipairs(JN) do o[j] = o[j] * CFrame.identity:Lerp(c.d0[j], a) * CFrame.identity:Lerp(c.d1[j], b) end
	return o
end
function M.duree(nom) return clip(nom).dur end
function M.cles(nom)
	local c = clip(nom)
	local n, K = math.round(c.dur * 60) + 1, {}
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = M.pose(nom, i / (n - 1) * c.dur) } end
	return K
end
-- ===== PASSAGES DIRECTS : d'où qu'en soit la lame, vers l'armement du coup suivant ; position et vitesse continues =====
function M.etat(nom, t)
	local c = clip(nom)
	local a, b, d = c.v(math.max(t - .002, 0)), c.v(math.min(t + .002, c.dur)), {}
	for k in pairs(a) do d[k] = (b[k] - a[k]) / .004 end
	return { v = c.v(t), d = d, b = doux((t - (c.dur - c.r1)) / c.r1), src = nom }
end
-- tenue de repos, immobile : point de départ des gestes donnés arme basse
function M.repos()
	local v, d = {}, {}
	for _, k in ipairs(PISTES) do v[k], d[k] = D.gardes.REPOS[k] or 0, 0 end
	return { v = v, d = d, b = 0, src = "SAUT" }
end
function M.passage(E, vers, tIN, T, bosse)
	local A, F = clip(E.src), M.etat(vers, tIN)
	local bo = bosse or D.bosses[E.src .. vers] or {}
	T = math.max(T, .08)
	local b0 = A.g.dl == 0 and 0 or E.b -- la tenue de repos n'a ni prise ni coude à elle : rien à relâcher
	local pas = {}
	for _, s in ipairs({ "r", "l" }) do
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
		return o, b0 * (1 - doux(u * 2))
	end
	function R.pose(t)
		local x, b = v(t)
		local o = pose(x, A.g, 0, A.g, b, 180) -- avant-bras gauche : toujours celui de la garde (EpeeCourteRaccords le remet droit, arme basse)
		if b > 0 then for _, j in ipairs(JN) do o[j] = o[j] * CFrame.identity:Lerp(A.d1[j], b) end end
		return o
	end
	function R.etat(t)
		local a, b, d = v(math.max(t - .002, 0)), v(math.min(t + .002, T)), {}
		for k in pairs(a) do d[k] = (b[k] - a[k]) / .004 end
		local x, w = v(t)
		return { v = x, d = d, b = w, src = E.src }
	end
	return R
end
-- pose les gestes dans CombatAnims
function M.installer(A)
	local CR = require(script.Parent.CombatRules)
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT", "REPOS" }) do
		local a, q = D.poses[dir], {}
		for _, j in ipairs(JN) do
			local v = a[j]
			q[j] = CF((v[4] or 0) / 100, (v[5] or 0) / 100, (v[6] or 0) / 100) * CFrame.fromEulerAnglesYXZ(rad(v[1]), rad(v[2]), rad(v[3]))
		end
		M.garde(dir, q)
	end
	-- avec le bouclier au bras, rien ne change : les gestes d'avant sont gardés sous « _BCL » (CombatServer et CombatClient les prennent d'eux-mêmes)
	for nom, a in pairs(table.clone(A)) do
		if type(a) == "table" and nom:sub(1, 16) == "dir_ArmingSword_" and a.keys and nom:sub(-4) ~= "_BCL" and not nom:find("_technique_", 1, true) and not A[nom .. "_BCL"] then A[nom .. "_BCL"] = a end
	end
	local function geste(anim, nom, plus)
		local a = table.clone(anim)
		a.keys, a.cfKeys, a.epeeCourte, a.blendIn, a.blendOut, a.mocap, a.linger, a.lingerVals = M.cles(nom), true, nom, .05, .08, nil, nil, nil
		for k, v in pairs(plus or {}) do a[k] = v end
		return a
	end
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
		local L = geste(A["dir_ArmingSword_light_" .. dir], dir)
		A["dir_ArmingSword_light_" .. dir] = L
		if dir ~= "HAUT" then L.rayonTouche = 1.3 end -- même distance touchée qu'avec les anciens coups (le serveur voit l'élan avec un léger retard)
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
	-- tenues hors garde à une main, pied droit devant comme en garde (tenues.py) ; bouclier au bras : les anciennes, à deux mains, restent (« _BCL »)
	do
		local function tenue(nom, p)
			A[nom .. "_BCL"] = A[nom]
			local cf = {}
			for j, v in pairs(p) do
				cf[j] = CF((v[4] or 0) / 100, (v[5] or 0) / 100, (v[6] or 0) / 100) * CFrame.fromEulerAnglesYXZ(rad(v[1]), rad(v[2]), rad(v[3]))
			end
			A[nom] = { pose = p, cf = cf }
		end
		A._tenuesBCL = setmetatable({}, { __index = function(_, k) return A[k .. "_BCL"] or A[k] end })
		local T = D.tenues
		tenue("dir_ArmingSword_tenue", D.poses.REPOS)
		tenue("dir_ArmingSword_marcheTenue", T.marche)
		tenue("dir_ArmingSword_marche", T.prete)
		tenue("arming_hold", T.marche)
		-- X : la fin du dégainé (et le début du rengainé) rejoint la nouvelle tenue
		for _, nom in ipairs({ "arming_draw", "arming_sheathe" }) do
			local a = A[nom]
			A[nom .. "_BCL"] = a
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
		-- anciens gestes dessinés pied gauche devant : le rebond suit la lame (rebondLame), le blocage de dos se retourne puis bloque
		A["dir_ArmingSword_rebond_" .. dir] = nil
		for _, c in ipairs({ "D_", "G_" }) do A["dir_ArmingSword_blocDos_" .. c .. dir], A["dir_ArmingSword_paradeDos_" .. c .. dir] = nil, nil end
	end
	for _, dir in ipairs({ "DROITE", "GAUCHE", "HAUT" }) do
		-- feinte : le coup est retenu, le poids recule, garde tenue ; coup qui arrive : la lame se met en travers, mêmes appuis que la garde
		local k, dur = M.clesRel("Feinte", dir)
		A["dir_ArmingSword_feinte_" .. dir] = { dur = dur, keys = k, cfKeys = true, blendIn = .001, blendOut = .1, feinte = true, reactionEpee = true, dir = dir }
		A["dir_ArmingSword_pare_" .. dir] = { cf = M.poseRel("Bloc", dir, .03) }
	end
	-- attaque en pleine course (Warden : Rushing Slash) et coup vers l'arrière : partent de la tenue de repos et y reviennent
	A.dir_ArmingSword_saut_HAUT = geste(A.dir_ArmingSword_saut_HAUT, "SAUT", { blendIn = .14, blendOut = .14 })
	local tour = {} -- il se retourne par la gauche : la lame, restée à droite, suit le corps et file dans le même sens (fini à .48 s, avant le contact)
	for i = 0, 71 do tour[i + 1] = -180 * doux((i / 71 * 1.18 - .05) / .43) end
	A.dir_ArmingSword_dos_DROITE = geste(A.dir_ArmingSword_dos_DROITE, "DOS", { blendIn = .12, blendOut = .14, courbe = tour })
	A.dir_ArmingSword_epaule = A.dir_ArmingSword_epaule_HAUT
	A.dir_ArmingSword_signature_HAUT = geste(A.dir_ArmingSword_signature_HAUT, "IMPARABLE", { blendIn = .08 })
	A.dir_ArmingSword_thrust_ESTOC = geste(A.dir_ArmingSword_thrust_ESTOC, "ESTOC")
	local T = CR.timing("ArmingSword", "technique")
	A.dir_ArmingSword_technique_DROITE = geste(A.dir_ArmingSword_light_DROITE, "E", { dur = T.total, fw = T.fw, fa = T.fa, akind = "technique" })
end
return M
