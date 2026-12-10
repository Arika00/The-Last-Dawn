# GTAO : occlusion ambiante screen-space

## 1. Qu'est-ce que l'occlusion ambiante ?

L'occlusion ambiante assombrit les zones où la lumière ambiante a moins de chemins pour atteindre une surface : coins, jonctions entre murs et sols, creux et interstices.

Elle ne remplace pas l'éclairage direct et ne doit pas être interprétée comme une ombre portée classique. Elle ajoute un signal de contact et de proximité qui aide à lire le relief.

GTAO signifie Ground Truth Ambient Occlusion. Dans Bliss, le code correspondant se trouve dans `shaders/lib/PhotonGTAO.glsl` et il est inclus dans `composite1.fsh`.

## 2. Comment le GTAO de Bliss travaille

Le calcul utilise les informations de profondeur et reconstruit les positions en espace de vue. Il examine plusieurs directions autour du pixel et cherche des horizons de profondeur : une géométrie qui bloque la vue contribue à l'occlusion.

Les constantes du fichier sont :
- `GTAO_SLICES = 2` ;
- `GTAO_HORIZON_STEPS = 3` ;
- `GTAO_RADIUS = 2.0` ;
- `GTAO_FALLOFF_START = 0.75`.

Le calcul parcourt deux slices angulaires. Pour chaque slice, il observe trois pas d'horizon et intègre une estimation de l'arc masqué. La fonction de falloff réduit la contribution vers la limite du rayon.

La valeur de radius est un paramètre dans le contexte du shader et de son espace de vue. Elle ne doit pas être convertie directement en studs Roblox.

## 3. Pourquoi l'AO est screen-space

Le GTAO s'appuie sur ce que la caméra a déjà rendu : profondeur, normales et positions reconstruites. Il ne connaît donc pas forcément toute la géométrie cachée derrière un objet ou hors de l'écran.

Limites principales :
- un objet caché dans l'image ne contribue pas comme s'il était visible ;
- les bords de l'écran manquent de voisinage ;
- les détails très fins peuvent produire du bruit ;
- une AO trop forte donne des contours noirs artificiels ;
- le mouvement et les variations d'image nécessitent une stabilisation.

Le filtrage et le denoising sont importants pour obtenir un résultat acceptable.

## 4. Denoising et temporalité

La configuration définit `DENOISE_SSS_AND_SSAO`. Le projet utilise également TAA. Les deux approches sont complémentaires : le denoising réduit le bruit local et le TAA aide à stabiliser les variations entre les images.

Il ne faut toutefois pas considérer que TAA supprime automatiquement tous les défauts de l'AO. Les changements rapides de caméra, les objets animés, les silhouettes fines et les changements de profondeur peuvent encore poser problème.

## 5. GTAO et autres formes d'ombre

- Shadow mapping : détermine si la lumière directe est bloquée par un objet.
- GTAO : estime l'environnement géométrique autour d'une surface à partir des informations de l'image.
- Contact shading : renforce visuellement les contacts et petits interstices.
- LPV : propage de la lumière indirecte dans un volume.

Ces techniques répondent à des besoins différents. Voir l'article [LPV](lpv-eclairage-indirect.md) pour l'éclairage indirect.

## 6. Équivalent Roblox

Roblox expose `Lighting.AmbientOcclusionIntensity`. La documentation indique que la propriété règle la contribution globale de l'occlusion ambiante, sur une plage de 0 à 1, et que l'effet dépend de la capacité de l'appareil et du niveau de qualité graphique.

C'est une fonction moteur. Le script ne permet pas de choisir le nombre de slices et de pas de la même façon que `PhotonGTAO.glsl`.

### Exemple Luau

~~~lua
local Lighting = game:GetService("Lighting")

Lighting.AmbientOcclusionIntensity = 0.35
~~~

Valeur de test seulement. Commencer bas, observer les angles de murs, les escaliers, les arches et les meubles, puis augmenter uniquement si cela ajoute de la lecture sans noircir la scène.

## 7. Recommandations LastDawn

Pour les rues denses d'Aldenord, l'AO peut renforcer les joints, les arches, les escaliers et les contacts entre bâtiments. Elle ne doit pas assombrir chaque brique et chaque joint de texture comme si la ville entière était recouverte de suie.

Le détail de relief doit rester porté principalement par :
- les textures et leurs variations ;
- la géométrie réellement présente ;
- les ombres directionnelles ;
- l'éclairage ambiant et local ;
- une AO modérée, utilisée comme renfort.

## 8. Sources

Bliss :
- `shaders/lib/PhotonGTAO.glsl` — constants GTAO, angle horizon, intégration.
- `shaders/dimensions/composite1.fsh` — inclusion et appel au calcul AO.
- `shaders/lib/settings.glsl` — `DENOISE_SSS_AND_SSAO` et TAA.

Roblox :
- [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting)

## 9. Pages liées

- [LPV et éclairage indirect](lpv-eclairage-indirect.md)
- [Ombres](../05-Ombres/README.md)
- [Post-processing](../08-Post-Processing/README.md)
