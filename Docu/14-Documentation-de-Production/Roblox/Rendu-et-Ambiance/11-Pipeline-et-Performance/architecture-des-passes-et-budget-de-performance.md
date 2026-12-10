# Architecture des passes de rendu et budget de performance

## 1. Pourquoi Bliss est plus qu'une collection d'effets

Le shaderpack est structuré en programmes et passes. Une passe prépare une donnée, une autre la lit, une autre ajoute ou compose un effet. Des buffers intermédiaires transportent la profondeur, les couleurs, les normales, l'historique temporel et des résultats spécifiques.

C'est cette architecture qui permet de construire des effets complexes à partir de données réutilisées. Un brouillard volumétrique, par exemple, a besoin d'une profondeur de scène et d'une information d'ombre ; il ne peut pas être simplement posé comme une couleur par-dessus l'écran si l'on veut qu'il respecte correctement les surfaces.

## 2. Étapes importantes identifiées dans l'archive

Les noms et contenus suivants ont été vérifiés dans cette copie :

| Fichier / groupe | Rôle observé |
|---|---|
| `deferred.vsh` / `deferred.fsh` | préparation de données, choix du profil journalier et opérations différées |
| `composite1.fsh` | éclairage, effets indirects, calcul GTAO et traitement de scène |
| `composite2.fsh` | rendu des nuages et du brouillard volumétrique Overworld |
| `composite5.fsh` | temporal anti-aliasing et historique |
| `composite11.fsh` | composition finale, exposition, profondeur de champ conditionnelle et tone mapping |
| `shaders.properties` | configuration des programmes, dépendances et états de rendu |

Cette table est un repère de lecture, pas une reproduction exhaustive de toutes les dépendances ni de chaque variante par dimension.

## 3. Dépendances entre effets

Un effet peut dépendre de données produites ailleurs :

- Volumetric Lighting dépend de la profondeur de la scène, de la direction du soleil, des informations de lumière et du shadow map.
- Les nuages utilisent la direction lumineuse, la profondeur de scène et les paramètres météo.
- GTAO reconstruit des positions depuis la profondeur et utilise les normales.
- L'eau utilise des informations de profondeur, de normales et de scène pour la réfraction et certaines réflexions.
- Le TAA utilise les images précédentes et les offsets de jitter.
- Le tone mapping transforme le résultat lumineux final en valeurs d'affichage.

Modifier un effet isolé peut donc modifier le comportement d'un autre système ou révéler des artefacts dans la composition.

## 4. Réglages représentatifs du coût

Paramètres relevés dans le preset :

| Système | Réglage observé | Conséquence à surveiller |
|---|---|---|
| Brouillard volumétrique | 8 samples | coût dépendant de la résolution et de la longueur du rayon |
| Résolution brouillard | 0.5 | réduit le calcul, nécessite une reconstruction propre |
| Nuages HQ | 15 min / 15 max déclarés | coût du ray marching et des échantillons de lumière |
| GTAO | 2 slices, 3 pas d'horizon | coût par pixel pour l'occlusion ambiante |
| Eau / SSR | 30 étapes déclarées | coût de recherche d'intersection dans l'image |
| TAA | activé | mémoire/historique et reprojection |
| Bloom | résolution 0.5 | compromis qualité/coût |
| Shadow filtering | 13 samples configurés | coût des lectures d'ombre selon la passe |

Ces valeurs sont spécifiques au preset Minecraft. Elles donnent une idée de l'organisation du travail, mais ne sont pas des budgets Roblox directement transposables.

## 5. Coûts invisibles d'un effet volumétrique

Le nombre d'échantillons ne suffit pas à caractériser le coût. Il faut considérer :
- combien de pixels exécutent le calcul ;
- combien d'échantillons sont effectués par pixel ;
- le nombre de lectures de textures par échantillon ;
- le nombre de recherches d'ombre supplémentaires ;
- le coût des fonctions de bruit ;
- le coût du filtre de reconstruction ;
- les résolutions et buffers temporaires ;
- les effets qui se chevauchent sur la même zone de l'écran.

Un brouillard de huit pas exécuté sur une petite zone de l'écran n'a pas le même coût qu'un brouillard de huit pas exécuté sur toute l'image avec plusieurs recherches de bruit et de shadow map.

## 6. Traduction en architecture Roblox

Roblox n'expose pas les mêmes passes GLSL. La stratégie LastDawn doit donc être basée sur des systèmes moteurs, des assets et des effets locaux :

- Lighting et Atmosphere pour l'environnement global ;
- Clouds natifs pour le ciel ;
- SunRaysEffect pour les rayons solaires ;
- PointLight / SpotLight pour l'éclairage local ;
- Beam ou MeshPart uniquement pour des faisceaux visuels localisés ;
- ParticleEmitter pour poussière, pluie, neige ou particules ;
- matériau et géométrie pour le relief visible ;
- LOD, streaming et regroupement pour éviter de rendre tous les détails partout.

La complexité doit se répartir entre plusieurs méthodes simples plutôt que d'essayer de simuler un shader complet à travers une accumulation de milliers d'objets transparents.

## 7. Stratégie de qualité par niveaux

Une proposition de qualité pour LastDawn :

| Niveau | Cible | Effets |
|---|---|---|
| Bas | appareils mobiles modestes | Atmosphere mesurée, Clouds natifs, pas de faisceaux locaux complexes, particules limitées |
| Moyen | appareils mobiles récents | SunRaysEffect discret, lumière locale sur les sources importantes, quelques particules de poussière |
| Haut | PC et appareils puissants | effets locaux supplémentaires, portée visuelle plus large, plus de sources d'ombre si le profil le permet |

Ces niveaux sont une proposition de conception. Ils doivent être validés par profilage réel sur des appareils de référence.

## 8. Méthode de test recommandée

Pour comparer proprement deux versions :
1. construire une scène de test fixe (rue, place, intérieur, forêt, vallée) ;
2. conserver la même heure, la même météo et la même caméra ;
3. activer un seul effet à la fois ;
4. mesurer le temps GPU, le framerate et les pics de frame time ;
5. tester le déplacement de caméra et les changements de météo ;
6. refaire les mesures sur un appareil mobile ;
7. vérifier la lisibilité des textures et des silhouettes avant de garder l'effet.

Ne pas choisir un effet uniquement parce qu'il est spectaculaire dans une capture fixe.

## 9. Objectif de performance LastDawn

La documentation de production existante indique une cible de **60 FPS sur téléphone pour Aldenord**. C'est un objectif de test, pas une garantie sur tous les appareils.

Une ville dense avec beaucoup de maisons, des éclairages locaux, des ombres, des particules et des effets de post-processing doit être profilée en conditions représentatives. La qualité des matériaux et le nombre de polygones ne suffisent pas à eux seuls à prédire la performance.

## 10. Fichiers source Bliss

- `shaders/shaders.properties` — déclaration des passes et de leur configuration.
- `shaders/dimensions/deferred.vsh` / `deferred.fsh` — préparation différée des données.
- `shaders/dimensions/composite1.fsh` — éclairage et AO.
- `shaders/dimensions/composite2.fsh` — nuages et brouillard volumétrique.
- `shaders/dimensions/composite5.fsh` — TAA.
- `shaders/dimensions/composite11.fsh` — composition finale et tone mapping.
- `shaders/lib/res_params.glsl` — résolutions relatives de certains effets.

## 11. Pages liées

- [Météo](../01-Meteo/README.md)
- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [Ombres](../05-Ombres/README.md)
- [Eau](../06-Eau/README.md)
- [Occlusion et GI](../07-Occlusion-et-GI/README.md)
- [Post-processing](../08-Post-Processing/README.md)
