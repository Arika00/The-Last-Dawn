-- RAPIERE : pas en garde (générés dans Blender, pas_lateral.py / export_rapiere.py)
-- Pas chassés de profil : le pied du côté du déplacement part en premier, l'autre suit sans jamais le croiser.
-- f = bassin de chaque image (boucle sur place, bassin bas, garde d'escrime) ; les jambes sont posées par
-- Locomotion en IK sur des pieds plantés (pasIK) : pied droit devant, pied gauche derrière et ouvert.
return function(A)
local rad, V = math.rad, Vector3.new
local function cfOf(v) return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromEulerAnglesYXZ(rad(v[1] or 0), rad(v[2] or 0), rad(v[3] or 0)) end
local function clip(stride, l) local f = {} for i, p in ipairs(l) do f[i] = { Root = cfOf(p) } end return { f = f, n = #f, c = { stride = stride } } end
A.dir_Rapier_pasDr = clip(4.2, {
	{-3,29.5,0.3,0.005,-0.381,0.017},{-3,30.2,-0.2,0.011,-0.389,0.017},{-2.9,30.9,-0.7,0.019,-0.398,0.017},{-2.9,31.4,-1.1,0.025,-0.403,0.017},
	{-2.8,31.4,-1.1,0.026,-0.402,0.017},{-2.8,30.9,-0.7,0.02,-0.395,0.017},{-2.8,30.2,-0.2,0.01,-0.385,0.016},{-2.7,29.5,0.3,0.004,-0.376,0.016},
	{-2.7,29.5,0.3,0.005,-0.375,0.016},{-2.6,28.8,0.8,0.012,-0.383,0.016},{-2.6,28.1,1.4,0.019,-0.392,0.016},{-2.6,27.6,1.8,0.026,-0.397,0.016},
	{-2.6,27.6,1.8,0.027,-0.396,0.015},{-2.5,28.1,1.4,0.021,-0.39,0.015},{-2.5,28.9,0.8,0.011,-0.38,0.015},{-2.5,29.5,0.3,0,-0.371,0.015},
})
A.dir_Rapier_pasGa = clip(4.2, {
	{-3,29.5,0.3,-0.03,-0.381,0.017},{-3,28.8,0.9,-0.036,-0.389,0.017},{-2.9,28,1.4,-0.044,-0.398,0.017},{-2.9,27.5,1.8,-0.05,-0.403,0.017},
	{-2.8,27.5,1.8,-0.051,-0.402,0.017},{-2.8,28,1.4,-0.045,-0.395,0.017},{-2.8,28.8,0.8,-0.034,-0.385,0.016},{-2.7,29.5,0.3,-0.028,-0.376,0.016},
	{-2.7,29.5,0.3,-0.029,-0.375,0.016},{-2.6,30.2,-0.2,-0.035,-0.383,0.016},{-2.6,31,-0.8,-0.043,-0.392,0.016},{-2.6,31.4,-1.1,-0.049,-0.397,0.016},
	{-2.6,31.5,-1.1,-0.05,-0.396,0.015},{-2.5,31,-0.8,-0.044,-0.39,0.015},{-2.5,30.2,-0.2,-0.033,-0.38,0.015},{-2.5,29.5,0.3,-0.022,-0.371,0.015},
})
A.dir_Rapier_pasAv = clip(4.2, {
	{-3,29.5,0.3,-0.013,-0.381,-0.001},{-3,30.2,-0.2,-0.013,-0.389,-0.007},{-2.9,30.9,-0.7,-0.013,-0.398,-0.014},{-2.9,31.4,-1.1,-0.013,-0.403,-0.021},
	{-2.8,31.4,-1.1,-0.012,-0.402,-0.022},{-2.8,30.9,-0.7,-0.012,-0.395,-0.016},{-2.8,30.2,-0.2,-0.012,-0.385,-0.005},{-2.7,29.5,0.3,-0.012,-0.376,0.001},
	{-2.7,29.5,0.3,-0.012,-0.375,-0.001},{-2.6,28.8,0.8,-0.012,-0.383,-0.008},{-2.6,28.1,1.4,-0.012,-0.392,-0.015},{-2.6,27.6,1.8,-0.012,-0.397,-0.022},
	{-2.6,27.6,1.8,-0.012,-0.396,-0.024},{-2.5,28.1,1.4,-0.011,-0.39,-0.018},{-2.5,28.9,0.8,-0.011,-0.38,-0.007},{-2.5,29.5,0.3,-0.011,-0.371,0.004},
})
A.dir_Rapier_pasAr = clip(4.2, {
	{-3,29.5,0.3,-0.013,-0.381,0.034},{-3,28.8,0.9,-0.013,-0.389,0.04},{-2.9,28,1.4,-0.013,-0.398,0.048},{-2.9,27.5,1.8,-0.013,-0.403,0.054},
	{-2.8,27.5,1.8,-0.012,-0.402,0.056},{-2.8,28,1.4,-0.012,-0.395,0.049},{-2.8,28.8,0.8,-0.012,-0.385,0.038},{-2.7,29.5,0.3,-0.012,-0.376,0.032},
	{-2.7,29.5,0.3,-0.012,-0.375,0.033},{-2.6,30.2,-0.2,-0.012,-0.383,0.039},{-2.6,31,-0.8,-0.012,-0.392,0.047},{-2.6,31.4,-1.1,-0.012,-0.397,0.053},
	{-2.6,31.5,-1.1,-0.012,-0.396,0.054},{-2.5,31,-0.8,-0.011,-0.39,0.048},{-2.5,30.2,-0.2,-0.011,-0.38,0.037},{-2.5,29.5,0.3,-0.011,-0.371,0.025},
})
-- pieds au repos (repère de la HumanoidRootPart) : pied droit devant, pied gauche derrière et ouvert
local HOME = { L = V(-0.5, 0, 0.55), R = V(0.42, 0, -0.68) }
local YAW = { L = rad(72), R = rad(-8) }
local HIPL, HIPR, ROOTC1, LJ = CFrame.new(-0.3125, -0.1875, 0), CFrame.new(0.3125, -0.1875, 0), CFrame.new(0, 0.1875, 0), 1.125
local function legIK(hipC0, rootCF, foot, yaw)
	local Jt = rootCF * ROOTC1:Inverse() * hipC0
	local tl = Jt:PointToObjectSpace(foot)
	local dist = math.clamp(tl.Magnitude, 0.5, 2 * LJ - 0.01)
	local dir = tl.Unit
	local a = math.acos(math.clamp(dist / (2 * LJ), -1, 1))
	local genou = V(-math.sin(yaw), 0, -math.cos(yaw)) -- le genou suit la pointe du pied
	local h = Jt:VectorToObjectSpace(genou)
	local perp = (h - dir * dir:Dot(h)).Unit
	local u = dir * math.cos(a) + perp * math.sin(a)
	local y = -u
	local z = -(perp * math.cos(a) - dir * math.sin(a))
	local S = CFrame.fromMatrix(Vector3.zero, y:Cross(z), y, z)
	local E = CFrame.Angles(-2 * a, 0, 0)
	return S, E, (Jt.Rotation * S * E):Inverse() * CFrame.Angles(0, yaw, 0)
end
-- home : pieds au repos propres à la rapière ; mener : le pied du côté du déplacement part en premier (Locomotion)
A.dir_Rapier_pasIK = { sol = -2.625, home = HOME, mener = true, ik = function(root, pL, pR, aL, aR)
	local o = {}
	o.LH, o.LK, o.LA = legIK(HIPL, root, pL, YAW.L)
	o.RH, o.RK, o.RA = legIK(HIPR, root, pR, YAW.R)
	o.LA = o.LA * CFrame.Angles(aL, 0, 0)
	o.RA = o.RA * CFrame.Angles(aR, 0, 0)
	return o
end }
end
