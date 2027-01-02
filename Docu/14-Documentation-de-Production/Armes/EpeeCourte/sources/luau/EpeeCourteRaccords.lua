-- Enchaînements de l'épée courte : dès qu'un coup est en attente, la lame file de l'endroit où elle est vers l'armement du suivant, dans tous les sens, en
-- gardant sa vitesse (EpeeCourteCle.passage). Le moment des coups ne change pas (chainAt de CombatConfig) : seule la pose affichée change.
local RS = game:GetService("ReplicatedStorage")
local EC = require(RS.Combat.EpeeCourteCle)
local CR = require(RS.Combat.CombatRules)
local M = {}
local AXES = { DROITE = true, GAUCHE = true, HAUT = true }
local ARME = .28 -- s : instant du coup suivant où le passage lui rend la main (lame armée)
local ARMES = { DROITE = .2 } -- 02/01 : le coup droit : la lame passe ensuite derrière l'épaule en une seule boucle, on entre juste avant
local SPECIAUX = { E = .3, IMPARABLE = .3, ESTOC = .28 } -- un coup léger file aussi vers le E (direct du gauche puis taille), les deux clics et l'estoc
local SORTE = { technique = "E", signature = "IMPARABLE", thrust = "ESTOC" }
local GENRE = { E = "technique", IMPARABLE = "signature", ESTOC = "thrust" }
local DEBUT = { E = .92, IMPARABLE = 1.06, SAUT = .74, DOS = .76 } -- s : à partir de là la lame peut repartir (fin d'accompagnement) ; coups légers : .56
local function ok(a) return a and a.epeeCourte end
local function duree(act) return act.anim.dur * (act.slow or 1) end
-- temps du geste Blender (s) <-> part de l'animation (la riposte est le même geste, armement plus court)
local function tClip(a, p) return (a.enLeger and a.enLeger(math.min(p, 1)) or p) * EC.duree(a.epeeCourte) end
local function part(a, t) local u = t / EC.duree(a.epeeCourte) return a.enRiposte and a.enRiposte(u) or u end
local function finChaine(a) -- moment où le coup suivant peut partir (même calcul que le serveur)
	if a.akind == "technique" or a.akind == "signature" then return 1 end
	if a.akind == "saut" or a.akind == "dos" then return a.fw + a.fa + (1 - a.fw - a.fa) * (CR.timing("ArmingSword", a.akind).chainAt or CR.Config.CHAIN_AT or 1) end
	local W = CR.Config.WEAPONS.ArmingSword
	return a.fw + a.fa + (1 - a.fw - a.fa) * (((a.akind == "thrust" and W.thrust) or W.light).chainAt or CR.Config.CHAIN_AT or 1)
end
-- temps du passage : un coup ralenti par l'épuisement (act.slow, donné après le départ) ralentit aussi son passage, sinon il finissait avant la lame
local function tP(r, act, now) return (now - r.t0) * (r.s or 1) / (act.slow or 1) end
-- vitesses ramenées au temps du jeu : un coup ralenti par la fatigue avance moins vite que son dessin (sans ça, la lame repartait deux fois trop vite et le coude se retournait)
local function ralentir(e, k)
	if math.abs(k - 1) < .01 then return e end
	for q, x in pairs(e.d) do e.d[q] = x * k end
	return e
end
-- où en est la lame affichée : passage en cours ou geste
local function etat(act, now)
	local r = act.ecDest and act.ecR or act.ecRet or act.ecFin or act.ecR -- la suite déjà engagée passe avant le retour qu'elle a remplacé
	if r and tP(r, act, now) < r.p.T then
		local e = ralentir(r.p.etat(tP(r, act, now)), (r.s or 1) / (act.slow or 1))
		if act.ecDest and r == act.ecR then e.t = tClip(act.anim, math.min((now - act.start) / duree(act), 1)) end -- la suite change en plein passage : détour choisi selon l'instant du coup
		return e
	end
	if act.ecRendu and not act.ecDest and act.ecRendu.b.ax then return (EC.etatAxes(act.ecRendu.b)) end -- le coup a déjà rendu la lame à la garde
	return ralentir(EC.etat(act.anim.epeeCourte, tClip(act.anim, math.min((now - act.start) / duree(act), 1))), EC.duree(act.anim.epeeCourte) / duree(act))
end
function M.queue(act, me, model, tool)
	if not act or not ok(act.anim) or not tool then return end
	act.ecAxe = function() return AXES[me.gdir] and me.gdir end
	act.ecCible = function()
		local b = me.buffered
		if not b or tool.Parent ~= model then return nil end
		if SORTE[b.kind] then return AXES[act.anim.epeeCourte] and SORTE[b.kind] or nil end
		if b.kind ~= "light" then return nil end
		return b.axe or me.gdir
	end
end
-- le coup attendu part pendant que la lame file déjà vers lui : le même passage continue, recalé sur la durée réelle (en refaire un ajoutait un second détour et pliait le poignet)
local function suite(prev, vers, now, T)
	local r = prev.ecDest == vers and prev.ecR
	if not r or r.p.vers ~= vers then return end
	local t0 = tP(r, prev, now)
	local k = (r.p.T - t0) / T
	if k < .4 or k > 1.8 then return EC.passage(etat(prev, now), vers, SPECIAUX[vers] or ARMES[vers] or ARME, T, {}, (SPECIAUX[vers] or ARMES[vers] or ARME) / T) end -- coup parti en retard : tout droit, sans refaire de détour
	return { T = T, vers = vers, pose = function(t) return r.p.pose(t0 + t * k) end, etat = function(t) return ralentir(r.p.etat(math.min(t0 + t * k, r.p.T)), k) end }
end
function M.link(prev, act, now)
	if prev and ok(act.anim) and prev.anim.reactionEpee then act.blendIn = .14 end -- riposte juste après une parade ou un blocage : la lame part d'où elle est
	if not prev or not ok(prev.anim) or not ok(act.anim) then return end
	local vers = act.anim.epeeCourte
	if not (AXES[vers] or SPECIAUX[vers] and AXES[prev.anim.epeeCourte]) then return end
	local arme = SPECIAUX[vers] or ARMES[vers] or ARME
	local t = tClip(prev.anim, math.min((now - prev.start) / duree(prev), 1))
	if t < (DEBUT[prev.anim.epeeCourte] or .5) or now - prev.start > duree(prev) + .2 then return end
	local a = act.anim
	local T = part(a, arme) * duree(act)
	act.ecR = { s = act.slow or 1, t0 = now, p = suite(prev, vers, now, T) or EC.passage(etat(prev, now), vers, arme, T, nil, arme / T) }
	act.ecLie = true
	act.ecMonte = { w = prev.ecVu or 1, t0 = now }
	return true -- le fondu part de la tenue déjà visible dessous, pas de la dernière image du geste
end
-- ===== HORS GARDE : les gestes sont dessinés depuis la garde ; donnés arme basse, la lame part de la tenue de repos et y revient, sans passer par la garde =====
local RETOUR = { DROITE = .3, GAUCHE = .3, HAUT = .3, IMPARABLE = .36, E = .3, ESTOC = .34 } -- s avant la fin : la lame quitte l'accompagnement pour la tenue
-- feinte arme basse : le coup est retenu (la main recule, le poids passe en arrière), puis la lame redescend dans la tenue
function M.feinte(act, now)
	if not act or not ok(act.anim) or not act.ecHors or act.ecBas < .5 or act.anim.epeeCourte == "SAUT" or act.anim.epeeCourte == "DOS" then return end
	local dur, n, K = .42, 26, {}
	local b = { pz = -.06, px = .08, th = 8, bz = .14, by = -.08, ca = 5 } -- la main redescend devant l'épaule, pas dedans
	local r = EC.passage(etat(act, now), "REPOS", nil, dur, b)
	for i = 0, n - 1 do K[i + 1] = { i / (n - 1), {}, "lin", cf = r.pose(i / (n - 1) * dur) } end
	return { dur = dur, keys = K, cfKeys = true, blendIn = .001, blendOut = .1, feinte = true, reactionEpee = true }
end
local NOMS = { "GAUCHE", "DROITE", "HAUT" }
local function tenue(s, axe) -- la garde vraiment affichée : un coup donné en changeant d'axe part de là où est la lame
	local b = s.axesV4
	if not b or not NOMS[b.dir] then return EC.fixe(axe), axe end
	local E, vu = EC.etatAxes(b)
	if E then return E, vu end
	return EC.fixe(NOMS[b.dir]), NOMS[b.dir]
end
local function posture(s, char, now) -- à l'arrêt, la posture de repos est déjà là sous la fin du geste
	local r = char:FindFirstChild("HumanoidRootPart")
	if r and (r.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude < .5 then s.tR, s.tT = 1, now - 1 end
end
function M.horsGarde(s, act, p, adur, pose, w, bo, char, now)
	local a = act.anim
	act.ecS = s
	if act.ecOk == nil then
		act.ecOk = (a.epeeCourte or a.reactionEpee or a.brise) and true or false
		act.ecHors = act.ecOk and s.guardW < .5 -- donné arme basse
	end
	if not act.ecOk then return pose, w end
	local nom = a.epeeCourte
	local bas = 1 - math.clamp(s.guardW, 0, 1) -- 1 : arme basse
	if not act.ecHors and bas > 0 then -- garde brisée ou lâchée en plein geste : le bras gauche se détend en 0,35 s, pas d'un coup
		act.ecBasT = act.ecBasT or now
		bas = math.min(bas, EC.doux((now - act.ecBasT) / .35))
	end
	act.ecBas = bas
	local d0, d1 = a.feinte and .001 or a.akind and .12 or .16, a.feinte and .32 or .22
	if not act.ecHors and SPECIAUX[nom] and bas <= 0 then -- E, deux clics, estoc donnés depuis un autre axe que celui du geste : la lame part de la garde tenue et y revient
		local axe, g0 = char:GetAttribute("GardeDir"), EC.gardeDe(nom)
		if not act.ecParti then
			act.ecParti = true
			local E, vu = tenue(s, AXES[axe] and axe or g0)
			if vu ~= g0 and not act.ecR then
				local arme = SPECIAUX[nom]
				act.ecR = { s = act.slow or 1, t0 = act.start, p = EC.passage(E, nom, arme, part(a, arme) * duree(act), nil, arme / (part(a, arme) * duree(act))) }
				act.ecLie = true
			end
		end
		if p > part(a, EC.duree(nom) - RETOUR[nom]) and not act.ecDest then
			if act.ecFin == nil then
				act.ecFin = AXES[axe] and axe ~= g0 and { s = act.slow or 1, t0 = now, p = EC.passage(ralentir(EC.etat(nom, tClip(a, p)), EC.duree(nom) / adur), axe, nil, (1 - p) * adur) } or false
				act.ecFinG = act.ecFin and true or nil
			end
			if act.ecFin then act.ecTard = true return act.ecFin.p.pose(now - act.ecFin.t0), 1 end
		end
	end
	if not act.ecHors then -- donné en garde
		if bas <= 0 and AXES[nom] and not act.ecParti then
			act.ecParti = true
			if not act.ecR and not a.enRiposte and p < .1 then
				local E, vu = tenue(s, nom)
				if vu ~= nom then
					local T = part(a, ARMES[nom] or ARME) * duree(act)
					act.ecR, act.ecLie = { s = act.slow or 1, t0 = act.start, p = EC.passage(E, nom, ARMES[nom] or ARME, T, nil, (ARMES[nom] or ARME) / T) }, true
				end
			end
		end
		if bas <= 0 then return pose, w end
		if act.ecTard == nil then act.ecTard = p > (RETOUR[nom] and part(a, EC.duree(nom) - RETOUR[nom]) or .7) + .02 end
		if act.ecTard then act.ecBas = 0 return pose, w end -- la garde tombe quand le geste est déjà revenu en garde : elle s'abaisse d'elle-même ensuite
	end
	pose = table.clone(pose)
	if RETOUR[nom] and bas > 0 then
		if act.ecHors and not act.ecR and not act.ecParti then -- départ : de la tenue à l'armement
			local arme = SPECIAUX[nom] or ARMES[nom] or ARME
			act.ecR = { s = act.slow or 1, t0 = act.start, p = EC.passage(EC.repos(), nom, arme, part(a, arme) * duree(act), nil, arme / (part(a, arme) * duree(act))) }
		end
		act.ecParti = true
		local p1 = part(a, EC.duree(nom) - RETOUR[nom])
		if p > p1 and not act.ecDest then -- retour : de l'accompagnement à la tenue
			if not act.ecFin or act.ecFinG then
				act.ecFin, act.ecFinG = { s = act.slow or 1, t0 = now, p = EC.passage(etat(act, now), "REPOS", nil, (1 - p) * adur) }, nil
				posture(s, char, now)
			end
			local f = act.ecFin.p.pose(now - act.ecFin.t0)
			for j, c in pairs(f) do if pose[j] then pose[j] = c:Lerp(pose[j], 1 - bas) end end
		end
	end
	if (a.feinte or nom == "SAUT" or nom == "DOS") and bas > .5 and p > .5 and not act.ecFin2 then act.ecFin2 = true posture(s, char, now) end
	act.ecW = a.choc and 1 or not act.ecHors and (p > .3 and 1 or w) or act.ecLie and 1 or EC.doux(p * adur / d0)
	return pose, math.min(act.ecW, bas > .5 and EC.doux((1 - p) * adur / d1) or math.clamp((1 - p) / bo, 0, 1))
end
-- coup bloqué ou paré : réaction dessinée depuis la pose affichée à l'instant du choc (droite, gauche, haut ; les autres gestes gardent le rebond commun)
function M.choc(act, quoi, now, axe, dur, memo)
	if not act or not ok(act.anim) or not AXES[act.anim.epeeCourte] then return end
	memo = memo or { v = etat(act, now).v, nom = act.anim.epeeCourte, t = tClip(act.anim, math.min((now - act.start) / duree(act), 1)), vers = (act.ecBas or 0) > .5 and "REPOS" or AXES[axe] and axe or EC.gardeDe(act.anim.epeeCourte) }
	local K, d = EC.choc(memo.v, memo.nom, memo.t, quoi, dur, memo.vers)
	if K then return { dur = d, keys = K, cfKeys = true, blendIn = .001, blendOut = .15, bond = true, reactionEpee = true, choc = true }, memo end
end
function M.fin(act)
	if act.ecRendu and not act.ecDest and not act.ecRet then return math.max(1, (act.ecRendu.t0 + .36 - act.start) / duree(act)) end
	if act.ecRet then return math.max(1, (act.ecRet.t0 + act.ecRet.p.T - act.start) / duree(act)) end
	return act.ecDest and 1 + .18 / duree(act) or 1
end
-- 30/12 : retour en garde : dès la fin de l'accompagnement (0,68 s du geste), la garde reprend la lame avec sa vitesse et la ramène d'un seul mouvement
-- vers l'axe demandé à cet instant, même s'il change en route. Avant, le geste revenait à sa propre garde pendant qu'un fondu de 0,08 s le tirait vers l'autre.
local RENDU = .68
local function rendre(act, t, now)
	local s, nom = act.ecS, act.anim.epeeCourte
	local b = s and s.axesV4
	if not AXES[nom] or act.ecHors or act.ecFin or act.ecFini or t < RENDU or t > RENDU + .1 or s.guardW < .99 or not b or not b.ax then return end
	local E = etat(act, now)
	EC.rendre(b, E, nom)
	act.ecRendu = { b = b, t0 = now }
	return true
end
local function image(act, p, pose, w, now, envoyer)
	local a = act.anim
	if not ok(a) then return pose, w end
	local r = act.ecR
	if not act.ecDest and r and tP(r, act, now) < r.p.T then pose, w = r.p.pose(tP(r, act, now)), act.ecHors and act.ecW or 1 end
	local t = tClip(a, p)
	local dest = t >= (DEBUT[a.epeeCourte] or .56) and (act.ecCible and act.ecCible() or act.grReseau) or nil
	if dest and not AXES[dest] and not SPECIAUX[dest] then dest = nil end
	if dest and dest ~= act.ecDest and math.max(finChaine(a) - p, 0) * duree(act) > .4 then dest = act.ecDest end -- trop tôt (deux clics, E) : le geste finit son accompagnement, la lame ne part vers la suite que juste avant
	if dest and (p - 1) * duree(act) > .1 then act.ecFini = true end -- le coup attendu n'est pas parti (refusé, plus de souffle) : la lame revient d'elle-même
	if act.ecFini then dest = nil end
	if dest ~= act.ecDest then
		if dest then
			local arme = SPECIAUX[dest] or ARMES[dest] or ARME
			local suiv = CR.timing("ArmingSword", GENRE[dest] or "light").total
			local T = math.max(finChaine(a) - p, 0) * duree(act) + arme / EC.duree(dest) * suiv
			local E = etat(act, now)
			act.ecR = { s = act.slow or 1, t0 = now, p = EC.passage(E, dest, arme, T, nil, EC.duree(dest) / suiv) }
			if envoyer and AXES[dest] then envoyer(dest) end
			act.ecRet = nil
			act.ecMonte = { w = act.ecVu or 1, t0 = now }
		else -- la suite est annulée (touché, refusé) : la lame repart de l'endroit où elle est, elle ne saute pas sur la fin du coup
			act.ecRet = { s = act.slow or 1, t0 = now, p = EC.passage(etat(act, now), (act.ecBas or 0) > .5 and "REPOS" or act.ecAxe and act.ecAxe() or EC.gardeDe(a.epeeCourte), nil, math.clamp((1 - p) * duree(act), .2, .45)) }
			act.ecR = nil
		end
		act.ecDest = dest
	end
	if dest then return act.ecR.p.pose(tP(act.ecR, act, now)), 1 end
	if act.ecRet then return act.ecRet.p.pose(now - act.ecRet.t0), 1 end
	if act.ecRendu or rendre(act, t, now) then
		return EC.poseAxes(act.ecRendu.b), math.min(act.ecS.guardW, 1 - EC.doux((now - act.ecRendu.t0 - .24) / .12))
	end
	return pose, w
end
-- la fin d'un coup se fond déjà dans la tenue : quand la suite part, le poids remonte à 1 en 0,12 s au lieu de sauter
function M.frame(act, p, pose, w, now, envoyer)
	pose, w = image(act, p, pose, w, now, envoyer)
	local m = act.ecMonte
	if m and now - m.t0 < .12 then w = m.w + (w - m.w) * EC.doux((now - m.t0) / .12) end
	act.ecVu = w
	return pose, w
end
return M