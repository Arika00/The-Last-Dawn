# Post-processing : TAA, bloom, exposition et tone mapping

## 1. Pourquoi le post-processing existe

Les étapes de rendu calculent couleurs, lumières, ombres, matériaux et volumes dans différents buffers. Le post-processing ajuste ensuite l'image finale :
- stabilisation temporelle ;
- éclat des valeurs lumineuses ;
- exposition ;
- conversion vers une gamme d'affichage ;
- profondeur de champ éventuelle ;
- effets de couleur.

Dans Bliss, les réglages se trouvent principalement dans `settings.glsl` et les passes de composition sous `shaders/dimensions/`.

## 2. TAA : Temporal Anti-Aliasing

La macro `TAA` est définie dans le preset analysé. La passe `composite5.fsh` contient la fonction de calcul TAA et les références à l'image précédente.

Le TAA combine les informations de l'image actuelle et de l'historique temporel. Le pipeline applique aussi un léger déplacement temporel de l'échantillonnage de la caméra/rasterisation, puis réutilise les images précédentes pour stabiliser les contours.

Avantages :
- atténuation de l'aliasing sur les diagonales ;
- réduction du scintillement des petits détails ;
- stabilisation des motifs fins dans le temps.

Limites :
- traînées/ghosting derrière les objets en mouvement ;
- instabilité sur les silhouettes très fines ;
- historique incorrect si la caméra ou les objets se déplacent trop vite ;
- perte de netteté si l'accumulation est excessive.

La configuration règle `BLEND_FACTOR` à 0.12. Cette valeur intervient dans le réglage de l'accumulation. `TAA_UPSCALING` est commenté : le TAA est activé, mais la branche d'upscaling temporel n'est pas activée par ce preset.

## 3. Bloom

Le bloom élargit l'apparence des sources très lumineuses vers les pixels adjacents. Il ne doit pas être confondu avec la lumière qui éclaire réellement une surface.

La configuration Bliss contient :
- `BLOOM_STRENGTH = 1.0` ;
- `BLOOM_QUALITY = 0.5` dans `res_params.glsl`.

La résolution du calcul de bloom est donc réduite à la moitié de la résolution de référence indiquée par le fichier. Le bloom peut donner un rendu plus doux aux lumières, aux flammes et aux surfaces très brillantes, mais il réduit le contraste local s'il est trop fort.

Pour LastDawn, il doit rester sélectif : braises, feu, magie et reflets très intenses, plutôt qu'un halo permanent autour de toutes les surfaces claires.

## 4. Exposition automatique

`AUTO_EXPOSURE` est défini. L'exposition est donc ajustée par le pipeline à partir de la luminance de la scène. `Exposure_Speed` vaut 1.0 dans la configuration.

L'exposition automatique aide à gérer les passages entre une zone sombre et une zone éclairée. Mais si l'adaptation est trop rapide, le joueur ressent un changement de luminosité artificiel lorsqu'il franchit une porte ou entre dans une rue.

Dans un jeu, l'exposition doit rester au service de la lisibilité et du gameplay. Une transition trop forte peut masquer des ennemis, des objets ou des éléments importants d'interface.

## 5. Tone mapping : AgX minimal

Le réglage `TONEMAP` pointe sur `ToneMap_AgX_minimal`. Le fichier `color_transforms.glsl` contient plusieurs opérateurs de tone mapping, dont AgX complet, AgX minimal et d'autres variantes.

Le tone mapping convertit des valeurs de lumière internes vers une plage d'affichage. Il contrôle surtout la manière dont les hautes lumières sont comprimées et comment les couleurs réagissent à cette compression.

Ce n'est pas un simple filtre de couleur. Deux tone mappers différents peuvent produire un contraste et des teintes très différents à partir des mêmes données d'éclairage.

Pour LastDawn, un tonemapper doit conserver la hiérarchie des valeurs :
- pierres sombres mais encore lisibles ;
- cuir et tissus avec leurs valeurs distinctes ;
- flammes lumineuses sans devenir une tache blanche ;
- ciel et brouillard qui ne délavent pas les textures.

## 6. Profondeur de champ

Le réglage `DOF_QUALITY` vaut -1. Dans la passe `composite11.fsh`, le chemin de calcul DOF est conditionné par une valeur égale ou supérieure à zéro. Dans cette configuration, la profondeur de champ n'est donc pas active par le chemin standard.

Il existe du code Bokeh et des paramètres DOF, mais leur présence ne signifie pas que l'effet est rendu. C'est un exemple de distinction entre code disponible et fonction activée.

## 7. Dither et stabilité des couleurs

Le dossier contient aussi `color_dither.glsl`, qui propose plusieurs variantes de dithering selon la précision de sortie. Le dithering peut réduire les bandes visibles dans les dégradés lorsque les valeurs sont limitées en précision.

Il faut distinguer :
- le dithering de couleur qui réduit le banding ;
- le bruit temporel utilisé pour stabiliser certains effets ;
- le TAA qui réutilise l'historique.

Ces trois mécanismes peuvent coexister sans être la même opération.

## 8. Équivalents Roblox

Roblox expose des effets de post-processing que l'on peut placer dans Lighting ou sur la caméra selon le type d'effet :
- BloomEffect ;
- ColorCorrectionEffect ;
- DepthOfFieldEffect ;
- SunRaysEffect ;
- ColorGradingEffect.

Roblox ne fournit pas un TAA programmable de la même manière que le code Bliss. Il ne faut donc pas promettre un équivalent exact au système temporal de l'archive.

### Exemple Luau : bloom contrôlé

~~~lua
local Lighting = game:GetService("Lighting")
local bloom = Lighting:FindFirstChildOfClass("BloomEffect")

if not bloom then
    bloom = Instance.new("BloomEffect")
    bloom.Name = "LastDawn_Bloom"
    bloom.Parent = Lighting
end

bloom.Intensity = 0.12
bloom.Size = 18
bloom.Threshold = 1.4
~~~

Ces valeurs sont un point de départ prudent, à tester sur les flammes, les sorts et la lumière extérieure.

## 9. Règles de rendu pour LastDawn

- Ne pas utiliser le bloom pour simuler toutes les lumières.
- Garder les hautes lumières distinctes des pixels de texture.
- Ne pas abaisser l'exposition pour rendre chaque ruelle inquiétante : la lisibilité reste essentielle.
- Comparer les scènes avec la même lumière et les mêmes matériaux avant/après post-processing.
- Tester les effets en mouvement, pas seulement à l'arrêt.
- Surveiller les performances et la lisibilité mobile.

## 10. Fichiers source Bliss

- `shaders/lib/settings.glsl` — TAA, bloom, DOF, tone mapping et exposition.
- `shaders/lib/res_params.glsl` — résolution relative du bloom.
- `shaders/dimensions/composite5.fsh` — calcul TAA et historique.
- `shaders/dimensions/composite11.fsh` — exposition, profondeur de champ conditionnelle et tone mapping.
- `shaders/lib/color_transforms.glsl` — opérateurs AgX et autres tone mappers.
- `shaders/lib/color_dither.glsl` — fonctions de dithering.

## 11. Documentation Roblox

- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- [BloomEffect](https://create.roblox.com/docs/reference/engine/classes/BloomEffect)
- [DepthOfFieldEffect](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect)
- [ColorCorrectionEffect](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect)

## 12. Pages liées

- [Atmosphère et ciel](../04-Atmosphere-et-Ciel/README.md)
- [Occlusion et GI](../07-Occlusion-et-GI/README.md)
- [Pipeline et performance](../11-Pipeline-et-Performance/README.md)
