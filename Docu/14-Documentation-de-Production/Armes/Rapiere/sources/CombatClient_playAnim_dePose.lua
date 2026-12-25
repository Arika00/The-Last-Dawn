-- (extrait de StarterPlayer.StarterPlayerScripts.CombatClient, fonction playAnim, juste avant « local ancienneAction = st.action »)
-- 25/12 : réactions de la rapière (dePose = part de l'anim) : elles partent de la pose où en est le perso et rejoignent
-- l'animation de Blender en douceur, même en garde (où la pose figée sous le geste est effacée)
if a.dePose and a.keys and a.keys[1] and a.keys[1].cf then
	-- sans geste en cours : on part de la pose affichée (garde tenue ou repos, garde baissée comprise)
	local fromP = fromPose
	if not fromP then
		fromP = {}
		local jj = getJoints(char, st)
		if jj then for jn in pairs(a.keys[1].cf) do if jj[jn] and not LEG_JOINTS[jn] then fromP[jn] = jj[jn].Transform end end end
	end
	local b = table.clone(a)
	local c0 = {}
	local gA = Anims[CR.guardName(weaponName(char), char:GetAttribute("GardeDir") or CC.DEFAULT_DIR)]
	local gcf = gA and gA.cf or {}
	-- articulations que le geste d'avant n'écrivait pas (bras droit du brise-garde) : celles de la garde tenue
	for jn, cf0 in pairs(a.keys[1].cf) do c0[jn] = fromP[jn] or gcf[jn] or cf0 end
	local keys = { { 0, {}, "lin", cf = c0 } }
	for _, k in ipairs(a.keys) do
		if k[1] > 0 then
			local cf = table.clone(k.cf)
			local w = math.clamp(k[1] / a.dePose, 0, 1)
			if w < 1 then
				w = w * w * (3 - 2 * w)
				for jn, cj in pairs(cf) do if c0[jn] then cf[jn] = c0[jn]:Lerp(cj, w) end end
			end
			-- versGarde : la fin rejoint la garde de l'axe tenu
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

-- (extrait de CombatClient, tenue animée en boucle) 25/12 : sortie de la posture de profil lissée pour la rapière
-- if w.holdLegsDoux then
-- 	s.hLegLin = math.clamp((s.hLegLin or 0) + (arret and dt / 0.6 or -dt / w.holdLegsDoux), 0, 1)
-- 	s.holdLegs = s.hLegLin * s.hLegLin * (3 - 2 * s.hLegLin)
-- else
-- 	s.holdLegs = approach(s.holdLegs or 0, arret and 1 or 0, arret and 3 or 12, dt)
-- end
