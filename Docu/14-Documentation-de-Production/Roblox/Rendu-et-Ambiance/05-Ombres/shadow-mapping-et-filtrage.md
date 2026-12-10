# Shadow mapping, projection et filtrage des ombres

## 1. Rôle des ombres dans Bliss

Les ombres ne servent pas uniquement à dessiner une silhouette sombre sur le sol. Elles fournissent une information d'occlusion qui peut être réutilisée par d'autres systèmes : éclairage de la scène, brouillard volumétrique, lumière des nuages et composition générale.

Dans l'archive Bliss, les principaux fichiers liés sont :
- `shaders/lib/Shadow_Params.glsl` : transformation et distorsion de la projection ;
- `shaders/lib/Shadows.glsl` : fonctions de lecture et filtrage des ombres ;
- `shaders/world0/shadow.vsh` : géométrie envoyée dans la passe d'ombre ;
- `shaders/dimensions/composite1.fsh` et les autres passes de composition qui utilisent l'information d'ombre.

## 2. Principe du shadow mapping

Un shadow map est une image de profondeur rendue depuis le point de vue de la source lumineuse. Lorsqu'un pixel de la caméra doit être éclairé, le moteur ou le shader transforme sa position dans l'espace de la lumière et compare sa profondeur à celle enregistrée dans la shadow map.

- Si la position du pixel est plus proche de la lumière que la profondeur enregistrée, elle est vraisemblablement éclairée.
- Si un objet a déjà enregistré une profondeur plus proche, le pixel est occulté.
- Si les deux profondeurs sont proches, le résultat dépend du biais et du filtrage.

C'est une approximation : la résolution de la shadow map est finie, sa projection couvre une zone limitée et les comparaisons de profondeur peuvent produire des artefacts.

## 3. Distorsion de la projection dans Bliss

Le fichier `Shadow_Params.glsl` applique une transformation logarithmique aux coordonnées XY de la projection de l'ombre. L'objectif est de distribuer les ressources de la map de manière non uniforme, en donnant une précision relative différente selon l'éloignement du centre.

La fonction `BiasShadowProjection` modifie les coordonnées projetées avec un terme de la forme logarithmique :

    distortFactor = log(length(projectedXY) * b + a) * k
    projectedXY = projectedXY / distortFactor

La fonction `calcDistort` calcule le facteur associé pour d'autres usages.

Il ne faut pas confondre cette distorsion avec une augmentation de la résolution totale. Elle modifie la manière dont la projection répartit l'espace dans la shadow map. Elle peut améliorer la précision perçue près de la zone importante pour la caméra, au prix d'une répartition non uniforme.

## 4. Filtrage des ombres dans la configuration

Dans `settings.glsl`, les réglages suivants sont présents :

| Réglage | État / valeur |
|---|---|
| `BASIC_SHADOW_FILTER` | défini |
| `SHADOW_FILTER_SAMPLE_COUNT` | 13 |
| `Stochastic_Transparent_Shadows` | défini |
| `Glass_Tint` | défini |
| `TRANSLUCENT_COLORED_SHADOWS` | commenté |

Le filtrage échantillonne autour de la position de comparaison pour adoucir les transitions. Treize échantillons sont déclarés dans ce preset. Cela ne signifie pas que chaque ombre est floue par défaut : le filtre, la projection, les biais et les conditions de rendu déterminent ensemble le résultat.

Le mode stochastic transparent shadows permet de traiter certaines ombres issues de surfaces transparentes de manière probabiliste/échantillonnée. Le réglage Glass_Tint est présent. En revanche, la macro TRANSLUCENT_COLORED_SHADOWS est commentée : il ne faut pas affirmer que les ombres colorées translucides générales sont actives dans cette configuration.

## 5. Biais et artefacts

Le shadow acne apparaît lorsqu'une surface se compare à une profondeur trop proche de sa propre profondeur. Le shader peut alors se considérer comme occulté par elle-même.

Le Peter-panning apparaît lorsqu'un biais trop important éloigne visuellement l'ombre du contact avec l'objet.

Le réglage doit donc trouver un compromis :
- biais trop faible : artefacts de comparaison sur les surfaces ;
- biais trop fort : ombres qui se détachent ;
- filtrage trop faible : bords durs ou bruités ;
- filtrage trop fort : contours trop mous et pertes de détails.

Le filtrage ne remplace pas un bon biais ni une projection correcte.

## 6. Pourquoi le brouillard a besoin des ombres

Le brouillard volumétrique peut utiliser la shadow map à chaque échantillon de volume. Cela permet de rendre l'air lumineux dans les zones exposées, mais plus sombre derrière un mur ou un toit.

Sans cette information, la lumière volumétrique ne saurait pas qu'une ouverture est bouchée. On perdrait alors la forme des rayons traversant les fenêtres ou les arbres.

Voir [Volumetric Lighting](../03-Volumetric-Lighting/README.md) pour le détail de cette intégration. Le calcul du brouillard et le système d'ombre restent deux systèmes distincts.

## 7. Adaptation Roblox

Roblox gère ses ombres via les réglages de Lighting et les capacités de rendu de l'appareil. Les propriétés importantes comprennent notamment :
- `GlobalShadows` ;
- `LightingStyle` ;
- `ShadowSoftness` ;
- `PrioritizeLightingQuality`.

Le style Soft correspond à une intention stylisée ; Realistic vise un rendu plus naturel. Le choix doit se faire dans la scène réelle, pas uniquement sur un screenshot de test.

Les lumières locales de type PointLight, SpotLight et SurfaceLight peuvent participer à l'éclairage local, avec les limites de portée et de qualité du moteur. Il ne faut toutefois pas déduire qu'une lumière locale Roblox donne accès au même contrôle de shadow map que le shaderpack Bliss.

### Exemple Luau de base

~~~lua
local Lighting = game:GetService("Lighting")

Lighting.GlobalShadows = true
Lighting.LightingStyle = Enum.LightingStyle.Soft
Lighting.ShadowSoftness = 0.35
Lighting.PrioritizeLightingQuality = true
~~~

Ce réglage est un point de départ. Le bon choix pour LastDawn dépendra du niveau de détail des murs, des arches, des toitures et des ruelles. Il faut comparer Soft et Realistic en conservant la même scène, la même heure et les mêmes matériaux.

## 8. Recommandations pour LastDawn

- Tester les ombres sur les arches et les ruelles étroites : les formes doivent rester lisibles.
- Éviter les ombres totalement floues qui effacent le relief des textures.
- Éviter un contraste extrême où chaque recoin devient noir.
- Faire des tests avec les torches et les lumières intérieures, pas seulement avec le soleil.
- Tester la stabilité des ombres sur les objets animés et sur le feuillage.
- Utiliser un profil de qualité adapté aux appareils mobiles sans se contenter du rendu PC.

## 9. Ce que nous ne pouvons pas déduire de cette archive

Les fichiers consultés ici ne justifient pas de publier un chiffre fixe de résolution de shadow map ou une distance d'ombre universelle. Les paramètres de projection, la résolution réelle et les choix du programme peuvent dépendre du pipeline, du mod loader et de la configuration.

Il vaut mieux conserver les valeurs directement observées et éviter les chiffres inventés.

## 10. Sources Bliss et Roblox

Bliss :
- `shaders/lib/Shadow_Params.glsl`
- `shaders/lib/Shadows.glsl`
- `shaders/lib/settings.glsl`
- `shaders/world0/shadow.vsh`

Roblox :
- [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- [Global lighting](https://create.roblox.com/docs/environment/lighting)
- [Lighting style and quality](https://create.roblox.com/docs/reference/engine/classes/Lighting)

## 11. Pages liées

- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
- [Pipeline et performance](../11-Pipeline-et-Performance/README.md)
