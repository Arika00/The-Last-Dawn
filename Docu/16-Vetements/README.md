# Personnage et vêtements — The Last Dawn

Ce guide décrit le mannequin du jeu et la tenue étalon publiée sur la place de développement `010` (version 805). Le ZIP **The_Last_Dawn_Personnage_Vetements.zip** fournit le mannequin Blender, la tenue assemblée, les scènes de travail et les PNG. Pour créer un habit, ouvre la scène assemblée, duplique le gabarit correspondant et conserve le mannequin à son échelle et en pose de repos.

## Échelle et axes

Dans les scènes d’atelier, 1 unité Blender correspond numériquement à 1 stud dans le Roblox final. Cette convention est propre aux fichiers du projet. Après import, mesure une pièce témoin avant d’appliquer ses décalages. La grille de sculpture d’un pixel vaut **1/16 stud = 0,0625 stud**. Pour une demi-marche, utilise 0,03125 stud. Les pixels d’un atlas UV sont indépendants de cette grille. Un atlas 256 × 256 ne représente pas une surface fixe de 16 studs.

Les dimensions Roblox suivantes sont en **largeur X × hauteur Y × profondeur Z**. Dans Blender, lis-les en **X × Z × Y**. L’avant du mannequin Blender est −Y, le haut +Z. Conserve les noms des pièces à l’export, puis confirme gauche et droite sur le joueur dans Studio. Le nom d’un objet et la position apparente à l’écran sont deux repères différents.

| Pièce Roblox | Studs X × Y × Z | Équivalent en pixels de grille |
|---|---|---|
| Head | 0,75 × 0,75 × 0,825 | 12 × 12 × 13,2 |
| UpperTorso | 1,25 × 1,5 × 0,75 | 20 × 24 × 12 |
| LowerTorso | 1,25 × 0,375 × 0,75 | 20 × 6 × 12 |
| Cou | 0,45 × 0,21 × 0,4 | 7,2 × 3,36 × 6,4 |
| UpperArm (chaque côté) | 0,375 × 1,125 × 0,375 | 6 × 18 × 6 |
| LowerArm | 0,375 × 1 × 0,375 | 6 × 16 × 6 |
| Hand | 0,375 × 0,375 × 0,375 | 6 × 6 × 6 |
| UpperLeg et LowerLeg | 0,5 × 1,125 × 0,5 | 8 × 18 × 8 |
| Foot | 0,5 × 0,375 × 0,75 | 8 × 6 × 12 |

Garde les dimensions exactes de la tête et du cou. Les yeux et les sourcils sont séparés. Le Blender livre la géométrie de référence en pose de repos. Le rig animé de référence est celui du joueur dans Studio.

## Construire les pièces

| Pièce | Segments étalon | Raccord à valider |
|---|---|---|
| Tunique | `Tunique_UpperTorso`, `Tunique_LowerTorso`, `Tunique_LeftUpperArm`, `Tunique_RightUpperArm` | Coupe réellement le col. Ferme le dessus de la manche par des faces UV dans le contour existant. L’ouverture du bas laisse sortir le bras. |
| Pantalon | `Pantalon_LowerTorso`, `Pantalon_LeftUpperLeg`, `Pantalon_RightUpperLeg`, `Pantalon_LeftLowerLeg`, `Pantalon_RightLowerLeg` | Fais déborder légèrement les pièces autour du pivot du genou. Le tissu couvre le pli sans gonfler toute la jambe. Les bandes suivent le tibia et le mollet. |
| Souliers | `Chaussure_LeftFoot`, `Chaussure_RightFoot` | Le col recouvre le bas des bandes. Donne du relief à la semelle, à l’empeigne et aux lacets. |

La manche validée mesure **0,5625 × 1 × 0,53125 stud**. Son centre est à **(0, 0,09375, 0,015625)** dans le repère de l’UpperArm Roblox. Ferme l’ouverture supérieure sur cette enveloppe. Si la manche traverse le trapèze, corrige le contour intérieur ou le placement du segment. Évite d’épaissir toute la manche pour cacher un trou. La ceinture et la cape sont des pièces indépendantes à concevoir et à valider séparément.

## Textures et UV

- Corps 128 × 128, yeux 64 × 64 et sourcils séparés 384 × 512 dans les sources du mannequin. Chaque vêtement étalon est peint en **256 × 256**.
- Dans Blender, règle le nœud Image Texture sur **Closest**. Peins les variations en groupes de pixels. Éclaircis les surfaces exposées et les crêtes des plis. Assombris les creux, la compression et les zones de frottement comme les aisselles. Garde assez de valeurs intermédiaires dans les bruns et les gris.
- Échantillonne la zone de laine du même atlas pour les faces qui ferment les épaules. Aligne le motif à la couture et garde une marge entre les îlots UV pour éviter que les textures bavent.
- Pour Roblox, agrandis les PNG de 256 à **1024 × 1024** au plus proche voisin, sans interpolation. Un pixel peint devient un bloc 4 × 4. Cela préserve les bords à l’export et réduit le lissage visible. Contrôle le rendu final à plusieurs distances, car Roblox filtre ses textures à l’affichage.

## Intégration dans Studio

1. Dans Blender, vérifie les normales, les UV et les dimensions en pose de repos. Exporte uniquement les pièces du vêtement en GLB avec textures embarquées. Utilise des noms uniques qui incluent le membre cible.
2. Importe le GLB dans la place de dev. Vérifie la taille des MeshParts, la texture et l’avant par comparaison avec le mannequin. Aligne chaque mesh sur le segment en pose de repos, puis mesure son décalage local avec `segment.CFrame:ToObjectSpace(mesh.CFrame)`.
3. Le chemin en service est `ReplicatedStorage.TenueEtalonDev` pour les meshes et `ReplicatedStorage.TenueEtalon` pour la pose. Chaque mesh donne sa catégorie dans `Categorie`, son membre dans `Membre` et son décalage dans `ReposLocal`. La pose calcule `limb.CFrame * ReposLocal` et soude le mesh au membre. Les meshes portés sont sans collision, sans masse et sans ancrage. Le module `Vetements` donne accès aux pièces via F3.
4. Adapte le masque du corps sur le modèle `Vet_<slot>` avec l’attribut `Cache`. Le script joueur `CorpsSquelette` masque les pièces visuelles listées. La tunique étalon masque `Torse,Bassin,BrasHautL,BrasHautR` et le pantalon `Bassin,CuisseL,CuisseR,JambeL,JambeR`. Vérifie que le caleçon ne traverse pas la tunique et que retirer une pièce rétablit l’affichage des parties qu’elle couvrait.
5. Les poses de référence sont debout, marche, bras levés, rotation du buste et flexion du genou (jusqu’à environ 75° pour le contrôle étalon). Inspecte l’épaule en plongée, le genou de profil et la taille de face et de dos. Teste chaque vêtement seul et la tenue complète. Vérifie le col, la peau prévue aux extrémités, le caleçon, les raccords et la lisibilité de l’atlas à distance de jeu.
6. Publie sur la place privée `010` après validation. Note la version et les poses réellement vérifiées.

### Demande type à une IA

> Lis ce guide. Utilise le mannequin et le Blender de la tenue étalon. Crée le vêtement demandé en 256 × 256, conserve l’échelle et les noms du rig, exporte les pièces équipables. Vérifie les raccords et le clipping sur le joueur dans Studio.
