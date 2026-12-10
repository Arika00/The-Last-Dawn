# Matériaux : POM, SSS, spéculaire et transparence

## 1. Les matériaux dans un shaderpack

Un shaderpack peut lire des informations de matériau au-delà de la couleur de base : normales, relief, rugosité, spéculaire, transparence et propriétés de diffusion sous-surface.

Bliss contient des chemins pour plusieurs de ces effets. Leur présence dans le code ne signifie pas qu'ils sont tous activés dans le preset de l'archive fournie.

## 2. Parallax Occlusion Mapping (POM)

Le Parallax Occlusion Mapping décale les coordonnées de texture à partir d'une carte de hauteur et de la direction de vue. Le shader cherche approximativement la profondeur à laquelle le rayon de vue intersecte le relief représenté dans la texture.

L'objectif est de donner l'impression de petites cavités ou de reliefs plus profonds sans ajouter cette géométrie à la scène.

Dans les paramètres :
- `POM_DEPTH` vaut 0.25 ;
- `MAX_ITERATIONS` vaut 35 ;
- `MAX_DIST` vaut 25.0 ;
- mais `#define POM` est commenté.

Dans cette configuration, les valeurs existent, mais le POM n'est pas activé par la macro. Il serait incorrect de dire que le POM est actif dans le rendu observé.

## 3. Subsurface Scattering (SSS)

Le Subsurface Scattering simule le fait que la lumière pénètre légèrement dans un matériau, se diffuse à l'intérieur et ressort à un autre endroit. C'est utile pour des matériaux comme la peau, certaines feuilles, la cire ou des surfaces fines.

Dans les paramètres Bliss :
- `SSS_TYPE` vaut 1 ;
- `Ambient_SSS` est défini ;
- `ambientsss_brightness` vaut 1.0 ;
- plusieurs paramètres d'absorption/densité sont configurés.

Le preset définit également `DENOISE_SSS_AND_SSAO`. Cela indique que la voie de débruitage commune SSS/AO est activée dans les réglages.

Le SSS n'est pas la même chose que la transparence alpha. Il s'agit d'une approximation de la diffusion lumineuse dans le matériau.

## 4. Réflexions spéculaires générales

La macro `Specular_Reflections` est commentée dans le preset étudié. Les fonctions de matériaux spéculaires existent, mais cette option générale n'est pas activée par ce réglage.

Cette distinction est importante pour interpréter le reste des options : le système d'eau possède des toggles distincts et peut être configuré même lorsque la famille générale de réflexions matérielles est désactivée.

## 5. Puddles : activation conditionnelle

Le code définit `Puddles` à l'intérieur d'un bloc `#ifdef Specular_Reflections`. Comme `Specular_Reflections` est commenté, cette macro Puddles n'est pas définie dans le preset.

Donc :
- le code de flaques existe ;
- un paramètre de taille des flaques existe ;
- mais le chemin conditionnel n'est pas activé avec cette configuration.

La météo peut inclure de la pluie sans que cet effet de flaques spéculaires soit automatiquement actif.

## 6. Verre et ombres transparentes

Les réglages `Glass_Tint` et `Stochastic_Transparent_Shadows` sont définis. En revanche, `TRANSLUCENT_COLORED_SHADOWS` est commenté.

Cela indique un traitement des surfaces transparentes et du verre distinct d'un système général d'ombres colorées translucides. Il ne faut pas fusionner ces toggles ou leur attribuer exactement le même comportement.

## 7. Adaptation Roblox

Roblox propose des matériaux intégrés et des workflows de matériaux PBR via SurfaceAppearance et les systèmes de matériaux. Toutefois, il n'expose pas dans Luau un interrupteur pour compiler le même POM ou le même SSS du shaderpack Bliss.

Pour LastDawn :
- utiliser les textures pour porter le relief pixelisé ;
- contrôler la roughness et les normales dans les matériaux PBR lorsqu'elles sont pertinentes ;
- éviter les surfaces uniformément brillantes ;
- réserver les matériaux très spéculaires au métal poli, à certaines pierres mouillées et à l'eau ;
- préserver la lecture des textures vieillies plutôt que d'ajouter un relief parallax partout.

## 8. Pourquoi POM n'est pas forcément le meilleur choix pour LastDawn

La DA utilise des surfaces voxel/pixelisées et des détails lisibles. Un POM trop marqué peut :
- déformer la texture lorsque l'angle de vue change ;
- donner l'impression de relief continu sur une surface qui devrait rester en blocs ;
- créer des artefacts au bord des silhouettes ;
- coûter cher sur les surfaces répétées.

Il vaut mieux utiliser la géométrie réelle pour les gros reliefs de murs, les pierres saillantes et les arches. Les textures peuvent ensuite ajouter les micro-détails.

## 9. Fichiers source Bliss

- `shaders/lib/settings.glsl` — POM, SSS, Specular_Reflections, Puddles et transparence.
- `shaders/lib/specular.glsl` — calculs spéculaires.
- `shaders/lib/indirect_lighting_effects.glsl` — effets lumineux indirects associés à la composition.
- `shaders/dimensions/all_solid.fsh` — traitements de matériaux opaques et branche Puddles conditionnelle.
- `shaders/dimensions/all_translucent.fsh` — objets translucides.

## 10. Pages liées

- [Eau](../06-Eau/README.md)
- [Occlusion et GI](../07-Occlusion-et-GI/README.md)
- [Ombres](../05-Ombres/README.md)
