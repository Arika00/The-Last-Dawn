-- Last Dawn | Phase 3 : course, sprint, départ et freinage. Faits dans Blender : Perso/Anim_Locomotion/Locomotion_Phase3_V1.blend
-- Une ligne = une image : 44 canaux sur 12 bits (deux caractères), puis une somme de contrôle.
-- Course et sprint : demi-cycle (contact du pied droit -> contact du pied gauche), l'autre moitié est son miroir.
local ORDER = { "Root", "Waist", "Neck", "RS", "RE", "RW", "LS", "LE", "LW", "RH", "RK", "RA", "LH", "LK", "LA" }
local ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
local ABSENTS = { [16] = true, [17] = true, [25] = true, [26] = true } -- torsions de coude, toujours nulles
local TXT = {
course = [[
fbhxfkfGb+gUhBh/gMaKgAiJvq////fOoKeQeZtK9N//gyldeugZa6gAgAhLfBf/jnfdfpTM//ABlie6fUgkepgz:10
fbhsfffPb/gbg7iCgIZ/gAiJvj////fGoNeOeatQ9K//g6lRexgbZAgAgAipfCf1k/fpf6TvABABlxfBfUgreCgv:229
fZhjfbfYcLghg4h/gFaFgAiJva////fAoCeQeZtZ9N//hAkfesgJYLgAgAkEfEgAmTf8gOTuAB//lnfLfYgvdngk:34
fThWfZfecfglg3h4gCadgAiJvP////e9nqeWeXtl9X//hDjFeygKYbgAgAlRfIf8nhgVgkTQ//ABlMfXfdgydcgU:610
fMhGfYfic9gng5htf/bFgAiJvB////e8nEegeUty9n//hEhwe4gMY6gAgAlbfQf6omgzg8SfAB//kofjfjgzdjgA:602
fEgzfZfidigpg+hdf9b8gAiJuy////e9mSeteQuB98//hDhCfAgRYvgAgAkUfcf4phhThSRj//ABkCfufogyd7fs:128
e9gefbffeMgphEhJf7dCgAiJui////fClVe+eLuS+W//g+gbfLgYY5gAgAiIfqf3qRhwhlQfAB//jbf5fsgvegfc:947
e3gIfffZe7gqhMgzf5eUgAiJuR////fIkNfReGui+1//g4fVfWgfaWgAgAfJf4f1q0iHhxQugAgAizgEfwgrfNfR:564
ezfyfkfRfsgphTgbf2fwgAiJuB////fRi6fnd/uy/Y//gvdyfegnclgAgAcjgHfxrJiThxSEgAgAiKgOfzgkf6fN:792
ezfcfqfIgegnhZgBfzhfgBiItyAC//fchTgAd3vB////gkdWfogrcNgAgAcLgVfxrQiShkTggAgAhegYf2gcgifR:458
e1fIfxe/hPgkhcfofwjIgbiAtkAr//fofvgAd3vP////gYc0fwgwb0gAgAcQgifxrGiGhMVDgAgAgxgif3gUg9fc:804
e7e1f4e4h9gehdfPfukfgxh6tZBO//f1eZgAd3va////gLc8f7g0aGgAgAdSgsf2qohzguWugAgAgFgrf3gKhIfs:662
fCemgAe0ingVhbe5fslqhEh0tQBs//gCdMgAd3vj////f+eCgKg0WrgAgAfYg1gBpyhjgSYhgAgAfegzf3gAhBgA:348
fKeagIezjKgLhWelfsmohUhvtKCG//gPcJgAd3vq////fxfWgYgyTPgAgAhjg9gOohhZf/aYgAgAe/g5f1f2gpgU:269
fSeSgPe3jmgAhPeVftnXhhhrtGCb//gcbRgAd3vt////fkgxgjgtQQgAgAjehEgcnPhVfybigAgAfEg+f2fsgDgk:875
fXePgWe9j5f2hIeJfwn4hqhptGCq//goamgAd3vt////fYiNgngkR6AB//kzhIgnmHhUfrbzgAgAfwg/f6fkfXgv:118]],
sprint = [[
e5iHfdeYbJgHiHiegjXogAiJv5////fOrOeQeZsM9N//gymMecgLa9gAgAgEe3gOnPfgf5X2//ABmpe1evgneMgz:25
e5iCfYeibKgOiBihgfXagAiJv3////fGrVeOeasP9K//g6mHefgKYUgAgAiye3gAopgCgbXr//ABmEfCezgtdhgs:89
e3h3fVerbXgUh+iegbXkgAiJvw////fArGeQeZsV9N//hAlCekgJXfgAgAkve4f4p3gxhHW5AB//lMfQe5gxdIge:572
exhnfTeybwgZh9iVgXYFgAiJvl////e9qkeWeXsg9X//hDjQeqgJYJgAgAl1e9f1q9hvh/VzAB//kMfce+gzdDgM:430
eqhUfTe2cTgdiAiGgTY8gAiJvX////e8puegeUsv9n//hEiJeygMYKgAgAlSfJfzr6jAjFUoABABjSfnfCgzdVf4:647
eig9fUe2dAggiFhzgOaJgAiJvF////e9oneteQtB98//hDhne9gTXzgAgAjHfZfxsukikdTaAB//iefyfFgxd5fl:666
ebgkfXezdzgjiNhagJbpgAiJuw////fCnQe+eLtV+W//g+g2fNgbYpgAgAfnfrfwtWmOl9SGAB//huf7fJguerfX:75
eVgKfcesergmiVg/gDdZgAiJua////fIlpfReGts+1//g4fAfYgkbrgAgAbsf8futwnnnJQq//ABhBgFfOgofjfO:224
eRfvfiekfmgpidggf8fZgAiJuD////fRjzfnd/uD/Y//gvcSfcgycOgAgAcWgQfnt9n/nWQ+gAgAgVgPfTghgYfN:480
eRfVfqeagigqijgBf0hygBiItsAC//fchigAd3ua////gkbffkg8cOgAgAcPghfot8m5mFSzgAgAfngafYgZhCfU:426
eTe8fyeQhcgpinfhfskEgbiAtWAr//fofVgAd3uw////gYbRfthEb1gAgAcagvfrtjk5j5UzgAgAe8gmfdgQhcfi:843
eZenf7eJiUglinfDfll+gxh6tBBO//f1dcgAd3vF////gLccgBhHYPgAgAevg6f4srjKiAW6gAgAeVgxfggGhgf0:14
egeUgEeFjGgfikenffnnhEh0svBs//gCbxgAd3vX////f+e2gbhES6gAgAh1hEgQrUiMg3ZDgAgAd3g8fhf8hPgI:152
eoeGgMeEjxgWieeOfbo/hUhvsgCG//gPaTgAd3vl////fxhZgxg+R4AB//kahQgrpnhygTa7gAgAdrhEfifygrgb:232
evd8gVeIkUgMiXd6faqDhhhrsVCb//gcZHgAd3vw////fkjrg6gzVO//ABmBhXhBoDhpgCbwgAgAeGhIflfpf5gp:207
e1d4gcePkrgCiPdsfbqzhqhpsPCq//goYNgAd3v3////fYlmg0ghXI//ABmthVhOmwhmf6b4gAgAe1hKfrfgfBgy:583]],
depart = [[
f1fegAf1gtgBgAf1gAgigAhQiJgAgAgAgLgAewirgAgAgAhbfUgHbfgAgAjRfzf0iahPgBbPgAgAiigwgNgAfNgA:417
esgogAgAe5f3gugggEgPgBhUjRgAgAf7gmf7evjyf7gGgFjHepfrY5gAgAlTfJfumGgefsWBgAgAj+gKgbg0dSe9:358
d9hWgAf1dyfjhXg8gNfwgChemJgAgAfwhafzepmjfzgRgQjCeOfXYSgAgAmSeqfeqnfDetQUAB//ixfqgghIcVea:189
d4hagAfFdoffh9hFgUfxgBhsqAgAgAfmh5fwebqAfzgUgaidePfdXpgAgAk8eufQsleLd+Sq//ABirfkgahGcree:41
d9hTgAeLd5fjilg+gXhAgAh6uBgAgAfkhPf+eHtTf/gDgchTeefrYOgAgAh4fAfHthexelSr//ABjZfngIhCdher:978
eFhBgAdpeifti7glgPjeghh6utBQAafvfPgAd8vqgAgAgReie1f6bqgAgAeYfUfCtBgHf4Q1//ABkDftf7g7eQe8:285
eVgPgBdwgBf/isfxf7lyhGh0tPBwABgEdEgAd3vk////f8cbfMgVdSgAgAd8fzfAq9gxgPSQgAgAksgDgAgsetfU:513
e0fEgHeJiQgJiCetfpnUhghstGCa//gbbUgAd3vt////flerf9guVkgAgAh/gkffoqhOgLVhgAgAkdgogFgLe8f+:191
fNeSgQemj6gAhbd8fooIhvhntJCy//gwaPgAd3vr////fQivgngpSM////lihGgjmGhcf+Z5gAgAh2g+f+fseRgd:874
fOeTgSerj6f9hYd9fpoIhvhntKCy//gxaNgAd3vp////fPmHgUgITi//ABlfg4gwkShggIZYgAgAjKg/gBfqeOge:227
fOeegYe7jrfzhPeDfwn0hrhotWCsABg3adgAd3vd////fJodfrfcSf////kcgqgthkhYgEZ6gAgAk8g+gKfheAgV:638
fEfDgefNiqfmhLeff7mdhUhut2CLAEg6b4gAd3u9////fGqQemekQzAB//jZgWgigjhFf2YvgAgAivgngPfaeVf1:536
e2f/gcfPgyfbhTfXgGjpglh8ulBCAGgxe+gAd3uO////fPrLdxeLRtgAgAiQf5gSeIgoffcBgAgAdDgBgPfcfpfU:188
e1g2gQfAe4fchcgVgQf8gAiJvN////gai6fod/tm/a//fmrJd4ewU1gAgAg4ffgJc3gRfRb7gAgAcMfggPfrg6fa:665]],
freinage = [[
fHecgAfFjDgRg9eefvmchRhwtLgAgAgNcVgAd3vpgAgAfzfGgWg6T3gAgAhJg8gLowhjgNaHgAgAfBg4f0f4gugQ:968
f2eLfyeNiVgQhEfdf5kghDiEuNgAgAfxcMgAdfurgAgAfie6glhdRlgAgAjZhTgUodiBgiYigAgAghhIfyfoecgc:544
gdd/fodahpgUhLgUgEi7g3iVu5gAgAfZcHgAdKtzgAgAfRfUgzh1QS//ABlkhqgem7iUgqZEgAgAhhhaftfacigq:742
g5d5fhcwhBgZhUg/gOh9gvikvPgAgAfFcGgAc5tHgAgAfDgZhCiDRu//ABnUh6gjnAiegwXRgAgAilhif1fNbCg8:473
hOd4fecFghgfhihbgYh1guivvPgAgAe2cMf/cwspgAgAe3h7hOiJSsAB//ofh8genIijgyV1gAgAh+hkf8e/ZrhW:577
hfeBffbVgKggh2hnggiPgui4upgAgAeqdNf4cpsWgAgAerjShMiDSjAB//othkgInDigg0UugAgAishhf/ezY+hm:934
hmeQfqa0gGgWiHhgghi6gujBtngAgAeee2frcksIgAgAefj7g1hpRH//ABoIhCfwmtiQgpUbgAgAjQhbgAeuZHha:771
haejf5a3gUgEiOhIgajogujIsWgAgAeVgkfecgr6gAgAeWj8gVhEQ8gAgAnJgkfmmjh5gUUdgAgAjnhSgEe6Zjg2:6
g8e3gJbrgqfyiCgmgMkJgujMrFgAgAePh1fVcdrpgAgAeQjlf3geTEgAgAl7gQfnmlhgf7UxgAgAjxhHgLfXaMgF:654
gXfHgVdAg/fphkgAgAkPgtjMqBgAgAePiIfTcdrPgAgAePjHfhgCUlgAgAmGgCfsmphKflVVgAgAjug+gUf8a7fT:780
f1fXgWeghOfrg8fef6jugpjGo9gAgAehh4fXcmqegAgAehiMfUfxW3gAgAmlf1fxmog9fcWFgAgAjgg1gagdbqes:774
fgfogTf0hTfxgSfFf8iwgii4n1gAgAfDhZfec3pZgAgAfDhnfLfrYcgAgAmafrfymeg2feW4gAgAjLgsgagxcSea:859
fff5gNgrhKf3fve8gBhigYinmtgAgAfugzfodMoIgAgAfuhKfEfvZegAgAl3fhfwl7g0fnX0gAgAizgigUgyc9ef:502
fjgIgHhGg2f7fafBgEgRgPiVlpgAgAgagNfxdjm2gAgAgagoe9f1amgAgAlNfafumNgyfyWkgAgAlNgdgSgvdrew:416
fqgTgChCggf/fZfNgDfNgGiEksgAgAg/frf6d5lpgAgAg/gPe5f8bagAgAksfVftmNgxf6WCgAgAlqgYgOgpeVfI:910
fxgXgAgqgLgAfjfegBeigBh3j6gAgAhXfWf/eJkrgAgAhXgBe3gAb2gAgAkWfTfsmRgwf8V/gAgAjUgTgMghexfj:815
f4gXgAgMf5gAfyfwgAecgAhvjWgAgAhZfUgAeRkDgAgAhZf+e3gDb7gAgAkOfUfrmnguf6VJgAgAiPgSgNgae6f7:715
f+gWgAfufqgAgCgAgAe4gAhqi1gAgAhIfigAeWjfgAgAhIf9e3gFb7gAgAkJfUfqlpgvf6WLgAgAiSgSgNgUe+gO:240
gAgWgAfbfhgAgMgKgBfmgAhliXgAgAgsf4gAebi+gAgAgsf8e3gGb+gAgAkGfUfpj/gxf7YmgAgAiYgTgLgPfBgU:814
gAgUgAfYfhgAgOgLgBgXgAhhh+gAgAgNgRgAefiigAgAgNf7e4gHcBgAgAkEfVfoihgzf8bCgAgAidgUgIgMfEgU:680
gAgSgAfYfjgAgOgLgBg/gAhehtgAgAf0glgAeiiPgAgAf0f6e5gIcDgAgAkCfXfoifg0f9bFgAgAicgVgIgKfGgU:237]],
}
local val = {}
for i = 1, #ABC do val[ABC:byte(i)] = i - 1 end
local rad = math.rad
local C = { fautes = 0 }
local function pose(v, miroir)
	local out = {}
	for i, jn in ipairs(ORDER) do
		local x, y, z = v[i * 3 - 2], v[i * 3 - 1], v[i * 3]
		local nom, p = jn, nil
		if miroir then
			y, z = -y, -z
			if #jn == 2 then nom = ((jn:sub(1, 1) == "R") and "L" or "R") .. jn:sub(2) end
		end
		local r = CFrame.fromEulerAnglesYXZ(rad(x), rad(y), rad(z))
		if jn == "Root" then r = CFrame.new((miroir and -1 or 1) * v[46], v[47], v[48]) * r end
		out[nom] = r
	end
	return out
end
for nom, txt in pairs(TXT) do
	local a, b = {}, {}
	for ligne, somme in txt:gmatch("([%w%+/]+):(%d+)") do
		local v, c, k = {}, 0, 1
		for i = 1, 48 do
			if ABSENTS[i - 1 + 0] and i <= 45 then v[i] = 0
			else
				local q = val[ligne:byte(k)] * 64 + val[ligne:byte(k + 1)]
				k += 2
				c = (c * 31 + q) % 997
				v[i] = (i <= 45) and (q - 2048) * 180 / 2048 or (q - 2048) / 1024
			end
		end
		if c ~= tonumber(somme) or k ~= #ligne + 1 then C.fautes += 1 warn("[CourseV1] image abîmée", nom, #a + 1, c, somme) end
		a[#a + 1], b[#b + 1] = pose(v, false), pose(v, true)
	end
	if nom == "course" or nom == "sprint" then
		-- deuxième moitié du cycle = miroir de la première
		local n = #a
		for i = 1, n do a[n + i] = b[i] end
		C[nom] = { f = a, n = #a, c = {} }
	else
		C[nom] = { f = a, n = #a, c = {} }
		C[nom .. "M"] = { f = b, n = #b, c = {} }
	end
end
C.course.c.stride, C.sprint.c.stride = 8.6, 9.8
-- départ : distance parcourue (studs) à chaque image ; le pied gauche se pose à 2,87 studs (phase 0,5)
C.depart.c.dist = { 0, .077, .281, .579, .947, 1.366, 1.823, 2.309, 2.816, 3.338, 3.872, 4.414, 4.963, 5.516 }
C.depart.c.pose = 2.868
return C
