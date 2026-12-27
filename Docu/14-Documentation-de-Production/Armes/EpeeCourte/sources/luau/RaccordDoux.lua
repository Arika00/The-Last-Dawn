-- 26/12 : ÉPÉE COURTE (Épée d'armes) : aucun saut de pose. Quand la pose visée change d'un coup (début ou fin d'un geste, d'une esquive, d'un pas, appuis
-- qui reprennent la main), l'articulation garde la pose et la vitesse affichées, puis rejoint la nouvelle pose sur un ressort amorti (~0,12 s).
-- Un geste rapide mais continu n'est pas touché : seul un changement brutal de vitesse déclenche le raccord.
local M = {}
local RESSORT, RESSORT_JAMBES = 24, 28
local SEUIL = { Root = 7, Waist = 9, Neck = 10, RH = 8, RK = 9, RA = 11, LH = 8, LK = 9, LA = 11 } -- degrés par image (60 images/s)
local SEUIL_BRAS, SEUIL_POS = 17, 0.07
local function rv(c) local axe, a = c:ToAxisAngle() return axe * a end
local function deRv(v) local m = v.Magnitude return m < 1e-6 and CFrame.identity or CFrame.fromAxisAngle(v / m, m) end
local function borne(v, m) return v.Magnitude > m and v.Unit * m or v end
local function pas(o, v, dt, w) -- ressort amorti critique
	local k, e = v + o * w, math.exp(-w * dt)
	return (o + k * dt) * e, (v - k * (w * dt)) * e
end
function M.apply(s, joints, now, dt)
	local st = s.rdoux
	if not st or now - st.t > 0.12 then st = { j = {} } s.rdoux = st end
	st.t = now
	-- pendant un geste dessiné dans Blender, la pose est continue : un pas rapide n'est pas un saut (le raccord dépassait et levait le pied)
	local ac = s.action
	local fixe = s.lo and s.lo.fixe15 or false -- faux : on frappe en marchant, les jambes passent de la marche au geste
	if ac ~= st.ac or fixe ~= st.fixe then st.ac, st.fixe, st.acT = ac, fixe, now end
	local permis = not (ac and (ac.anim.choc or fixe and now - st.acT > 0.07)) -- 28/12 : choc : la réaction part déjà de la pose affichée ; prolonger l'élan emportait le buste de 40° et la pointe dans le sol
	local neuf = ac and now - st.acT < 0.03 and 0.25 or (ac and not fixe or now - st.acT < 0.2) and 0.6 or 1 -- (0,6 : coup donné en marchant, les jambes passent de la marche au geste) le geste démarre : le pied tenu au sol à côté de sa place (footLock) ne saute pas, même d'un petit écart
	dt = math.clamp(dt, 1 / 240, 0.05)
	local f60 = math.clamp(dt * 60, 0.6, 3)
	for nom, joint in pairs(joints) do
		local cible = joint.Transform
		local e = st.j[nom]
		if not e then
			st.j[nom] = { c = cible, a = cible }
		else
			local vit = rv(e.c.Rotation:Inverse() * cible.Rotation) / dt
			local vp = (cible.Position - e.c.Position) / dt
			if e.vit and permis then
				local seuil = math.rad(SEUIL[nom] or SEUIL_BRAS) * f60 * (SEUIL[nom] and neuf or 1)
				if (vit - e.vit).Magnitude * dt > seuil or (nom == "Root" and (vp - e.vp).Magnitude * dt > SEUIL_POS * f60) then
					local prevu = e.a.Rotation * deRv(borne(e.va, 12) * dt)
					e.o, e.v = rv(cible.Rotation:Inverse() * prevu), borne(borne(e.va, 12) - vit, 10)
					e.po, e.pv = borne(e.a.Position + borne(e.vap, 3) * dt - cible.Position, 0.6), Vector3.zero
					-- la vitesse de la cible pendant le saut n'est pas une vraie vitesse
					e.v = borne(e.va, 10) e.saut = true
				end
			end
			local affiche = cible
			if e.o then
				if not e.saut then
					local w = SEUIL[nom] and RESSORT_JAMBES or RESSORT
					e.o, e.v = pas(e.o, e.v, dt, w)
					e.po, e.pv = pas(e.po, e.pv, dt, w)
				end
				affiche = CFrame.new(cible.Position + e.po) * cible.Rotation * deRv(e.o)
				if e.o.Magnitude < 0.004 and e.po.Magnitude < 0.003 and e.v.Magnitude < 0.1 then e.o = nil end
			end
			if e.saut and not e.suite then
				e.saut, e.suite = nil, true -- (saut étalé sur deux images : la suivante est encore comparée à la vitesse d'avant, pas davantage)
			else
				e.saut, e.suite, e.vit, e.vp = nil, nil, vit, vp
			end
			e.va, e.vap = rv(e.a.Rotation:Inverse() * affiche.Rotation) / dt, (affiche.Position - e.a.Position) / dt
			e.c, e.a = cible, affiche
			joint.Transform = affiche
		end
		if not st.j[nom].va then st.j[nom].va, st.j[nom].vap = Vector3.zero, Vector3.zero end
	end
end
return M
