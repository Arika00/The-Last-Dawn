from course30 import *
import base64,struct
P['poign']=30
J=['RS','RE','RW','LS','LE','LW']; V=[image(i/N,'course') for i in range(N+1)]; bilan('course',V,dt=1/54); W=[image(i/N,'sprint') for i in range(N+1)]; bilan('sprint',W,dt=1/54); print([v['_th'] for v in V[::4]])
b=b''
for v in V[:N]:
    for j in J: b+=struct.pack('<4h',*[round(x*32767) for x in q16(v[j])])
T=base64.b64encode(b).decode()
open('out/CourseEpee.lua','w').write('''-- CourseEpee : bras de la course à l'épée d'armes (02/01/2027), calculés sur les pas et le buste de notre course (CourseV4). Jambes, bassin, buste et tête restent ceux de la course.
-- Bras de l'épée : balancement court, main à la hanche, lame basse pointée vers l'avant et un peu dehors. Bras libre : coude plié, il pompe à l'opposé.
-- 32 images = un cycle (0 = pose du pied droit). Quaternions x, y, z, w (16 bits) : RS, RE, RW, LS, LE, LW. Ne pas modifier à la main (course30.py, export_c30.py).
local T = "%s"
local NOMS = { "RS", "RE", "RW", "LS", "LE", "LW" }
local b = game:GetService("EncodingService"):Base64Decode(buffer.fromstring(T))
local f = {}
for i = 0, 31 do
	local p = {}
	for n = 0, 5 do
		local o = (i * 6 + n) * 8
		p[NOMS[n + 1]] = CFrame.new(0, 0, 0, buffer.readi16(b, o) / 32767, buffer.readi16(b, o + 2) / 32767, buffer.readi16(b, o + 4) / 32767, buffer.readi16(b, o + 6) / 32767)
	end
	f[i + 1] = p
end
return { f = f, n = 32, c = { stride = 9.6, cale = true } }
'''%T); print(len(open('out/CourseEpee.lua').read().encode()))
