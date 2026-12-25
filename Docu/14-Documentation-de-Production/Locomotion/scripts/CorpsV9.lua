-- Last Dawn | Phase 2 : poids et inertie du corps (P01 à P09, D05, D08, D10, D15, D16).
-- Chaîne : bassin -> buste -> bras et arme. Chaque étage suit le précédent avec son propre ressort.
-- Purement visuel : ne lit que la vitesse réelle, n'écrit que des écarts ajoutés à la pose (table d de Locomotion).
local M = {}
local clamp, abs, pi = math.clamp, math.abs, math.pi
-- masse ressentie : 0 = légère (dagues), 1 = très lourde (marteau)
M.LOURD = { Fists = .12, Dagger = 0, Rapier = .08, Bow = .2, Staff = .35, ArmingSword = .4, Axe = .5, Spear = .55, Sword = .85, Hammer = 1 }
M.DROIT = { ArmingSword = 5, Sword = 3, Hammer = 1.5, Axe = 4, Spear = 2, Bow = 2, Staff = 1.5, Fists = 3 }
M.CFG = {
	BASSIN_HZ = 3.6, BASSIN_AM = .78,   -- bassin : vif, presque sans rebond
	BUSTE_HZ = 2.35, BUSTE_AM = .44,    -- buste : suit et dépasse une fois
	BRAS_HZ = 1.9, BRAS_AM = .46,      -- bras et arme : arrivent en dernier
	POUSSEE = .0036, POUSSEE_MAX = .18, -- avance du bassin vers la nouvelle direction (stud par stud/s²)
	TASSE = .0052, TASSE_MAX = .19,    -- compression au freinage et à la relance
	PENCHE = .29, PENCHE_MAX = 15,      -- inclinaison du corps (degrés)
	VIRAGE = .20, VIRAGE_MAX = 11,
	REBOND = .95, REBOND_R = 6.5,       -- part de l'élan rendue dans l'autre sens une fois arrêté
	PAS_BUSTE = 3.6,                    -- le buste suit la poussée du bassin à chaque pas (degrés)
	EPAULES = 1.35,                     -- contre-rotation des épaules, en retard sur les hanches
}
local function ressort(st, cle, cible, dt, hz, am)
	local x, v = st[cle] or 0, st[cle .. "_v"] or 0
	local w = 2 * pi * hz
	local n = math.max(1, math.ceil(dt * 120))
	local h = dt / n
	for _ = 1, n do
		v += (w * w * (cible - x) - 2 * am * w * v) * h
		x += v * h
	end
	st[cle], st[cle .. "_v"] = x, v
	return x
end
local function vers(a, b, r, dt) return a + (b - a) * (1 - math.exp(-r * dt)) end

-- e = { cf, v (vitesse horizontale monde), sol, garde, libre, arme, tenue, accroupi, lacet (rotation du bassin en garde), graine, t }
function M.pas(st, e, dt, d, addTo, eul)
	-- copie de ce qui est ajouté ici : inertie (couche) et rythme des pas (couchePas)
	local ajoute = addTo
	st.couche = st.couche or {}
	st.couchePas = st.couchePas or {}
	table.clear(st.couche)
	table.clear(st.couchePas)
	addTo = function(dd, nom, cf)
		ajoute(dd, nom, cf)
		ajoute(st.couche, nom, cf)
	end
	local C = M.CFG
	local lourd = M.LOURD[e.arme] or .3
	local acc = (e.v - (st.pv or e.v)) / dt
	st.pv = e.v
	if acc.Magnitude > 75 then acc = acc.Unit * 75 end
	local a = e.cf:VectorToObjectSpace(acc)
	st.ax = vers(st.ax or 0, a.X, 24, dt)
	st.az = vers(st.az or 0, a.Z, 24, dt)
	local vl = e.cf:VectorToObjectSpace(e.v)
	local vite = vl.Magnitude
	local k = (e.sol and 1 or 0) * e.libre * (1 - .5 * e.accroupi)
	local ax, az = st.ax * k, st.az * k
	local freine = (vite > .3) and clamp(-(ax * vl.X + az * vl.Z) / (vite * 20), 0, 1) or 0
	local glisse = (vite > 9 and e.garde > .5) and .45 or 1 -- esquive en garde : ne pas en rajouter

	-- 1) BASSIN : part le premier vers la nouvelle direction, retenu en arrière au freinage, se tasse sur la jambe qui encaisse
	local pousse = C.POUSSEE * (1 + .35 * lourd) * glisse
	local cx = clamp(ax * pousse, -C.POUSSEE_MAX, C.POUSSEE_MAX)
	local cz = clamp(az * pousse, -C.POUSSEE_MAX, C.POUSSEE_MAX)
	-- à reculons : bassin un peu en retrait, buste engagé vers l'avant en contrepoids
	st.recul = vers(st.recul or 0, clamp((vl.Z - .6) / 2, 0, 1) * k * (.45 + .55 * e.garde), 7, dt)
	cz += .085 * st.recul
	-- garde immobile : le poids passe lentement d'une jambe à l'autre (55 / 45)
	local calme = (vite < .35 and e.garde > .6) and k or 0
	st.calme = vers(st.calme or 0, calme, calme > 0 and 1.4 or 9, dt)
	local bal = math.sin(e.t * 2 * pi / 6.7 + e.graine) * .7 + math.sin(e.t * 2 * pi / 4.1 + e.graine * 1.7) * .3
	st.bal = bal
	cx += .038 * st.calme * bal
	local bx = ressort(st, "bx", cx, dt, C.BASSIN_HZ, C.BASSIN_AM)
	local bz = ressort(st, "bz", cz, dt, C.BASSIN_HZ, C.BASSIN_AM)
	-- tassement : lu sur l'accélération brute (pas de retard), descente vive, remontée lente
	local brut = math.min(acc.Magnitude, 75) * k
	local choc = clamp(brut * C.TASSE * (.8 + .4 * lourd) * glisse, 0, C.TASSE_MAX * (.8 + .4 * lourd))
	st.choc = math.max(choc, (st.choc or 0) * math.exp(-dt * (13 - 4 * lourd)))
	local descend = -st.choc < (st.by or 0)
	local by = ressort(st, "by", -st.choc, dt, descend and 6 - 1.5 * lourd or 2.5 - .5 * lourd, descend and .8 or .95)

	-- 2) INCLINAISON : cible commune, atteinte à des instants différents par le bassin puis par le buste
	local mxP = C.PENCHE_MAX * (1 - .35 * e.garde)
	local penche = clamp(az * C.PENCHE * (1 - .45 * freine) * glisse, -mxP, mxP) - 4 * st.recul
	local vire = -clamp(ax * C.VIRAGE * (1 - .3 * freine) * glisse, -C.VIRAGE_MAX, C.VIRAGE_MAX) * (1 - .25 * e.garde)
	local bp = ressort(st, "bp", (penche + 4 * st.recul) * .38, dt, C.BASSIN_HZ, C.BASSIN_AM)
	local br = ressort(st, "br", vire * .45, dt, C.BASSIN_HZ, C.BASSIN_AM)
	local hz2 = C.BUSTE_HZ * (1.12 - .42 * lourd)
	-- léger retard : le buste ne répond qu'une fois le bassin parti
	-- rebond : une fois l'accélération finie, la mémoire de l'élan ramène le buste un peu de l'autre côté
	local fixe = -4 * st.recul
	st.mp = vers(st.mp or 0, penche - fixe, C.REBOND_R, dt)
	st.mr = vers(st.mr or 0, vire, C.REBOND_R, dt)
	st.rp = vers(st.rp or 0, fixe + (penche - fixe) * 1.5 - C.REBOND * st.mp, 19, dt)
	st.rr = vers(st.rr or 0, vire * 1.6 - C.REBOND * st.mr, 19, dt)
	-- pas après pas : le buste suit la poussée du bassin, les épaules s'opposent aux hanches 50 à 60 ms plus tard
	st.imp = vers(st.imp or 0, (e.imp or 0) * k, 17, dt)
	st.ep = vers(st.ep or 0, (e.hanche or 0) * k, 17, dt)
	local tp = ressort(st, "tp", st.rp, dt, hz2, C.BUSTE_AM)
	local tr = ressort(st, "tr", st.rr + .9 * st.calme * bal, dt, hz2, C.BUSTE_AM)
	-- rotation du bassin en garde : le buste l'accompagne un peu, avec retard, au lieu de la contrer au même instant
	local ty = ressort(st, "ty", clamp((e.lacet or 0) * .28, -6, 6) * k, dt, hz2, C.BUSTE_AM)

	-- 3) BRAS ET ARME : suivent le buste en dernier
	local hz3 = C.BRAS_HZ * (1.15 - .45 * lourd)
	local ap = ressort(st, "ap", tp, dt, hz3, C.BRAS_AM)
	local ar = ressort(st, "ar", tr, dt, hz3, C.BRAS_AM)
	local ay = ressort(st, "ay", ty, dt, hz3, C.BRAS_AM)
	local kb = (e.tenue and (.42 + .25 * lourd) or .85) * (1 - .35 * e.garde)

	-- V13 (A08) : le bouclier pèse : bassin un peu à l'opposé, épaule gauche plus basse. (A02, A10) buste plus droit en marchant en garde.
	st.bou = vers(st.bou or 0, (e.bouclier and 1 or 0) * k, 6, dt)
	st.dr = vers(st.dr or 0, (M.DROIT[e.arme] or 0) * k * e.garde * clamp(vite / 2, 0, 1), 6, dt)
	addTo(d, "Root", CFrame.new(bx + .045 * st.bou, by, bz) * eul(bp, 0, br))
	-- hors garde (en garde, les pieds sont déjà tenus au sol) : les genoux plient avec le tassement au lieu d'enfoncer les pieds
	local plie = clamp(-by, 0, .3) * 110 * (1 - e.garde)
	if plie > .1 then
		for _, c in { "R", "L" } do
			addTo(d, c .. "H", eul(plie * .5, 0, 0))
			addTo(d, c .. "K", eul(-plie, 0, 0))
			addTo(d, c .. "A", eul(plie * .5, 0, 0))
		end
	end
	local pasP = -C.PAS_BUSTE * st.imp
	local pasY = -C.EPAULES * st.ep
	addTo(d, "Waist", eul(tp - bp + st.dr, ty, tr - br + 2 * st.bou))
	if st.dr > .05 then addTo(d, "Neck", eul(-.6 * st.dr, 0, 0)) end
	addTo(d, "Neck", eul(-tp * .5, -ty * .8, -tr * .5))
	local wPas, nPas = eul(pasP, pasY, 0), eul(-pasP * .7, -(pasY + (e.hanche or 0)) * .8, 0)
	ajoute(d, "Waist", wPas)
	ajoute(d, "Neck", nPas)
	st.couchePas.Waist, st.couchePas.Neck = wPas, nPas
	local sp, sr, sy = clamp((ap - tp) * kb, -7, 7), clamp((ar - tr) * kb, -5, 5), clamp((ay - ty) * kb, -5, 5)
	-- bras droit et gauche jamais parfaitement en miroir
	addTo(d, "RS", eul(sp, sy, sr))
	addTo(d, "LS", eul(sp * .82, sy, sr * 1.12))
end
return M
