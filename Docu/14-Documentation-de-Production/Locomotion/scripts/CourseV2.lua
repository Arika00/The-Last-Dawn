-- Last Dawn | Phase 3 (V10.4) : départ, course et sprint refaits sur la foulée mesurée dans la vidéo de référence.
-- Fait dans Blender : Perso/Anim_Locomotion/Course_Video_V4.blend. Le freinage reste celui de CourseV1.
-- Une ligne = une image : 44 canaux sur 12 bits (deux caractères), puis une somme de contrôle.
-- Course et sprint : cycle entier (0 = pose du pied droit), gauche et droite légèrement différentes.
local ORDER = { "Root", "Waist", "Neck", "RS", "RE", "RW", "LS", "LE", "LW", "RH", "RK", "RA", "LH", "LK", "LA" }
local ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
local ABSENTS = { [16] = true, [17] = true, [25] = true, [26] = true } -- torsions de coude, toujours nulles
local TXT = {
course = [[
eqgmf6eJeVfciXhEglcwjCjoudgAgAdUa/b3c5s2////fZmMejfBb4gAgAgufog0kNfsfSRY//AAimfdgigkevgp:60
epf9foeJfbfzijgogibykNjJt7////bva7bldNtz////fpl6fFfcZegAgAiPf5gvmmf8fgUAAA//kTftg/gyeBgj:739
erfffSeJgVgOipgKgebykcjHtH////dKa7cLcPvk////gTkcfhfwYigAgAkZgJg8ogf+fdVBAA//kvf3hjg8dsgU:179
ezfKfHePhIgcigftgbb1kbjBsy////ezaWcQbou2gAgAguibfygOYqgAgAlBgRgypsf5fNUS//AAkEgCh9g/d2gA:644
e+e4fHeZh5geiOfTgabvkLjTsh////fBZgcdbPuAgAgAgYhCf2giYdgAgAjFgUgnqFgNfQRyAA//ipgWh9g8edfs:515
fFehfHediqghiAe8gYb3j2j3sZ////fHY1c0a1tegAgAf2fWf5g6aAgAgAfJgdgbpyhCfySJgAgAgngthkgyfYfd:337
fEeFfOeZjbgjh/epgRcUjokasZ////fPYndDafsmgAgAfxdHf3hRdLgAgAbTgzgLpEhpgHWmgAgAefhEhAgkgWfX:260
e8dqfgePkGghiLeagFc7jekwse////fUY5c9aWrNgAgAgIcOf/hceNgAgAaEhOf4oKh3gBargAgAczhagagThJfd:406
eydbfveGkdgliVeQf1dTjYkosg////fWZlcuaep0gAgAgbb8gIhjeUgAgAZphhfpn3iBgAcigAgAcwhlgAgDhhfs:77
etdhf4eCkYgsiXeNfodNjfkAsg////fUajcRa4otgAgAgUcEgOhjdigAgAaBhkfgnoiFgLdVgAgAdZhgfuf0hagA:533
esd+f+eFj0gviReTfectj+jBsi////fTbxbybYoLgAgAgFeSgdhSYzgAgAcghQfqnLh/gedqgAgAd7hNfffog1gU:214
esergFeLi4gqiOegfZcDkMiqsk////fTcrcLbtqwgAgAfIhVgfg5TAgAgAf4g4fsmlhugudegAgAeugyfTfgf7gj:353
erfcgSeNhygciUe0fWbYj4jNsq////fVcOcPcSv8////cXj+gMgfRG//AAiighfdmJhRgtcAgAgAgqgXfOfce9gp:982
eqgGgleLgvgGigfNfWa/kOjAtN////febYbVcYtW////bvmTf2gNTuAA//kSgRfBl6gugOZfgAgAiNgGfXfaeJgj:502
esgjg5eKf0fsimfrfbbDkUi0um////f/bybJcws/////d8oKfugMUtAA//kxgHefkhgVf6YZgAgAkcf2fMfZdugU:917
e0g3g5eQe9fliegKfiarj0jwv0gAgAggb5bxcSsm////e/pUf7gpT8AA//kHf7eGiggLfqYggAgAlFfufUfZdygA:138
e+hJg5eaeLffiMgofoZ9jgkYuwgAgAgdb+cUbxsX////fCptfnglRcAAAAirfoeHhKgHfXYMgAgAjOfqfffZeTfs:963
fFhgg5eedafZh/hAfuZVjBk9uLgAgAgAcRcpbOsU////fJpbe3gHSegAgAgpfSeffjgEfCZkgAgAfYfhfofafIfd:601
fDh9g5eWcrfPiAhSf1ZJiiletfgAgAfwcxc0awsX////fSoveLfrW5gAgAege7fDdNgKemc7gAgAbefMf2fcgDfX:862
e7iYgyeIcCfJiMhgf/ZbiZlwsPgAgAf9dSc+aksb////fWn5d1fka1gAgAc3elfncQgGePeEgAgAaMexgIfggyfd:665
exingid+bqfIiYhqgLaDinlsqkgAgAgadedEa5sc////fVnvdtfochgAgAc2eagAb9f+eJeMgAgAZxeegWfohKfs:102
esihgXd7bufGiahvgXa3i9lVpLgAgAgldJc5btsc////fTnkdufjdSgAgAddefgRcKf2eMdSgAgAaLecgff0hDgA:80
eriEgPd/cQfHiUhqgfb4jWkxoegAgAgRcecScxsg////fTnLd2fUdlgAgAd+eygfekfiehYOgAgAczewgUgDgggU:415
erhXgHeGdNfNiRhbgkcyjSkNp6gAgAfdbtcTcvsm////fXmneIfDdYgAgAexfNgshifde6SrgAgAgBfIgTgTfqgj:459
]],
sprint = [[
dafZf4dafHfNjkhthQatlWkRsn////dDeaapbKongAgAi2nZe2enc1gAgAesgShCoJheg2XT//AAkHgZgogmemgp:690
dbenfsdZgqf0jvgxg3cNlej5sl////eMdqZWaqmcgAgAi2m3fofOaegAgAhPgohApuighoaR//AAmwg1hVg0eKgh:167
ddeJfZdUhrgbj3gGgkdilxjus0////fUc2ZnabmbgAgAgblYgNfwZUgAgAjxg6hOq8jnikbe//AAn5hLh1g9eAgR:346
dld9fHdViGg1jwf0gceClakosz////fZbva8aZn0gAgAe9j9ghgfYWgAgAkPg7hDsMhWgWa2//AAnlgtiwg/eKf8:324
dzd2fHdhiOg3jcf1gceDlKllsx////fXaVcmaQpzgAgAeAjGgggzXSgAgAhwgyg3s2fEd4YYAA//mHgtjNg7enfo:436
d+dtfHdsiZg8jIf2gaeEkvmgsx////fSZYeOZsrVgAgAdyhhgbhKYugAgAdTgygqs/fhd+UJ//AAjohAi3gxfOfb:835
d/defHdpi4hLjCfkgNeVkEnEsx////fSZgfdY9sIgAgAeQe6gPhncNgAgAZ4hGgRsVhKfURogAgAgZhTiBgjf2fX:31
d1dSfOdZjphdjOe3fyefjZm3sx////fSaifyYmsLgAgAe3dugJh3d2gAgAYThdf6q1iGgFYNgAgAdAhmg/gRgVff:459
dmdXfndMkZhijdd8fLeIjMlvsx////fTbufUYur/gAgAfWdfgMhodygAgAYAhifvpwiMgJcxgAgAbXhvgEgAghfv:491
dbdzf9dHknhkjidMemdXj3j7sz////fTckeuZJslgAgAfUexgVhKa3gAgAZYhOf0pwiLgddtgAgAb1hbfmfxgZgE:193
dYengLdOkChZjdc/eWcnkPjBss////fScqeTZ0vBgAgAeaiogTglTNgAgAdWgsf+pSh/g3eAgAgAccg3fTfmf9gY:701
dafngRdZivhCjZdaecdmjLi8us////fha9bBb7tv////dAllfjfzSkAA//g0gKf0oThjhHd6gAgAdVgPfHfefWgl:252
dcgmgWdehCgjjeeQexewjxkMrvgAgAh4a3agbUsi////dGnxeZe6W///AAkHfofYnXg8hDc1gAgAesfvfBfaeugp:622
ddhYgddbfdgCjrfLfJeilzlHnNgAgAi2cnaabrsr////ezpSdWeKZ8AA//myfJeum3gNgfabgAgAhQfZfGfZePgh:435
deh2gsdUebfgj0f2fbd6mBlhmMgAgAh/d2akbUsz////faqccQdSbH//AAn+eweOlbftgCZNgAgAj0fHe5fZeAgR:648
dmiFg5dWd9fJjwgIflc5lFlmnAgAgAfneXbCaWsy////fVrseDfGacAA//nqfKdZkCfbfZYNgAgAkTfEfEfZeHf8:314
dyiMg5dhdzfEjcgJfobcjqlqo0gAgAeXehbcZYsx////fRsbf9hMX9AA//mLfMc9jNfbfFXGgAgAh2fMfOfaeffo:36
d9iUg5dsdpe8jIgJfuaOiHmGqrgAgAd0esb7Yksw////fSsjfwhTTsAA//jqe9dShpfieyYdgAgAdcfMfZfbfDfb:949
d/ihg5dpdMesjCgbf7aAgsm4sBgAgAd6e2cgYSsw////fSr6eigXSEgAgAgaeteFe/fxeacAgAgAaAe7fvfdfpfX:817
d1irg5dXcgeVjOhGgVa0gEnbshgAgAebenc8Y1sx////fTqcdqfnYogAgAc+ebfGduf6eFdxgAgAYYengDfigGff:486
dlingqdFb1eJjfh/g4b/gTnbsegAgAfEdzczaSsy////fTpkdcfWc2gAgAbbeTf9dhf6eKdtgAgAYDeigMfqgSfv:711
dZiMgUc/bmeKjmiuhac2g3m/stgAgAfUc6b2cUs0////fTpqdefHdtgAgAb4emgae8fueoangAgAZfe2gHf2gKgE:209
dVhagGdFcJeWjji8hrdEhSmPuRgAgAe1cvb5dKtI////fSpQdseweAgAgAcefJgti2fqfNS9gAgAdafWf/gFfwgY:260
dXgZf/dRdbetjgiihlb/i+k0ux////dqeYdRcJurgAgAgUoUeLehd5gAgAdVfxg6l5gWf9S1AA//g2f3gKgWfLgl:295
]],
depart = [[
f1f3gAf1gDgAgDgGgAeYlMiXjXgAgAe8enbRd5jUgAgAe8gXemgzcFgAgAjpfBe1iehCgBbPgAgAifgjgJgAfNgA:477
fVfugCfVfegBgqgxgCfLlui0jQgAgAe8fcb6dgjOgAgAe8hCesgqbDgAgAkffCe0jehEf3ZmgAgAjmgpgZgceNfY:89
e1fagDe0euf6hRhzgVdXjtjij/gAgAe8eOb2exjRgAgAe8hqe3gqZ5gAgAljfJevkNhNf0YFgAgAk3g3grgtdJe2:956
eSfOgCeRezf0h6h7gmYugxmFnfgAgAe8Zzd+fulHgAgAe8iKe/gyYrgAgAmxfKegpGg2fgR1gAgAjYgxhBgzb0eg:946
dsfMgDdrfDf0iphwgtXAgMnEqGgAgAe8XjhJc4oAgAgAe8i5fIg/WzgAgAnifIeIrJgefKRrgAgAjKgwhBgraQea:881
dMfdgHdMfUf6jShPgfXBhmmCrMgAgAe8YWiDa4qogAgAe8jpfVhLU7gAgAmMfTdzqJgrffUJgAgAkigrgwgZZmec:735
cvgDgLcufef+j4gfgDYVh2lfqwgAgAe8aghCbQtKgAgAe8kKfmhPUEgAgAi5fmdWplgWfbT8gAgAlvgXgnf/Zmej:436
cig0gOcgfTf6kIf8fqZ4gfl1pfgAgAe8cGf8dYu7////e8i8fhhBVVgAgAgUfvcxoVf6fRUPgAgAm6f7gYfbZves:171
cjhUgRcfevfukHgGfsZmfcmspugAgAe8c0emfJuA////e8l2gkhHQN////fdgeb+l/fsfBWHgAgAnXfpgYfOasfA:652
clhOgKcienfkkEgYgBZYfPmzq6gAgAe8c7eofHth////e8plihjVUPAA//iIgTb4jJgAfBZLgAgAmqfvgrflbyfj:289
cqgjf5cqfqfwj+f7gHawfgldsDgAgAe8cEd4eLs4////e8sBkDlSSL//AAiTfmdFi5gNfQX9gAgAjWf5g+gJcsgE:784
c5fpftc0hggOjtezfwbudvkpve////e8bQdWeGtw////e8rzg0h1TpgAgAiofofMhdgdfoZGgAgAepgAhZgldRgU:856
dEe0focvjbgujfdhfNayd/jfs1////e8bQejbRvFgAgAe8pjf6gMYdgAgAiLgRgNiZghf9WcgAgAdKgBh7g2c9gP:212
dGePfnchk5hHjXceeqbdbskRsW////e8ayesZbsVgAgAe8obgfgrW/gAgAjfgigImAgggDQfgAgAeIf9ighCcTgA:232
dHd3focWl7hZjPbuePcAZolEr7////e8abfVYCrlgAgAe8mZgxhGWrgAgAl0gwf9ppgdfzUB//AAgCgHixhHcAfx:208
dIdsfqcQmhhljIbQd9cPYlldrp////e8aOfaXWrZgAgAe8i6gjhYZigAgAmVg0fmsKgzftWV//AAiQglikhDccfj:892
dIdsftcQmthrjBbDdybZaGkurk////e8aJeyXXrogAgAe8igg2hyYBgAgAiqg8fVsvihhDWhAA//knhJiDgwdUfa:480
dKd2fwcXmkhri9bEdvacdQjBry////e8aTdlX3sLgAgAe8gkgxh9aRgAgAdkhMe0snjch1U4//AAmihghmgWeIfX:169
dReJf0cnmJhki1bRd3aKfmhssO////e8avcmYftzgAgAe8gKgvh1aMgAgAbZhWelsVjPhuQ0//AAl1hUg4f6eafX:36
ddemf4dAlchUipbqeHaEgwhJsw////e8bGcmZGvC////e8jCg8heUygAgAcihEe5qAiOhBWkgAgAi/g6gFfheafX:425
dnfOf8dWkYhCihcPeZa4gDicu5////e8aybAaYtN////e8mmgmg9QSAA//ebgifQnChhgwa8gAgAhZgifwfReZfY:845
drf7f+dkjEgvihc6erbIifiqsRgAgAe8cqbQaQs+////e8qHgBgjT1//AAgOgEfQl8g+gfYzgAgAjlgNf3fEdmfZ:352
dvghf+drh6gbiidkfAaVjKi3qIgAgAe8eebtZssy////e8sLh/ipVaAA//hwgCeWjYgfgKZAgAgAl5f6f8e6czfa:376
dxg0f6dwhNgLijeBfUZejCjRpmgAgAe8fub6ZDsv////e8sekzlqVK//AAjIf7dhh7gQf5YdgAgAjwfwgGe5dXfd:473
d1g1f0dzhAgBiheQflZViBj4pqgAgAe8gJbmYssz////e8sZkql4TX//AAkMfkdjgfgIfvZzgAgAdwfngXfCepfi:23
d7gqfwd4hLf9iceRfwaTggkQp3gAgAe8fpa3Y8s9////e8sQh6jMQKgAgAjvfaemfXgHfwa0gAgAbWfjgnfVfyfp:659
eEgZfsd/hkf8iSeLf3bqe1kJrpgAgAe8elaAZutL////e8qWfKgEWegAgAhyfngEh4gIf4VCgAgAdEfogofxf3fy:204
eSgOfseJhbf1iJedgDbyecjwv6////e7dBZta9tU////e/nIeyfLcogAgAfOf0g3kbgIf4QfAA//f0frgpgXfGgD:113
edf9fpeLg+fziQfJgRbzhei4t5////dob4abb5t7////fLmNfBfSahgAgAhef7g1mtgKfzT/AA//irfxg1gleXgQ:939
emfffWeIg8gKigfmgYcCjSjNtE////dtbSbpb1v6////gAkZfhfxYsgAgAkWgJg4ozgIfnVE//AAkGf5hcg1dxgP:534
e3fDfIeThggciYffgab0kMjLsq////e/aBcQbbuXgAgAgnhxfzgWYkgAgAkegSgtp+f9fKTY////jegKh/g+eDf3:263
fEemfHedihggiBfAgYb0j5jwsZ////fGY7cwa6tlgAgAf7fxf5g1ZdgAgAgAgbgdp5g3frRVgAgAhBgphqg1fMff:27
fDeAfReXjkgiiBemgPccjmkgsa////fQYodDacsXgAgAf0c6f4hUdQgAgAbLg4gHo5hsgGXagAgAeHhJg5ghghfX:9
e2dffpeKkWgjiReUf8dMjakwsg////fWZPc1aZqYgAgAgVcCgFhgeWgAgAZvhafwn8h9f/b8gAgAcnhjgKgKhbfk:63
]],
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
		if c ~= tonumber(somme) or k ~= #ligne + 1 then C.fautes += 1 warn("[CourseV2] image abîmée", nom, #a + 1, c, somme) end
		a[#a + 1], b[#b + 1] = pose(v, false), pose(v, true)
	end
	C[nom] = { f = a, n = #a, c = {} }
	if nom == "depart" then C.departM = { f = b, n = #b, c = {} } end
end
C.course.c.stride, C.sprint.c.stride = 9.6, 10.0
-- départ : distance parcourue (studs) à chaque image ; le pied droit se pose à 10,6 studs (phase 0 de la course)
C.depart.c.dist = { 0, 0.041, 0.123, 0.25, 0.428, 0.647, 0.898, 1.18, 1.494, 1.833, 2.194, 2.575, 2.972, 3.386, 3.814, 4.258, 4.718, 5.189, 5.668, 6.157, 6.654, 7.161, 7.678, 8.2, 8.728, 9.26, 9.796, 10.336, 10.88, 11.427, 11.975, 12.525, 13.076, 13.628 }
C.depart.c.contact = 10.6
return C
