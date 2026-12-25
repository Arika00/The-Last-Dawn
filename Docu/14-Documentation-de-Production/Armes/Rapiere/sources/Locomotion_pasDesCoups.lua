-- Extrait de ReplicatedStorage.Combat.Locomotion, dans L.jambesArquees (25/12/2026) : PAS DES COUPS de la rapière.
-- lo.pasCoup = { R = {}, L = {} } pendant tout estoc (anim.estocRapiere), et après jusqu'à ce que les deux pieds soient à leur place.
-- Pour chaque pied : f.cf = place plantée dans le monde ; f.sw = pas en cours { t, d, de }.
local ici = CFrame.new(veut.Position + av) * veut.Rotation -- place voulue par la pose, après la physique de cette image
f.ecart = ecart()
if not f.sw then
	local lent = vPas.Magnitude < 1
	local part
	if side == "R" then -- pied avant : part avec l'élan
		part = (vPas.Magnitude > 3 and ecart(vPas * 0.12) > 0.2) or f.ecart > 0.32 or (lent and not autre.sw and (f.ecart > 0.1 or tourne > 0.25))
		if autre.sw and autre.sw.t / autre.sw.d < 0.5 and f.ecart < 0.5 then part = false end
	else -- pied arrière : rejoint quand le pied avant est à mi-course
		local libre = not autre.sw or autre.sw.t / autre.sw.d > 0.5
		part = libre and (f.ecart > 0.22 or (lent and not autre.sw and (f.ecart > 0.1 or tourne > 0.25))) or f.ecart > 0.65
	end
	if part then f.sw = { t = 0, d = (side == "R") and 0.13 or 0.17, de = f.cf } end
end
if f.sw then
	local w8 = f.sw
	w8.t += dt
	local u = math.min(1, w8.t / w8.d)
	local vers = ici.Position + vPas * math.max(0, w8.d - w8.t) -- point d'arrivée anticipé
	f.cf = CFrame.new(w8.de.Position:Lerp(vers, smooth(u))) * w8.de.Rotation:Lerp(ici.Rotation, smooth(u))
	leve = math.min(0.2, 0.07 + 0.2 * ((vers - w8.de.Position) * FLAT).Magnitude) * math.sin(math.pi * u)
	if u >= 1 then f.sw = nil end
end
-- puis hanche et genou recalculés pour poser la cheville sur f.cf (+ leve), genou au-dessus du pied (jambesArquees)
