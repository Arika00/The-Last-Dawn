-- Extrait de ReplicatedStorage.Combat.Locomotion (25/12/2026) : genoux de la rapière au-dessus des pieds.
-- Appelé par CombatClient juste après Loco.footLock, pour la rapière, avec :
--   cible = (s.action ou Guarding) et 1, sinon math.max(s.guardW, s.holdLegs) ; 0 en marche libre.
function L.jambesArquees(char, s, dt, cible)
	local lo = s.lo
	if not lo then return end
	local pas = dt / 0.22
	lo.arque = (lo.arque or 0) + clamp(cible - (lo.arque or 0), -pas, pas)
	local w = smooth(lo.arque)
	if w < 0.002 then return end
	local root = char:FindFirstChild("HumanoidRootPart")
	local hum = char:FindFirstChildOfClass("Humanoid")
	if not (root and hum) then return end
	-- 1) à l'arrêt, sans geste ni pas en cours : la semelle est ramenée au sol (IK hanche / genou, pied inchangé),
	--    sauf sur les marches et les pentes (AppuisV8.perch) : voir la version complète dans le jeu.
	-- 2) le genou tourne autour de l'axe hanche-cheville vers la même direction que AppuisV8.finish :
	for side in pairs(LOCK_LEGS) do
		local c = chaine(char, side)
		if c then
			local H = (c.LT * c.mh.C0).Position
			local K = (c.UL * c.mk.C0).Position
			local A = (c.LL * c.ma.C0).Position
			local axe = (A - H).Unit
			local g = (K - H) - axe * (K - H):Dot(axe)
			local pole = root.CFrame.LookVector:Lerp(c.FT.LookVector, 0.65)
			pole -= axe * pole:Dot(axe)
			local a = math.atan2(axe:Dot(g:Cross(pole)), g:Dot(pole)) * w
			local autour = CFrame.new(H) * CFrame.fromAxisAngle(axe, a) * CFrame.new(-H)
			c.mh.Transform = (c.LT * c.mh.C0):Inverse() * (autour * c.UL) * c.mh.C1
			c.ma.Transform = ((autour * c.LL).Rotation * c.ma.C0.Rotation):Inverse() * c.FT.Rotation * c.ma.C1.Rotation + c.ma.Transform.Position
		end
	end
end
