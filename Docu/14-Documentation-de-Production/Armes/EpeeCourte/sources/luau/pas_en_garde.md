# Pas en garde de l'épée d'armes (30/12) : lignes changées

`ReplicatedStorage.Combat.Locomotion.AppuisV8` (partagé par toutes les armes ; tout est derrière `epee`, donc ArmingSword seule ou avec bouclier) :

```lua
local epee=(kind=="ArmingSword" or kind=="ArmingSwordShield") and vite<.5
if epee then rythme*=1+.46*(1-2*vite) end                              -- pas plus longs, moins nombreux
period=clamp(period*rythme*(1+.25*clamp(1-speed/4,0,1)),.11,epee and .46 or .40)
local spreadLimit=(epee and .9 or .74)-.06*(back and diag or 0)+.22*vite
local travel=epee and .92 or .99
local minSpan=.80-(epee and .18 or .09)*lateral-.26*vite
width+=lateral*(math.max(1.30,(epee and .61 or .72)+reach)-width)-.24*vite
angle(k) : epee -> (k=="L" and -2 or -30)-drive*(dir.X*6+sign(k)*2)     -- pieds orientés comme en garde
if epee then x-=dir.X*side*.05 end
rel : epee and 1.3 or 1.42 ; z+=s*(epee and .08 or .171)*drive
départ lent (speed<2.5) : comme la rapière, chaque pied garde son orientation jusqu'à son premier pas
tenue : epee and .26 or .17 ; due : epee and 1.08 or .95 ; flip : epee and .27 or .5
freinage : u>.62 and not epee (le pied remontait d'un coup) ; retour du but *(1-smooth((u-.5)/.35))
f.w=f.from:Lerp(f.goal,travelled(u,epee and 0 or lateral)) ; hauteur du pas figée au départ (f.lat)
bascule du pied : sin(...)^2 au décollage, puis suivi doux (exp -36 dt)
calme12 : epee and .2 ; bob-=(.21+(.08-.21)*lateral)*smooth(speed/2.5) -- bassin à la hauteur de la garde
arrêt : chaque pied reprend sa place et son orientation de garde (gauche -6°, droit -48°)
finish : arque et tension douce du genou aussi pour pf.souple (= epee)
```

`Locomotion` : `elseif kind=="ArmingSword" then profil=math.rad(-24)*(1-math.clamp(mc.pf and mc.pf.vite or 0,0,1))`

`CombatClient.RaccordDoux` : le ressort ne touche plus au bassin ni aux jambes quand `mc.pf.souple` est établi (gf > .97, plus de 0,35 s, en mouvement, garde levée).
