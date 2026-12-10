# LPV : Light Propagation Volumes et éclairage indirect

## 1. Le principe d'un LPV

Un Light Propagation Volume est une représentation spatiale discrétisée qui sert à propager une approximation de la lumière indirecte. Au lieu de calculer uniquement la lumière directe d'une lampe vers une surface, le système stocke des informations lumineuses dans un volume, puis les réutilise pour estimer l'éclairage reçu après propagation.

Dans Bliss, les fichiers dont les noms indiquent le système LPV comprennent `lpv_common.glsl`, `lpv_render.glsl`, `diffuse_lighting.glsl` et les passes de calcul associées.

Le système est lié à des images/volumes GPU personnalisés et à des extensions de rendu spécifiques. Il ne se transpose pas directement dans une architecture Roblox Luau.

## 2. Pourquoi cette technique est intéressante

Une lumière locale traditionnelle éclaire principalement les surfaces qui se trouvent dans sa portée et son cône/sa sphère d'influence. Une approximation de GI peut apporter une contribution supplémentaire :
- une torche peut donner une coloration au mur proche ;
- une source lumineuse peut influencer les surfaces voisines ;
- la lumière peut sembler rebondir dans une pièce ;
- le volume d'air peut être éclairé par des sources locales si une passe dédiée utilise ces données.

Ce sont des approximations de la propagation. Le résultat dépend de la résolution du volume, de la fréquence de mise à jour et de la manière dont les données sont filtrées.

## 3. État de LPV dans l'archive fournie

Les réglages montrent :
- `LPV_ENABLED` est commenté ;
- `LPV_VL_FOG_ILLUMINATION` est commenté ;
- les paramètres de taille/saturation et certaines options LPV sont présents dans le fichier ;
- `LPV_ENTITY_LIGHTS` et `LPV_REDSTONE_LIGHTS` sont déclarés dans la section de paramètres, mais l'activation du système dépend également de `LPV_ENABLED` et des capacités requises.

Le bloc de brouillard LPV est explicitement conditionné par `LPV_VL_FOG_ILLUMINATION`. Dans le preset étudié, cette option n'est pas activée. Il ne faut donc pas présenter l'illumination LPV du brouillard comme une fonction active dans le rendu observé.

La présence de fichiers et paramètres LPV indique que le shaderpack possède ce système ou des chemins optionnels associés ; elle ne prouve pas qu'ils sont actifs à l'écran dans cette configuration.

## 4. LPV et rayons lumineux locaux : lien et distinction

Le code `LPV_FOG_ILLUMINATION` de `composite2.fsh` utilise une position dans le volume LPV, échantillonne les données LPV, reconstruit une contribution de lumière de bloc et en déduit une contribution de brouillard.

C'est la partie qui pourrait donner une brume colorée autour des lumières locales. Mais ce chemin est derrière l'option `LPV_VL_FOG_ILLUMINATION`.

Le brouillard solaire ray-marché décrit dans [Volumetric Lighting](../03-Volumetric-Lighting/README.md) reste une fonction indépendante. Le fait que la lumière locale LPV soit désactivée ne signifie pas que tout le brouillard volumétrique est désactivé.

## 5. Adaptation Roblox sans LPV personnalisé

Roblox ne donne pas une API Luau qui expose le même volume de propagation de lumière indirecte que le LPV du shaderpack.

Pour obtenir un résultat approchant, il faut combiner :
1. lumière locale réelle autour des sources importantes ;
2. éclairage ambiant modéré pour éviter des intérieurs entièrement noirs ;
3. petites contributions colorées localisées sur les surfaces proches ;
4. décor emissif pour les flammes, braises et runes ;
5. lumière volumétrique simulée séparément avec Beam ou MeshPart si nécessaire.

Ce n'est pas de la GI physique : c'est une composition d'éclairage et d'éléments artistiques.

### Exemple Luau : lumière locale contrôlée

~~~lua
local function ConfigureTorchLight(light: PointLight, color: Color3, brightness: number)
    light.Color = color
    light.Brightness = brightness
    light.Range = 14
    light.Shadows = true
    light.Enabled = true
end
~~~

Le nombre de lumières qui projettent des ombres doit être limité. Pour des torches très nombreuses dans les rues, seules les sources visuellement prioritaires devraient recevoir les réglages les plus coûteux.

## 6. Stratégie pour les intérieurs LastDawn

Dans une taverne ou une forge, la lumière doit être lisible sans transformer chaque pièce en scène uniforme :
- torche principale : lumière chaude et ombre réelle si elle apporte un bénéfice visible ;
- braises : élément emissif et petite lumière proche ;
- mur proche : variation de couleur contrôlée si la scène en a besoin ;
- fond de pièce : éclairage ambiant discret pour conserver la lecture des assets.

Cette approche permet d'obtenir une sensation de rebond lumineux sans inventer une fausse GI complète.

## 7. Sources Bliss

- `shaders/lib/settings.glsl` — `LPV_ENABLED`, `LPV_VL_FOG_ILLUMINATION`, paramètres LPV.
- `shaders/lib/lpv_common.glsl` — fonctions et coordonnées communes au volume.
- `shaders/lib/lpv_render.glsl` — échantillonnage/rendu LPV.
- `shaders/lib/diffuse_lighting.glsl` — intégration de l'éclairage diffus indirect.
- `shaders/dimensions/composite2.fsh` — chemin optionnel d'illumination du brouillard par LPV.

## 8. Pages liées

- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [GTAO](occlusion-ambiante-gtao.md)
- [Ombres](../05-Ombres/README.md)
- [Matériaux](../10-Materiaux/README.md)
