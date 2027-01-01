-- DaguesCourse : haut du corps de la course aux dagues (V21, 01/01/2027), fait dans Blender sur les appuis de notre course.
-- Bras en avant et bas, coudes pliés, lames ouvertes vers l'avant, prêtes ; léger balancement opposé aux jambes.
-- 32 images = un cycle (0 = pose du pied droit). Quaternions x, y, z, w (16 bits) : RS, RE, RW, LS, LE, LW. Ne pas modifier à la main.
local M = { PENCHE = 6, LEVE = 4.5 } -- buste un peu plus engagé que la course mains vides ; la tête garde l'horizon
local T = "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"
local b = game:GetService("EncodingService"):Base64Decode(buffer.fromstring(T))
local f = {}
for i = 0, 31 do
	local p = {}
	for n = 0, 5 do
		local o = (i * 6 + n) * 8
		p[n + 4] = CFrame.new(0, 0, 0, buffer.readi16(b, o) / 32767, buffer.readi16(b, o + 2) / 32767, buffer.readi16(b, o + 4) / 32767, buffer.readi16(b, o + 6) / 32767)
	end
	f[i + 1] = p
end
-- n : 4 RS, 5 RE, 6 RW, 7 LS, 8 LE, 9 LW (ordre de GardesAxesR15)
function M.pose(n, ph)
	local x = (ph % 1) * 32
	local i = math.floor(x)
	return f[i % 32 + 1][n]:Lerp(f[(i + 1) % 32 + 1][n], x - i)
end
return M
