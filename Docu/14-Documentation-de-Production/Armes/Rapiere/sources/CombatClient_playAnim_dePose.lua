-- (extraits de StarterPlayer.StarterPlayerScripts.CombatClient, état du 25/12/2026)

-- 1) fin de la boucle d'affichage, après Loco.brasDoux : pose réellement affichée (rapière)
--		if weaponName(char) == "Rapier" then local pa = s.poseAff or {} for jn, jt in pairs(j) do pa[jn] = jt.Transform end s.poseAff = pa end

-- 2) playAnim, juste avant « local ancienneAction = st.action » : gestes dePose
if a.dePose and a.keys and a.keys[1] and a.keys[1].cf then
	-- la pose affichée à l'image d'avant (s.poseAff) est la seule vraie : un reste de geste (linger) peut être
	-- périmé (fin de dégainé) et la garde n'est pas forcément tenue
	local fromP = {}
	if st.poseAff then for jn, cfp in pairs(st.poseAff) do fromP[jn] = cfp end end
	fromP.Grip = (fromPose and fromPose.Grip) or CFrame.identity
	if not st.poseAff and fromPose then fromP = fromPose end
	local b = table.clone(a)
	local c0 = {}
	local gA = Anims[CR.guardName(weaponName(char), char:GetAttribute("GardeDir") or CC.DEFAULT_DIR)]
	local gcf = gA and gA.cf or {}
	for jn, cf0 in pairs(a.keys[1].cf) do c0[jn] = fromP[jn] or gcf[jn] or cf0 end
	-- brasFige (esquive de buste) : le bras de l'arme que le geste n'anime pas reste dans la pose affichée (repos ou garde)
	local fige = {}
	if a.brasFige then for _, jn in ipairs({ "RS", "RE", "RW" }) do if not a.keys[1].cf[jn] and (fromP[jn] or gcf[jn]) then fige[jn] = fromP[jn] or gcf[jn]; c0[jn] = fige[jn] end end end
	local keys = { { 0, {}, "lin", cf = c0 } }
	for _, k in ipairs(a.keys) do
		if k[1] > 0 then
			local cf = table.clone(k.cf)
			for jn, f0 in pairs(fige) do cf[jn] = f0 end
			local w = math.clamp(k[1] / a.dePose, 0, 1)
			if w < 1 then
				w = w * w * (3 - 2 * w)
				for jn, cj in pairs(cf) do if c0[jn] then cf[jn] = c0[jn]:Lerp(cj, w) end end
			end
			if a.versGarde and k[1] > 1 - a.versGarde then
				local u = math.clamp((k[1] - (1 - a.versGarde)) / a.versGarde, 0, 1)
				u = u * u * (3 - 2 * u)
				for jn, cj in pairs(cf) do if gcf[jn] then cf[jn] = cj:Lerp(gcf[jn], u) end end
				if cf.Grip then cf.Grip = cf.Grip:Lerp(CFrame.identity, u) end
			end
			table.insert(keys, { k[1], {}, "lin", cf = cf })
		end
	end
	b.keys, b.blendIn = keys, 0.001
	a = b
	st.linger = nil
end

-- 3) tenue animée en boucle : sortie de la posture de profil lissée (CombatData.Weapons.Rapier.holdLegsDoux = 0.3)
if w.holdLegsDoux then
	s.hLegLin = math.clamp((s.hLegLin or 0) + (arret and dt / 0.6 or -dt / w.holdLegsDoux), 0, 1)
	s.holdLegs = s.hLegLin * s.hLegLin * (3 - 2 * s.hLegLin)
else
	s.holdLegs = approach(s.holdLegs or 0, arret and 1 or 0, arret and 3 or 12, dt)
end

-- 4) entrée / sortie de garde animées (s.rg) : fondu de poids sur 40 % de l'entrée (avant 20 %)
-- if rg.mode == "pass" then s.rgW = 1 else local k = math.min(1, rg.v * 2.5); s.rgW = k * k * (3 - 2 * k) end
