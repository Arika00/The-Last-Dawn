# Eau : ondes, normales, réfraction, réflexions et caustiques

## 1. Vue d'ensemble du système Bliss

L'eau de Bliss n'est pas obtenue par une simple couleur bleue et un reflet générique. Plusieurs fonctions et passes travaillent ensemble :
- génération d'une hauteur de vague procédurale ;
- calcul d'une normale à partir de cette hauteur ;
- animation du champ de bruit ;
- calcul de caustiques ;
- réfraction de la scène ;
- réflexions, dont un chemin screen-space ;
- traitement spécifique de la fenêtre de Snell.

Les principaux fichiers étudiés sont `shaders/lib/waterBump.glsl`, `shaders/lib/specular.glsl`, `shaders/dimensions/composite3.fsh` et `shaders/lib/settings.glsl`.

## 2. La hauteur de vague

Dans `waterBump.glsl`, `getWaterHeightmap` mélange plusieurs motifs de bruit orientés différemment. Le code utilise une matrice de rotation et plusieurs échelles de vague, ce qui évite que la surface ne ressemble à un unique motif répétitif.

La hauteur varie dans le temps avec `frameTimeCounter` et `WATER_WAVE_SPEED`. La configuration règle cette vitesse à 1.0.

Le champ est réutilisé pour évaluer la normale de surface. Le shader échantillonne la hauteur au point, puis à deux positions voisines. Les différences de hauteur fournissent une approximation de la pente dans les deux axes.

## 3. Normales animées

Une normale indique l'orientation locale de la surface. Elle influence la manière dont la lumière se réfléchit et la façon dont la réfraction dévie l'image vue sous l'eau.

La fonction `getWaveNormal` calcule plusieurs hauteurs très proches et reconstruit un vecteur normalisé depuis leurs différences. Le pas d'échantillonnage augmente avec la distance à la caméra, afin de réduire le bruit de détails minuscules au loin.

C'est un compromis niveau de détail :
- près de la caméra : normales plus détaillées ;
- loin : normales plus lisses, pour éviter du scintillement et des variations trop fines.

## 4. Caustiques

La fonction `waterCaustics` calcule un motif lumineux à partir de plusieurs échantillons de bruit animés et tournés. Elle combine trois échelles et transforme le résultat avec une exponentielle.

Les caustiques représentent les motifs de lumière concentrés que l'on peut voir sur un fond sous l'eau, au passage des rayons à travers une surface agitée.

Dans le shader, elles sont une construction procédurale basée sur le bruit et la direction du soleil. Il ne s'agit pas d'une simulation optique complète avec une géométrie de vague physique à haute précision.

## 5. Réfraction et réflexions

Dans le preset :
- `Refraction` est défini ;
- `WATER_REFLECTIONS` est défini ;
- `SNELLS_WINDOW` est défini ;
- `SSR_STEPS` vaut 30 ;
- `rayMarchSampleCount` vaut 2.

Le chemin de réflexions screen-space reconstruit une intersection à partir des informations de l'image déjà rendue. Cette méthode permet de réfléchir certains éléments visibles à l'écran, mais elle ne peut pas renvoyer fidèlement un objet qui n'est pas présent dans l'image source.

C'est pourquoi les réflexions screen-space peuvent présenter des trous ou des coupures aux bords de l'écran, derrière les objets et lorsque la géométrie réfléchie n'est pas disponible dans les buffers.

La réfraction déforme l'image de fond à partir des normales et de la direction de vue. La fenêtre de Snell est un chemin spécifique du comportement optique lorsque le joueur regarde depuis ou sous l'eau.

## 6. Attention : les flaques ne sont pas actives dans ce preset

La configuration contient un bloc qui définit `Puddles` uniquement lorsque `Specular_Reflections` est activé.

Mais `Specular_Reflections` est commenté dans le fichier de réglages de l'archive. Par conséquent, le bloc conditionnel des flaques ne s'active pas dans ce preset.

Il est important de ne pas confondre :
- les reflets et la réfraction propres au système d'eau ;
- la famille de réflexions spéculaires générales pour les matériaux ;
- l'effet de flaques conditionné par la famille spéculaire.

Le système d'eau peut être actif alors que l'effet de flaques générales est désactivé.

## 7. Adaptation Roblox

L'eau native de Terrain expose des propriétés telles que :
- `WaterColor` ;
- `WaterReflectance` ;
- `WaterTransparency` ;
- `WaterWaveSize` ;
- `WaterWaveSpeed`.

Ces propriétés permettent de personnaliser couleur, transparence, reflet et mouvement. Elles ne fournissent pas directement à Luau les calculs GLSL de caustiques, de réfraction personnalisée et de SSR du shaderpack.

### Exemple de réglage de départ

~~~lua
local terrain = workspace.Terrain

terrain.WaterColor = Color3.fromRGB(38, 53, 58)
terrain.WaterReflectance = 0.25
terrain.WaterTransparency = 0.28
terrain.WaterWaveSize = 0.18
terrain.WaterWaveSpeed = 12
~~~

Ce sont des valeurs de test pour une eau sombre et assez calme. Le rendu peut changer avec la qualité graphique, le type d'eau et la scène environnante.

## 8. Caustiques stylisées pour LastDawn

Pour des caustiques plus contrôlées :
- créer un motif de caustiques en texture tileable ;
- projeter une texture animée sur les surfaces sous l'eau ;
- limiter sa visibilité à la zone réellement immergée ;
- réduire le contraste et la saturation du motif ;
- synchroniser sa direction et sa vitesse avec le profil de vague ;
- arrêter ou réduire l'effet lorsque la profondeur ou l'opacité de l'eau l'empêche visuellement.

Cette méthode est une imitation en texture/projection, pas une simulation volumétrique de la lumière.

## 9. Direction artistique

Pour LastDawn :
- eaux de canaux et douves plutôt sombres, avec une lecture de surface ;
- reflets modérés pour garder les berges et murs lisibles ;
- animation lente, pas de vagues océaniques exagérées dans les canaux ;
- caustiques réservées aux zones peu profondes où elles ont un sens ;
- éviter le bleu saturé uniforme qui contredirait les matériaux anciens.

## 10. Fichiers source Bliss

- `shaders/lib/waterBump.glsl` — `getWaterHeightmap`, `getWaveNormal`, `waterCaustics`.
- `shaders/lib/settings.glsl` — options Refraction, WATER_REFLECTIONS, SSR_STEPS, SNELLS_WINDOW, Specular_Reflections.
- `shaders/lib/specular.glsl` — calculs de réflexions.
- `shaders/dimensions/composite3.fsh` — composition de l'eau et des contributions dépendantes de la profondeur.

## 11. Documentation Roblox

- [Terrain API](https://create.roblox.com/docs/reference/engine/classes/Terrain)
- [Terrain environment](https://create.roblox.com/docs/parts/terrain)

## 12. Pages liées

- [Météo](../01-Meteo/README.md)
- [Matériaux](../10-Materiaux/README.md)
- [Pipeline et performance](../11-Pipeline-et-Performance/README.md)
