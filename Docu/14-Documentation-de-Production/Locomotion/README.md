# Locomotion de The Last Dawn

**Statut au 11 décembre 2026** · Audit, plan et premier prototype testé dans Roblox Studio.

## Pas de garde (clic droit) — version 9.2, place `010`

Statut au 24 décembre 2026 : avance, recul, pas chassés et déroulé du pied validés en jeu par Fafa. Le code des appuis est dans [`scripts/AppuisV8.lua`](scripts/AppuisV8.lua), copie de `ReplicatedStorage.Combat.Locomotion.AppuisV8`.

| Direction | Vitesse | Cadence |
| --- | --- | --- |
| Côtés | 3,4 studs/s | 3,5 pas/s |
| Avant | 3,4 studs/s | 3,1 pas/s |
| Arrière | 3,1 studs/s | 2,8 pas/s |

Mesures à l'épée d'armes, sur sol plat. La rapière est plus lente (facteur 0,75).

Règles du module :

- Un pied posé ne bouge plus. Un seul pied quitte le sol à la fois.
- En pas chassé, l'écart entre les pieds varie de 0,71 à 2,71 studs.
- Après un changement de sens, le premier pas est plus court et part de la jambe restée en arrière.
- Au-delà de 8 studs/s (esquive en garde), les pieds accompagnent le corps, puis les pas reprennent sous 6 studs/s. Ce mode corrige les jambes étirées à l'horizontale.
- Le pied déroule : talon puis pointe en avançant, pointe d'abord en reculant, léger appui sur le bord de côté. Le bassin s'enfonce brièvement à chaque réception, davantage avec une arme lourde.
- À l'arrêt, les pieds se rassemblent dans la posture de l'arme tenue.

Changements associés dans les autres scripts, non copiés ici :

- `CombatData` : `D.GUARD_FRONT = 0.65`, vitesse d'avance en garde (1 = ancienne vitesse).
- `CombatClient` : le calcul de la vitesse de garde lit `GUARD_FRONT`.
- `Locomotion` : la garde reste active quand la vitesse passe par zéro pendant un changement de sens, et la posture de repos de chaque arme est mémorisée.

Sauvegardes dans la place : `ServerStorage.Sauvegardes`, dossiers `avant_lateraux_V83`, `avant_lateraux_V84`, `avant_avance_recul_V85` et `avant_deroule_V86`.

Neuf armes testées en jeu sur sol plat, dans les quatre directions : rapière, lance, hache, dague, marteau, bâton, arc, grande épée et épée d'armes. L'arc et le bâton n'ont pas de pose de jambes propre : le module tient leur posture de garde, même à l'arrêt (`mc.hold8` dans `Locomotion`).

Pentes et escaliers (testés à l'épée d'armes, à la rapière et au marteau, pente de 20° et marches de 0,5 stud) :

- Le pied s'incline selon le sol, jusqu'à environ 44° de pente.
- Sur des marches, le point d'appui est décalé si un coin de semelle entrerait dans la marche. Le pied en l'air est relevé au-dessus des bords.
- Le bassin descend quand un pied est, ou va se poser, plus bas que l'autre. Il amortit aussi les à-coups de hauteur de la capsule.

Arrêt en plein escalier, avec ou sans garde (`stairs` et `M.perch`) :

- Avec au moins deux marches autour du personnage, un pied va sur la marche du haut et l'autre sur celle du bas. Une pente, une marche isolée ou une rampe invisible ne déclenche rien.
- Le pied déjà devant prend la marche du haut. En garde, le choix suit la posture de l'arme.
- `CombatClient` n'est pas modifié. `Locomotion.footLock` appelle `M.perch`, et `HachesX` laisse alors les jambes et le bassin à ce module.

Les autres joueurs et les PNJ passent par le même calcul. Vérifié avec un double piloté par le serveur, pas encore avec deux vrais joueurs.

Marche et course sans garde (`M.terrain`) :

- Les captures existantes sont conservées. Chaque pied est porté par le sol qu'il survole et s'incline sur la pente quand il porte le poids.
- Le module ne s'active que près d'un relief. Sur le plat, rien ne change.
- Dans `Locomotion`, la capture de montée des marches (`mc.sw`) n'est plus jouée, et le soulèvement de sécurité des pieds (`lo.mcLift`) est suspendu pendant que le module travaille.
- Pour comparer avec l'ancien comportement : attribut `Terrain8 = false` sur `ReplicatedStorage.Combat.Locomotion`.

L'accroupi suit aussi les pentes et les escaliers. Un seul module tient les jambes à chaque image : `M.perch` à l'arrêt sur des marches, `M.terrain` en mouvement sans garde.

Reste à faire : essai sur les vrais escaliers et reliefs de la ville. Le goupillon n'a pas encore de garde ni de coups ; reporté.

## Prototype livré dans Studio

- `ReplicatedStorage.Combat.Trajectory` calcule trois positions et vitesses horizontales à +0,15, +0,30 et +0,60 s. La prédiction est rafraîchie à 30 Hz et part de la position et de la vitesse mesurées. Le modèle estime le plafond d’allure à partir de la vitesse configurée par CombatClient et de l’intensité courante. Sur la trajectoire de locomotion libre, la rotation prévue intervient dans la mise en vitesse. Pendant un pivot animé, la prévision suit la courbe de déplacement de la capture jusqu’à la fin du clip.
- `ReplicatedStorage.Combat.Locomotion` applique ce même modèle au lissage de la commande. Les taux de départ et de freinage sont distincts et les inversions franches commencent par une phase de freinage quand la locomotion libre pilote le mouvement. Les réglages de poids, d’allure et de contrôle en l’air restent les entrées du modèle.
- Pour afficher les trois points dans un test solo, ajouter ou mettre à `true` l’attribut booléen `DH_TrajectoryDebug` sur Workspace. Le script `TrajectoryStudioDebug` affiche les repères uniquement dans Studio.
- **Vérifié en Play solo sur sol plat avec commandes automatisées.** Au départ en marche, environ 2,1 studs/s après 0,10 s, puis 6,0 studs/s à 0,65 s. Après relâchement, environ 1,5 stud/s à +0,10 s et 0,08 stud/s à +0,30 s. La vitesse mesurée revient à zéro. Un essai distinct déclenche le demi-tour animé en pleine marche et affiche les points pendant le pivot. Les contrôles du module couvrent accélération, freinage, inversion, 30/120 Hz, horizons, arrêt, rotation et interpolation de la capture.
- **Périmètre de la vérification.** La prédiction extrapole la commande courante. La projection des obstacles et du sol est décrite ci-dessous. Une première rampe a été testée. La réplication en multijoueur reste à valider.

## Pose History et sélection d’image pour la marche

Le module `ReplicatedStorage.Combat.LocomotionMatching` conserve jusqu’à huit échantillons des rotations de hanche, genou et cheville ainsi que de la rotation et de la position locale du bassin. L’échantillonnage se fait à intervalle minimal d’un trentième de seconde, après les couches mocap et avant l’IK. L’historique repart de zéro après un déplacement discontinu, une pause d’échantillonnage ou une sortie du contexte de marche libre.

À l’entrée d’un départ ou d’un arrêt au sol, la trajectoire détermine si la recherche est pertinente. Le score compare la pose et son évolution aux huit premières images du clip correspondant. Pour le départ, il compare aussi les distances cumulées de la capture aux positions prédites. La capture actuelle d’arrêt ne fournit pas de courbe de déplacement. Sa sélection repose donc sur la pose et la continuité, avec la vitesse future comme condition. Le lecteur existant reprend à l’image sélectionnée en conservant ses fondus. Le choix par image reste local au joueur. Les autres personnages utilisent leurs transitions existantes.

En Play solo, deux départs ont sélectionné l’image 4. Les deux arrêts ont sélectionné les images 0 et 4. Des assertions supplémentaires couvrent la capacité du tampon, sa remise à zéro après déplacement discontinu et la sélection d’image sur une pose connue. Avec le vrai raccourci de sprint sur sol plat, le personnage a atteint 19,5 studs/s et s’est immobilisé au relâchement. L’attribut de debug `DH_Match` sur le personnage indique le clip et l’image d’entrée lorsque `DH_TrajectoryDebug` est actif.

Le départ et l’arrêt utilisent une recherche d’image dans leur clip. La marche avant et arrière bénéficient aussi d’un recalage de cycle décrit ci-dessous. La recherche libre entre clips, les variantes de sprint ou de strafe et la validation multijoueur restent à traiter.

## Géométrie du terrain et continuité de la trajectoire

`TrajectoryGeometry` projette les points sur les surfaces praticables et limite la trajectoire à l’approche d’un obstacle solide. Les points bloqués ont une vitesse prédite nulle. Il s’agit d’une projection locale prudente, tandis que Roblox résout le déplacement et les collisions réels. Elle ne modélise pas encore le glissement futur le long d’un mur ni la sortie d’une impulsion après son horizon de fin. Les pivots suivent la capture. Les autres impulsions, dont le freinage glissé, emploient l’intégrale du même profil de vitesse que le contrôleur.

Les boucles de marche avant et arrière complètent l’index (37 et 29 images). À 10 Hz, le système peut corriger la phase locale de 0,5 image au maximum, dans une fenêtre de trois images de part et d’autre de la phase courante. Il écarte la correction si la trajectoire prévoit un blocage, un freinage ou un changement marqué de direction. La transition entre marche avant et arrière conserve les fondus du jeu.

En Play solo, une rampe de 15° et un mur ont été créés uniquement dans la session de test. L’indicateur à 0,60 s anticipait environ 0,95 stud de montée au milieu de la rampe et s’arrêtait à X ≈ 15,16 devant la face du mur à X = 15,5. Le même test a mesuré environ 5,8 studs/s sur la pente. Un autre essai a confirmé la présence de la trajectoire pendant un demi-tour en marche. Les assertions couvrent aussi l’intégrale du freinage impulsé et la conservation de la phase en cas de blocage. Validation à deux clients, essais sur une plus grande variété de terrains et couverture des nouveaux clips de sprint restent à effectuer.

## Transitions de course et de sprint avec les captures existantes

Les familles de départ et d’arrêt possèdent désormais seize entrées chacune. La recherche compare les huit premières images de la capture originale et celles de sa version miroir, afin de choisir le clip, le pied d’appui et l’image d’entrée. Le miroir est calculé dans le repère du rig et ne nécessite aucun asset importé. La boucle de course à l’épée d’armes rejoint l’index de phase.

Au relâchement à haute vitesse, si la trajectoire montre une baisse franche de vitesse et que le personnage se déplace vers l’avant au sol, le système peut lancer l’arrêt avant d’atteindre la vitesse de marche. Ce freinage adapte une capture existante au bas du corps. Le poids augmente à mesure que le personnage ralentit. Une reprise de commande ou une action impulsée interrompt la transition. Le glissement de demi-tour déjà présent garde son mouvement et sa propre animation, avec prévision active.

En Play solo sur plat, le sprint a atteint 19,5 studs/s. Au relâchement, `brake:stopM:1` s’est déclenché à 16,85 studs/s et le personnage est revenu à zéro. En inversant la commande pendant le sprint, la glissade a été déclenchée et le marqueur à 0,60 s est resté visible. Un contrôle en simulation confirme la sélection d’une pose miroir et les tailles d’index. La marche et le sprint à pied sont utilisables sur le prototype. Une banque de captures dédiées aux départs de sprint, aux virages à 90° et aux déplacements latéraux permettrait d’étendre le choix. La validation à deux clients et l’évaluation visuelle de tous les équipements restent ouvertes.

## Correction de la démarche par défaut

Jusqu’à la version 5, le cycle Catwalk restait la marche jouée par défaut. Les premiers changements concernaient surtout la trajectoire, le freinage et le raccord entre animations. La marche et l’arrêt par défaut chargent désormais les captures Standard Walk déjà adaptées au rig du jeu, depuis `Combat.NeutralWalkClips`. La marche utilise sa foulée de 4,6183 studs par cycle et ses propres mouvements de bras et de bassin. Pour lancer un test de comparaison avec Catwalk, définir l’attribut booléen `DH_CompareCatwalk` sur Workspace avant d’appuyer sur Play.

En Play, le nouveau cycle de 35 images et le nouvel arrêt de 35 images sont chargés. Un essai marche–arrêt atteint 6 studs/s, affiche la trajectoire et revient à zéro. Cette correction remplace la démarche précédente. L’équivalence visuelle avec le sample Epic reste à établir avec une banque de captures adaptée au rig du jeu.

## Étape 1 — Référence de comparaison GASP

Référence de travail retenue : mannequin UEFN du Game Animation Sample, sol plat, locomotion debout et à mains libres. Prendre le mode orienté par le déplacement pour la marche, le sprint et les virages, puis le strafe pour les déplacements latéraux. Dans le sample local 5.9, les bases Sparse dédiées à la marche et au sprint distinguent départs, boucles, arrêts et pivots. Le mode Relaxed/Mover reste une variante à identifier séparément dans l’éditeur pour éviter de mélanger les réglages.

| Séquence à rejouer | Commande de référence | Critère visuel |
| --- | --- | --- |
| Départ, marche, arrêt | Avancer environ 1,45 s, relâcher | Délai du premier appui, posture du bassin en marche, glissement du pied à l’arrêt. |
| Sprint, relâchement | Avancer en sprint environ 3,1 s, relâcher | Montée en vitesse, cadence, distance de freinage et reprise de posture. |
| Virage 90° | Avancer environ 0,7 s, basculer à droite | Décalage entre la nouvelle direction, le transfert d’appui et la rotation du bassin. |
| Demi-tour 180° | Avancer environ 0,8 s, commander l’inverse | Appui de pivot, freinage puis accélération dans le sens opposé. |
| Strafe gauche/droite | Garder le cap et inverser le déplacement latéral | Conservation du cap, écart des pieds et changement de côté sans saut de pose. |

The Last Dawn V6 a été enregistré en Play, sur une aire plate et avec une caméra de trois quarts. La vidéo de référence dure 15 s. Le déplacement latéral utilise la garde comme situation comparable au strafe. Ce test n’altère pas la place enregistrée. La halle de test et la caméra sont temporaires.

Sources visuelles : [démo officielle GASP](https://www.youtube.com/watch?v=4ag7fSlEeKA) et [présentation officielle du sample](https://www.youtube.com/watch?v=mhVp_cC9MLc). Ces vidéos montrent le sample publié et ne constituent pas une capture synchronisée de la version 5.9. Le dossier local n’inclut pas de vidéo de comparaison de locomotion et Unreal Editor 5.9 n’a pas été détecté. Les mesures de parité avec les mêmes commandes restent donc ouvertes. Point d’arrêt avant toute modification du mouvement.

## Étape 2 — Aperçu des allures sur le R15

La marche Standard Walk de la V6 a servi de base. Deux prises originales générées avec AutoAnim (assets Roblox 87527345917798 et 103848946180164) ont fourni des cycles de course et de sprint de 20 et 18 poses. Les cycles ont été raccordés et adaptés au R15 personnalisé dans une session de la place `12112026_2`.

Le test sur sol plat a atteint environ 6 studs/s en marche et 19,5 en sprint. La cadence visuelle rapide est plafonnée à 1,95–2,25 cycles/s. Ce plafond peut laisser du glissement aux pieds. La comparaison chiffrée avec GASP reste ouverte.

La version 8 a été sauvegardée sur la place de test `12112026_2`. Les bras des deux cycles ont été corrigés dans `Combat.UnarmedGaits`. Les épaules s’ouvrent de 4°, le balancement suit la jambe opposée et les mains restent dans l’axe des avant-bras. Un contrôle géométrique des poses clés et intermédiaires montre un dégagement latéral minimal d’environ 0,056 stud entre la largeur du torse et les avant-bras ou les mains. Une nouvelle capture de profil en Play est disponible pour validation. La place `010` n’a pas reçu ces modifications.

Le réglage suivant reprend le mouvement des bras de la vidéo de référence fournie par Samy : main avant remontée vers le bas de la poitrine et coude opposé vers l’arrière. La flexion varie de 64° à 94° en course et de 70° à 100° en sprint. Le dégagement minimal mesuré aux poses clés et aux quarts d’interpolation est d’environ 0,045 stud pour les avant-bras et les mains sur le rig de base. Le test Play a été filmé de profil. Validation visuelle de l’étape 2 en attente.

## Décision de conception

Le premier prototype vise un personnage à pied qui répond dès la commande, pose ses appuis au freinage et tourne de façon lisible. Garder le contrôleur actuel et ses poses pendant le premier essai permet de mesurer le gain de la trajectoire prédite et des transitions sans changer simultanément la physique, le combat et le rig. L'objectif suivant est un véritable Motion Matching, qui choisit un **clip et une image d'entrée** à partir de la trajectoire et de la pose actuelle.

## Ce que montre le sample Epic

L’audit croise l’article fourni et le dossier GameAnimationSample décompressé. Le fichier `GameAnimationSample.uproject` indique Unreal **5.9** et active notamment PoseSearch, Chooser, AnimationWarping et Mover. L’inventaire de Content et Config compte 3 891 fichiers `.uasset` et cinq cartes `.umap`. L’examen des symboles dans les fichiers binaires confirme les deux variantes ci-dessous. Les graphes visuels et les réglages exacts des bases restent à inspecter dans Unreal Editor 5.9, dont aucune installation n’a été identifiée sur le poste lors de l’audit. Le sample a été étudié sans exécution.

| Partie | Éléments identifiés et fonctionnement |
| --- | --- |
| Déplacement CMC | `Content/Blueprints/SandboxCharacter_CMC.uasset` contient des références à `CalculateMaxAcceleration`, `CalculateBrakingDeceleration` et `CalculateBrakingFriction`. L’AnimBP `SandboxCharacter_CMC_ABP` référence `PoseSearchGenerateTransformTrajectory`. |
| Déplacement Mover | `SandboxCharacter_Mover` et `SandboxCharacter_Mover_ABP` sont présents. L’AnimBP référence `PoseSearchGenerateTransformTrajectoryWithPredictor` et le Chooser Relaxed. Les deux variantes figurent dans `GM_Sandbox`. |
| Trajectoire et Pose History | Les deux AnimBP référencent le collecteur Pose History et le nœud Motion Matching. L’article décrit une requête qui combine la trajectoire et un cache de poses échantillonnées sur des os choisis. |
| Choix de pose | Le Chooser filtre les bases selon le contexte. Pose Search compare ensuite les images indexées suivant le schéma. Les réglages de blend, interruptions et préférence pour la pose en cours limitent les coupures et permettent de réagir rapidement aux changements d’état. |
| Variété et appuis | `Content/Characters/UEFN_Mannequin/Animations/MotionMatchingData` contient Choosers, schémas, bases et ensembles de normalisation. Les noms identifient des familles dédiées aux départs, arrêts, pivots, boucles et rotations sur place. L’article détaille le steering, le warping, le décalage visuel de la racine et l’IK. |

L’article utilise les anciens noms `CBP_SandboxCharacter` et `ABP_SandboxCharacter`. Pour retrouver les assets locaux, commencer par les noms CMC et Mover ci-dessus. Dans Unreal Editor, les vérifications restantes seraient de relever les horizons de trajectoire, les os du schéma, les poids, les règles exactes des Choosers et de comparer les variantes via leurs outils de debug. Ces valeurs servent de référence, tandis que le réglage de The Last Dawn doit suivre ses propres vitesses et son rig.

## État actuel dans Roblox Studio

Audit statique en mode édition de la place `12112026_2` (92614806784138). Les points ci-dessous décrivent les scripts de cette place et leur configuration. La vérification du comportement en jeu demeure à faire.

| Élément | Déjà présent et point d’intégration |
| --- | --- |
| Rig | `StarterPlayer.StarterCharacter` personnalisé, Humanoid R15 avec 15 Motor6D dans le modèle enregistré. Les proportions, chaussures et attaches du jeu font partie du contrôle visuel. |
| Mouvement | `StarterPlayer.StarterPlayerScripts.CombatClient` alimente le lissage, écrit `WalkSpeed`, gère orientation libre/garde, sprint, freinages et déclenchements de pivots. `ReplicatedStorage.Combat.Locomotion` lisse l’entrée, adapte l’intensité du stick et possède un repli natif si le lissage échoue. |
| Poses | `Locomotion` utilise `MocapLoco` et les couches procédurales. Marche avant/arrière, départ, arrêt, demi-tour, escaliers, saut et réception sont déjà traités. La phase de marche suit la distance réellement parcourue, et le module applique l’IK des pieds après assemblage des couches. Certaines courses armées disposent de clips dédiés. |
| Combat et réseau | `CombatClient` et `CombatServer` contrôlent ou consomment des impulsions et des états. Les pivots et glissades ont déjà un chemin d’effets `LocoFx`. Endurance, poids, monture et caméra interagissent avec le déplacement. La locomotion de base doit céder pendant les actions qui prennent la main. |

## Faisabilité et réutilisation

| Fonction | Portage Roblox proposé |
| --- | --- |
| Trajectoire | Module Luau prédictif partagé avec le modèle de déplacement. Entrées distinctes pour direction demandée, vitesse mesurée et orientation. Échantillonner position et cap futurs en espace local, par exemple à 0,15 / 0,30 / 0,60 s. Intégrer accélération, freinage et vitesse angulaire avec pas de temps borné. Démarrer avec le sol et limiter les prédictions vers les murs après mesure des écarts. |
| Accélération et décélération | Mesurer le lissage existant et utiliser le même modèle pour prédire. Vitesse cible issue des règles actuelles, freinage distinct de la montée en vitesse et rotation contrôlée. Tester `ControllerManager` / `GroundController` via la Character Controller Library dans une copie si le contrôleur en place limite le résultat. Évaluer collisions, pentes, saut et impulsions avant toute migration. |
| Pivots et rotations | Détecter un changement d’appui en comparant vitesse réelle et direction future au-dessus d’une vitesse minimale. Petits angles traités par rotation progressive, virages serrés par pivots signés et freinage, rotations sur place réservées aux contextes où un cap est demandé à faible vitesse. Une animation commencée peut être interrompue par une action prioritaire ou une nouvelle intention nette. |
| Pose History | Tampon circulaire par personnage suivi, échantillonné initialement à 30 Hz. Conserver positions locales et vitesses de bassin, pieds et éventuellement genoux, phase et état d’appui. Échantillonner la pose de locomotion effectivement mélangée, avant l’IK et les gestes de combat pour la comparer avec les mêmes caractéristiques hors ligne. Réinitialiser sur respawn, téléportation et sortie de monture. |
| Chooser | Filtrage Luau par locomotion au sol/en l’air, allure, mode de rotation et famille de transition. Garde et actions prioritaires entrent dans le filtrage ou prennent la main selon le contexte. |
| Motion Matching | Préindexer les images des clips autorisés hors ligne. Chercher à cadence bornée dans la famille choisie et dès un changement d’intention important. Score pondéré sur la trajectoire, la pose, le pied d’appui et la continuité. Le résultat donne clip, image d’entrée, profil de fondu et phase. Roblox exécute la recherche via Luau. |
| Lecture, rotation visuelle et IK | Réutiliser le lecteur de poses et la couche IK du rig pour le prototype. Les Animation Graphs peuvent servir aux mélanges et états d’une future voie native si le test confirme l’entrée à l’image requise et la cohabitation avec les couches existantes. `AnimationTrack.TimePosition` est locale et requiert un track déjà en lecture. La translation réelle reste pilotée par la simulation, avec animation sur place et cadence alignée sur la distance parcourue. |

**Scripts Epic directement réutilisables dans Roblox : aucun identifié.** Les graphes et bases sont des assets binaires Unreal, les nœuds référencent des API Unreal, et le dossier contient un binaire d’éditeur sans source C++ de projet inventoriée. Réécrire en Luau le principe de `GenerateTrajectory`, `UpdateStates`, `IsStarting`, `IsPivoting`, du Chooser et du score de pose. Réemployer en priorité les modules du jeu `Locomotion` et `MocapLoco`, leurs données de distance et leur gestion des appuis.

**Provenance des clips.** La page publique du sample Fab affiche un champ de licence sans valeur exploitable. Le régime applicable à la copie acquise et à une utilisation Roblox reste à confirmer d’après le reçu, la licence associée et, si nécessaire, les précisions d’Epic. Le plan repose sur les animations du jeu dont les droits sont vérifiés et sur de nouvelles animations originales ou autorisées. Le dépôt GitHub est public. Tout dépôt d’assets sources nécessiterait des droits de redistribution adaptés.

## V10.1 : poids du corps (phase 2)

Module `scripts/CorpsV9.lua`, enfant de `Locomotion`. Purement visuel : il lit la vitesse réelle et ajoute des écarts à la pose.

- Chaîne bassin, puis buste, puis bras et arme, chaque étage avec son ressort. La masse ressentie dépend de l'arme.
- Tassement à l'arrêt, au plus bas entre 50 et 180 ms, puis un seul rebond du buste.
- Une poussée du bassin par pas (environ 0,06 stud) et hanches qui tournent avec la jambe qui avance (±8°), épaules opposées avec un léger retard.
- `GardesAxesR15` appelle `Locomotion.corpsPost` après ses poses : sans cela, elles effaçaient le mouvement du buste et des bras.
- Attribut `Corps9 = false` sur `Locomotion` pour comparer avec l'ancien ressort.

Limites connues : à la dague, le pied s'enfonce d'environ 0,1 stud pendant quelques images à l'arrêt. L'esquive et l'accroupi n'ont pas été retestés après la V10.1.

## V10.3 : course, sprint, départ, freinage et tremblement

Animations faites dans Blender (`Perso/Anim_Locomotion/Locomotion_Phase3_V1.blend`), données et générateurs dans `animations-brouillon/`, version du jeu dans `scripts/CourseV1.lua` (une somme de contrôle par image).

**Intégration dans `Locomotion`**
- Une seule phase de pas pour la marche, la course et le sprint. La foulée grandit avec la vitesse (`COURSE_TOUR`), la cadence passe de 1,35 à 1,86 cycle/s.
- Départ lu selon la distance parcourue, freinage lu selon la vitesse restante, avec une version miroir selon le pied qui arrive.
- Le haut du corps garde la tenue de chaque arme. La dague garde sa propre course.
- Attribut `Course9 = false` sur `Locomotion` pour comparer avec l'ancienne course.

**Tremblement du personnage : trois causes corrigées**

| Cause | Correction | Mesure |
| --- | --- | --- |
| `ThirdPersonCamera` : filtre réglé sur la durée de l'image, alors que la physique avance par pas fixes | Suivi basé sur la vitesse (attribut `SuiviStable`) | sprint 5,2 -> 0,5 px, marche 1,0 -> 0,15 px |
| `CorpsSquelette` : corps visible ancré et replacé à la main | Corps soudé à la HumanoidRootPart, comme à cheval (attribut `CorpsSoude` sur ReplicatedStorage) | déduit du code, non mesurable depuis un script |
| `CombatClient` : jambes de la posture de repos mélangées depuis l'identité | Le poids monte depuis la pose en cours | saut de genou 80° -> 28° au plus, 9 armes |

Reste : quelques à-coups de genou (47° au plus) en sprint dans un escalier.

## Plan d’action

1. **Établir la référence.** Capturer une marche, une course, un sprint, un arrêt au relâchement, les virages à 45°/90°/180°, la garde, un saut et une réception. Mesurer délai entrée → changement de vitesse, distance d’arrêt, délai de rotation, glissement du pied planté et fréquence de changement de clip. Relever les limites actuelles d’endurance et de poids. Faire ces essais sur plat, pente, escaliers et contre un obstacle.
2. **Brancher l’observation sur le système actuel.** Séparer commande brute, déplacement physique et intention d’animation à partir des entrées déjà traitées par `CombatClient` et `Locomotion`. Visualiser trajectoire et cap, comparer chaque point prédit à la position réellement atteinte, puis affiner accélération, freinage et rotations. Conserver une bascule locale pour comparer avec l’état actuel.
3. **Prototyper les transitions au sol.** Sur le rig existant, choisir par contexte départ, boucle, arrêt et pivot. Synchroniser les poses avec la vitesse et les appuis. Réutiliser l’IK et les clips présents. Tester les reprises de commande pendant un arrêt ou un pivot et les transitions rapides près d’un mur. Cette étape valide la sensation et fournit une référence pour la recherche de poses.
4. **Préparer et essayer le Motion Matching.** Générer les caractéristiques de chaque clip hors ligne avec le même repère, les mêmes horizons et les mêmes articulations que la requête Luau. Extraire ou annoter la trajectoire avant de retirer le déplacement des clips. Exclure les fins sans horizon valide, sauf boucles refermées ou arrêts correctement annotés. Normaliser les familles de caractéristiques et favoriser la poursuite du clip actuel si l’amélioration est faible. Démarrer par une recherche linéaire sur le sous-ensemble actif à 10–15 Hz, puis profiler avant de complexifier l’index. Afficher score, clip, image, phase et raison du changement. Comparer les résultats au prototype de l’étape 3.
5. **Valider l’intégration multijoueur.** Le joueur local calcule les poses sans attente réseau. Tester le chemin existant et, si nécessaire, synchroniser un événement de transition avec clip, instant et phase de départ, à fréquence bornée. Éviter la diffusion des poses ou de la trajectoire à chaque image. La simulation et les règles de combat restent indépendantes du choix du clip. Vérifier les vues locale et distante avec deux clients, puis à plusieurs fréquences d’images et sur un appareil modeste. Contrôler sprint/endurance, poids, garde, attaque, esquive, équipement, mort/respawn, monture et couverture clavier/manette/tactile.

La première livraison vise la locomotion libre à pied. La garde et les actions actuelles restent dans la matrice de compatibilité. Des clips supplémentaires de garde, les transitions complexes et le choix d’un éventuel nouveau contrôleur viennent après la comparaison des prototypes.

## Animations à prévoir

| Priorité | Clips |
| --- | --- |
| Réutiliser pour le prototype | Idle, marche avant/arrière, départ et arrêt de marche, demi-tours existants, course existante, saut et réception. Vérifier chaque clip sur le rig et avec les vêtements utilisés en jeu. |
| Produire si l’audit visuel confirme le manque | Départ et freinage de course/sprint, variantes pied gauche/droit, pivots de course à 90° et 180° avec reprise d’appui. Vérifier la couverture de `turnrun` avant d’en refaire. Miroir acceptable pour un mouvement symétrique sans arme après vérification. |
| Étendre après validation | Départs et arrêts latéraux, déplacements de garde gauche/droite et diagonaux, rotations sur place 90°/180°, ainsi que les réceptions plus lourdes si le jeu distingue ces cas. |

Chaque nouveau clip documente son rig, son origine, sa durée, l’allure, le cap, les contacts de pieds, la vitesse naturelle et la trajectoire de référence. Un rig R15 personnalisé justifie une passe d’adaptation avec la morphologie et les vêtements du jeu.

## Références

- [Epic Games · Game Animation Sample](https://dev.epicgames.com/documentation/unreal-engine/game-animation-sample-project-in-unreal-engine)
- [Fab · Fiche du sample](https://www.fab.com/listings/880e319a-a59e-4ed2-b268-b32dac7fa016) et [conditions standard Fab](https://www.fab.com/eula?lang=fr)
- [Roblox · Character Controller Library](https://create.roblox.com/docs/characters/character-controller-library/quick-start) et [GroundController](https://create.roblox.com/docs/reference/engine/classes/GroundController)
- [Roblox · Animation Graph Editor](https://create.roblox.com/docs/animation/graph-editor), [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator) et [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)
