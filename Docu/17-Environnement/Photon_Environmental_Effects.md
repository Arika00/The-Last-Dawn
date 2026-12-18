# Photon — neige, feuilles et interactions environnementales
The Last Dawn — place de développement 010.

## Pour les auteurs de maps
- Le système est local au joueur : aucun script par arbre et aucune feuille physique répliquée.
- Les arbres existants et futurs sont détectés si leurs parties de feuillage portent un nom contenant `Leaves`, `Foliage`, `Canopy`, `Feuillage` ou `Aiguilles`. Utiliser des parties ancrées. Les troncs, écorces et branches sont exclus par leur nom.
- Pour un modèle atypique, ajouter le tag CollectionService `PhotonCanopy` à la partie de feuillage, ou au modèle ne contenant que du feuillage. Facultatif : attribut texte `PhotonLeafSpecies` sur la partie de feuillage ou un parent : Pine, Spruce, Larch, Beech, Aspen, Oak, Maple, Chestnut. Un export fusionné sans espèce explicite produit un mélange discret.
- La neige se déclenche via `workspace.PhotonWeather` (attribut : Snow / Blizzard). Les grandes surfaces importées reçoivent une couche qui reprend leur géométrie; les autres sont échantillonnées par le dessus. Les toits et surfaces inclinées sont pris en compte; la couverture des zones abritées complexes reste approximative. Si un MeshPart exceptionnel ne doit pas recevoir la copie directe (par exemple un sol intérieur couvert), ajouter l'attribut booléen `PhotonSnowNoDirect=true` ; il passe alors par l'échantillonnage.
- Le vent provient de `ReplicatedStorage.Photon.GetWind()` ; inutile de recoder un vent pour les nouvelles maps.

## Pour les auteurs de sorts (à lire avant de modifier les effets)
Un objet visible nouvellement créé et animé à proximité du joueur (mur de terre, rocher, etc.) est détecté automatiquement pendant ses trois premières secondes. Les feuilles au sol réagissent à son déplacement, avec un budget limité. Pour les sorts existants, sans objet, sans déplacement physique lisible, à apparition instantanée, ou qui ont besoin d'un impact précis, employer **une seule interface** à l'instant de l'impact :

```lua
local RS = game:GetService("ReplicatedStorage")
local EnvironmentalForce = require(RS.PhotonModules.PhotonEnvironmentalForce)

-- position DU SOL, rayon en studs, direction et intensité de l'impulsion :
EnvironmentalForce.Emit(impactPosition, 5, Vector3.new(0, 8, 0))

-- Impact dirigé horizontalement, par exemple :
EnvironmentalForce.Emit(impactPosition, 4, direction.Unit * 7)
```

- Depuis un Script serveur, l'événement décoratif est envoyé aux clients (le client ignore les effets hors de sa zone). Depuis un LocalScript, il est uniquement local. Ne pas faire les deux pour le même impact.
- Rayon borné à 0,5–20 studs; intensité bornée à 20. Utiliser une force discrète (~2–8) plutôt que le maximum. Émettre au moment utile, jamais à chaque frame.
- Ce système est uniquement visuel. Il ne fait ni dégâts, ni knockback, ni changement de gameplay. Le RemoteEvent `PhotonRemotes.EnvironmentImpulse` est serveur → client : aucune demande client ne doit être acceptée comme autorité du gameplay.
- Pour un futur autre effet décoratif (herbe, poussière…), brancher une fois son propre consommateur local : 
```lua
local connection = EnvironmentalForce.Connect(function(position, radius, velocity)
    -- filtrer distance, visibilité, budget et intensité ici
end)
-- connection:Disconnect() lors de l'arrêt du système
```
- Les sorts purement visuels sont impossibles à reconnaître de façon universelle sans un signal. Ce contrat évite d'ajouter un appel distinct aux feuilles, à l'herbe et à la poussière.
- La marche normale (~6 studs/s) ne déplace pas les feuilles. En courant il s'agit d'une petite perturbation, en dash d'un déplacement plus marqué mais limité à quelques feuilles. La neige dense masque le tapis de feuilles et arrête ses interactions.

## Organisation et budgets
- `PhotonModules/PhotonSnowSurface` : index spatial, géométrie de recouvrement, contacts, résolution progressive. 
- `StarterPlayerScripts/PhotonGroundSnow` : accumulation et fonte, traces liées à la pose des pieds et aux glissades. 
- `PhotonModules/PhotonLeafArt` : palettes originales des huit espèces, deux variantes ; `PhotonLeaves` rend des silhouettes en géométrie colorée sans texture alpha runtime.
- `StarterPlayerScripts/PhotonLeaves` : index du feuillage, feuilles animées à 30 Hz, réutilisation des instances, tapis au sol regroupé par cellules de 24 studs, suppression hors zone et masquage sous neige.
- Qualité Low / Medium / High / Ultra : plafonds 25 / 48 / 76 / 112 feuilles animées, 15 / 25 / 36 / 46 cellules au sol. Aucune collision, ombre ou simulation physique Roblox pour ces feuilles.
- `PhotonSnowCover` sur le joueur local est l'épaisseur visuelle normalisée de neige (0–1) : les futurs effets peuvent l'utiliser pour adapter leur rendu.

## Contrôle à chaque nouvelle map
Tester la transition Clear → Snow → Blizzard → Clear, plusieurs angles caméra, un sol près du joueur, la distance, un toit incliné et l'intérieur d'un bâtiment. Vérifier les traces de marche, course et dash. Tester un arbre nouvellement importé, le vent faible/fort, un impact purement visuel via Emit, et la disparition des feuilles sous la neige. Mesurer le budget CPU/GPU sur des appareils plus modestes; les budgets ne remplacent pas un profilage réel. Les MeshParts complexes ou mal configurés peuvent nécessiter le tag/attribut ci-dessus.
