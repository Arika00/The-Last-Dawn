-- (CombatClient.Contournement)
-- TECHNIQUE E DE LA RAPIÈRE : le perso sort de la ligne et tourne autour de son adversaire (à gauche ou à droite, selon la touche
-- de déplacement tenue, sinon selon l'axe de garde), puis enchaîne deux estocs. Sans adversaire proche : grand pas de côté.
local M = {}
M.DUREE = 0.37          -- durée du contournement (s)
M.ANGLE = 95            -- angle parcouru autour de l'adversaire (degrés)
M.PORTEE = 11           -- adversaire pris en compte jusqu'à cette distance (studs)
M.RAYON = { 4.6, 5.3 }  -- distance à l'adversaire à l'arrivée (la pointe porte à 6,4 studs)
M.VITESSE = 27          -- vitesse moyenne maximale (studs / s) : de loin, l'arc est plus court
M.LIBRE = 6             -- sans adversaire : longueur du pas de côté (studs)
M.SUIVI = 1.5           -- la caméra et le regard suivent l'adversaire pendant tout l'enchaînement (s)
local PLAT = Vector3.new(1, 0, 1)

-- côté : -1 = gauche, 1 = droite
function M.cote(r, voulu, axe)
	if voulu and voulu.Magnitude > 0.1 then
		local x = voulu.Unit:Dot(r.CFrame.RightVector)
		if math.abs(x) > 0.35 then return x < 0 and -1 or 1 end
	end
	return axe == "DROITE" and 1 or -1
end

local function vivant(m)
	local h = m and m.Parent and m:FindFirstChildOfClass("Humanoid")
	return h and h.Health > 0 and not m:GetAttribute("LD_Down") and m:FindFirstChild("HumanoidRootPart") or nil
end

function M.start(me, MotionL, r, h, s, cible)
	local tr = vivant(cible)
	if tr and ((tr.Position - r.Position) * PLAT).Magnitude > M.PORTEE then tr = nil end
	local now = os.clock()
	local C = { t0 = now, dur = M.DUREE, fin = now + M.SUIVI, s = s, cible = tr and cible or nil }
	if tr then
		local d = (r.Position - tr.Position) * PLAT
		C.r0 = math.max(d.Magnitude, 0.5)
		C.r1 = math.clamp(C.r0, M.RAYON[1], M.RAYON[2])
		C.a0 = math.atan2(d.X, d.Z)
		-- longueur de l'arc limitée : trop loin, on tourne moins
		local dr, L = C.r1 - C.r0, M.VITESSE * M.DUREE
		local arc = math.sqrt(math.max(L * L - dr * dr, 4))
		C.ang = math.min(math.rad(M.ANGLE), arc / ((C.r0 + C.r1) / 2))
	else
		C.p0, C.look, C.dir = r.Position, r.CFrame.LookVector, (r.CFrame.RightVector * s + r.CFrame.LookVector * 0.22).Unit
	end
	me.contour = C
	local dir = r.CFrame.RightVector * s
	return MotionL.start(r, h, { name = "sidestep", dir = dir, constant = true, speed = 0, time = M.DUREE, priority = 3, lockJump = true })
end

-- avance : départ en douceur sur les premières images, plein élan, arrivée freinée
local function avance(u) u = math.clamp(u, 0, 1) return 1 - (1 - u) ^ 2 * (1 + 0.8 * u) end

-- à chaque image : conduit l'arc (vitesse demandée à MotionL). Renvoie la direction à regarder pendant le contournement.
function M.frame(me, MotionL, r, now, dt)
	local C = me.contour
	if not C then return nil end
	if now >= C.fin or now < (me.stunUntil or 0) or now < (me.hitStunUntil or 0) then me.contour = nil return nil end
	local tr = vivant(C.cible)
	if C.cible and not tr then me.contour = nil return nil end
	local vers = tr and (tr.Position - r.Position) * PLAT or nil
	if now >= C.t0 + C.dur then
		if not tr then me.contour = nil return nil end
		return vers.Magnitude > 0.1 and vers.Unit or nil
	end
	local cur = MotionL.cur
	if cur and cur.name == "sidestep" then
		local k = avance((now + dt - C.t0) / C.dur)
		local but
		if tr then
			local a, ray = C.a0 + C.s * C.ang * k, C.r0 + (C.r1 - C.r0) * k
			but = tr.Position + Vector3.new(math.sin(a), 0, math.cos(a)) * ray
		else
			but = C.p0 + C.dir * M.LIBRE * k
		end
		local v = (but - r.Position) * PLAT / math.max(dt, 1 / 240)
		if v.Magnitude > 45 then v = v.Unit * 45 end
		cur.speed = v.Magnitude
		if v.Magnitude > 0.05 then cur.dir = v.Unit end
	end
	if tr then return vers.Magnitude > 0.1 and vers.Unit or nil end
	return C.look
end
return M
