# Volumetric Lighting : brouillard, diffusion et rayons lumineux

## 1. Ce que signifie réellement Volumetric Lighting

Le terme Volumetric Lighting désigne ici le fait de calculer la lumière **à l'intérieur d'un volume d'air ou de particules**, et pas uniquement sur les surfaces des objets.

Dans une scène ordinaire, le rayon solaire éclaire une façade ou un sol. Dans un rendu volumétrique, le trajet de ce rayon peut aussi devenir visible parce que l'air contient des particules qui diffusent une partie de la lumière vers la caméra.

Les termes visuels souvent utilisés sont volumetric lighting, volumetric fog, god rays, light shafts et crepuscular rays. Ils sont proches, mais ne désignent pas tous exactement la même implémentation.

## 2. État de cette fonction dans l'archive Bliss

Dans la configuration fournie :
- `TOGGLE_VL_FOG` est défini : le brouillard volumétrique général est activé.
- `VL_SAMPLES` vaut 8 : le nombre de pas de la fonction de brouillard est fixé à huit.
- `VL_RENDER_RESOLUTION` vaut 0.5 : le calcul volumétrique est réalisé à une résolution réduite, puis réutilisé dans la composition.
- `CAVE_FOG` est défini.
- Les coefficients Rayleigh et Mie du brouillard sont présents.
- La passe Overworld appelle `GetVolumetricFog` depuis `composite2.fsh`.

Ce n'est donc pas simplement un halo autour du disque solaire. Le shader calcule un volume de brouillard et la manière dont la lumière le traverse.

## 3. Le principe du ray marching

Pour chaque pixel à composer, le shader connaît une position de scène reconstruite depuis le depth buffer. Il forme un segment allant de la caméra jusqu'à cette position.

Il divise ce segment en plusieurs échantillons. Dans la configuration étudiée, le nombre de base est de huit. Chaque échantillon représente une petite portion d'air traversée par le rayon.

À chaque échantillon, le shader évalue notamment :
1. la position du point dans le monde ;
2. la densité volumétrique locale ;
3. la distance et la longueur du pas ;
4. la direction de la lumière solaire ;
5. l'occlusion par les ombres ;
6. la lumière ambiante provenant du ciel ;
7. la diffusion en fonction de l'angle entre la lumière et la direction de vue.

La contribution est ensuite accumulée en conservant la transparence restante. Si la lumière et la densité sont fortes, le volume masque davantage la scène située derrière lui.

### Modèle simplifié

La forme suivante illustre le principe général, sans reproduire le code GLSL sous licence :

    transmittance = exp(-density * stepLength)
    scattered = incomingLight * scattering * (1 - transmittance)
    accumulatedColor += remainingTransmittance * scattered
    remainingTransmittance *= transmittance

Le premier terme estime la lumière qui ne traverse plus le volume. Le second tient compte de la lumière diffusée vers l'œil. La dernière ligne réduit la contribution que pourront recevoir les échantillons suivants.

Ce mécanisme explique pourquoi un brouillard volumétrique peut simultanément éclaircir certaines parties de l'air et atténuer la visibilité de ce qui se trouve derrière.

## 4. Pourquoi la lumière forme des rayons

Le shader n'ajoute pas un simple trait graphique au soleil. Il évalue la lumière le long du rayon caméra-pixel et module cette lumière selon l'orientation de vue.

La fonction `fogPhase` dépend de l'angle entre le point lumineux et la direction de vue. Elle favorise certaines orientations : lorsqu'on regarde dans une direction favorable à la diffusion vers la caméra, le volume devient plus lumineux.

La densité est en plus modulée par une structure de bruit et par la hauteur. Le brouillard n'a donc pas nécessairement la même épaisseur au sol, à mi-hauteur et en altitude.

Le résultat peut prendre l'apparence de rayons visibles à travers une ouverture ou entre des éléments du décor, à condition que l'ombre bloque une partie de la lumière et que la caméra observe le volume éclairé.

## 5. Lien avec les ombres

Un détail important du code Bliss est l'utilisation de l'espace de projection des ombres. Le point de départ et les positions échantillonnées sont transformés dans cet espace. Le shader peut ainsi vérifier si chaque portion du volume est éclairée ou occultée.

C'est ce qui rend possible une transition crédible entre :
- un rayon d'air directement éclairé ;
- une zone de brouillard en ombre ;
- une frontière entre les deux, qui peut dessiner une forme de faisceau.

Sans cette étape, le brouillard serait simplement lumineux partout où la direction solaire est favorable. Il n'épouserait pas correctement les ouvertures et les silhouettes des bâtiments.

La page [Ombres](../05-Ombres/README.md) détaille le shadow mapping et son filtrage.

## 6. Brouillard de base, nuageux et pluvieux

Le brouillard volumétrique n'utilise pas une seule densité constante. Dans `overworld_fog.glsl`, la fonction `cloudVol` construit plusieurs contributions :
- une composante uniforme ;
- une composante nuageuse structurée par le bruit ;
- une composante pluvieuse liée à `rainStrength` ;
- des modifications dédiées aux tempêtes de sable et de neige ;
- des gradients verticaux qui diminuent certaines composantes avec l'altitude.

Les paramètres d'heure du jour et de profil météo sont appliqués par `FogDensities()`. C'est pourquoi la météo influence le volume de brouillard, mais le calcul de la météo est documenté séparément.

## 7. Réduction de résolution

La configuration règle `VL_RENDER_RESOLUTION` à 0.5. Le commentaire du fichier `res_params.glsl` indique que la résolution de calcul du brouillard volumétrique est réduite à la moitié de la résolution par défaut.

Le shader possède ensuite des fonctions de remontée/échantillonnage qui tiennent compte de la profondeur pour éviter de mélanger sans discernement des pixels appartenant à des plans de profondeur différents.

Cette méthode permet de réduire le nombre de pixels qui exécutent un ray marching coûteux. Elle peut toutefois provoquer des contours moins stables ou des artefacts autour des silhouettes si le filtre de reconstruction est insuffisant.

## 8. Attention : les lumières locales LPV sont désactivées dans cette copie

Le code Bliss contient une fonction séparée, `LPV_FOG_ILLUMINATION`, destinée à ajouter dans le brouillard une contribution issue du Light Propagation Volume. Les commentaires de traduction décrivent explicitement cette option comme un éclairage de l'air autour des sources.

Mais dans la configuration analysée :
- `LPV_ENABLED` est commenté dans `settings.glsl` ;
- `LPV_VL_FOG_ILLUMINATION` est également commenté.

La contribution LPV qui pourrait éclairer la brume autour des lumières locales n'est donc pas activée par ces réglages. Il ne faut pas présenter cette version de Bliss comme si chaque torche possédait automatiquement un faisceau volumétrique local.

Le chemin Overworld de brouillard volumétrique reste actif et la lumière solaire y est calculée. L'option locale par LPV est une fonction distincte et désactivée.

## 9. Comparaison exacte avec les outils Roblox

### SunRaysEffect

Roblox possède un objet `SunRaysEffect`. Il rend un halo et des rayons dynamiques à partir du soleil. Les objets entre la caméra et le soleil façonnent l'effet.

C'est la fonction Roblox native la plus proche de l'apparence générale de rayons solaires. Elle ne fournit toutefois pas le ray marching volumétrique personnalisé de Bliss et ne transforme pas toutes les lampes locales en sources de faisceaux visibles.

### Atmosphere

L'objet `Atmosphere` permet de régler Density, Haze, Glare, Color, Decay et Offset. Il donne une profondeur atmosphérique et une diffusion visuelle du ciel. Il ne permet pas de programmer librement le calcul volumétrique GLSL de Bliss.

### Beam et MeshPart

Un `Beam` relie deux Attachments et dessine une forme texturée entre eux. Il peut simuler un rayon stylisé, mais il s'agit d'une géométrie de rendu en ruban, pas d'un vrai volume diffusant qui interagit avec chaque fragment de la scène.

Un MeshPart conique transparent peut donner plus de volume visuel, mais reste lui aussi une approximation géométrique.

### ParticleEmitter

Un ParticleEmitter peut rendre de la poussière, de la brume ou de fines particules dans un faisceau. La propriété LightEmission modifie le rendu de la particule elle-même ; elle ne transforme pas cette particule en lumière qui éclaire automatiquement les murs.

## 10. Proposition d'architecture Roblox pour LastDawn

Il faut séparer les effets en trois couches :

**A. Atmosphère générale**
- objet Atmosphere sous Lighting ;
- SunRaysEffect pour les rayons solaires ;
- Clouds natifs sur Terrain ;
- réglages qui varient selon l'heure et la météo.

**B. Faisceaux locaux artistiques**
- Beam ou MeshPart conique placé dans une fenêtre, une ouverture, une porte ou une clairière ;
- visibilité conditionnée par la direction du soleil et la position du joueur ;
- teinte cohérente avec l'heure du jour ;
- fade progressif aux extrémités ;
- pas de faisceau lorsqu'un mur opaque bloque visuellement le passage.

**C. Particules d'air**
- très faible quantité de poussière ;
- taille réduite et contraste contrôlé ;
- particules désactivées à distance ;
- intensité limitée pour ne pas transformer chaque pièce en brouillard opaque.

## 11. Exemple Luau : activer les rayons solaires natifs

Les valeurs sont des points de départ de test, pas une configuration finale validée.

~~~lua
local Lighting = game:GetService("Lighting")

local sunRays = Lighting:FindFirstChildOfClass("SunRaysEffect")

if not sunRays then
    sunRays = Instance.new("SunRaysEffect")
    sunRays.Name = "LastDawn_SunRays"
    sunRays.Parent = Lighting
end

sunRays.Enabled = true
sunRays.Intensity = 0.025
sunRays.Spread = 0.18
~~~

Les valeurs basses sont préférables pour commencer : un effet trop puissant peut blanchir les parties lumineuses et affaiblir la lisibilité de l'environnement.

## 12. Exemple de Beam stylisé pour un rayon local

Le Beam est une illusion géométrique. Il faut deux Attachments déjà positionnés : un à la source du rayon et un à sa fin.

~~~lua
local beam = Instance.new("Beam")
beam.Name = "DustLightShaft"

beam.Attachment0 = sourceAttachment
beam.Attachment1 = endAttachment

beam.Width0 = 0.15
beam.Width1 = 2.2
beam.FaceCamera = true
beam.Segments = 12

beam.Color = ColorSequence.new(Color3.fromRGB(255, 220, 160))
beam.Transparency = NumberSequence.new({
    NumberSequenceKeypoint.new(0.0, 0.55),
    NumberSequenceKeypoint.new(0.25, 0.78),
    NumberSequenceKeypoint.new(1.0, 1.0),
})

beam.LightEmission = 0.0
beam.Parent = sourceAttachment
~~~

Ce Beam ne projette aucune lumière sur le décor et ne doit pas être confondu avec un effet volumétrique. Pour éclairer réellement les surfaces, il faut une source lumineuse Roblox distincte comme PointLight ou SpotLight.

## 13. Limites et règles de performance

- Un rayon volumétrique ray-marché à l'écran coûte cher parce que le calcul est répété sur de nombreux pixels.
- Roblox ne permet pas de remplacer ce calcul interne par le GLSL Bliss dans un script Luau standard.
- Des volumes transparents qui se chevauchent peuvent augmenter fortement le coût de rendu et produire des problèmes d'ordre de transparence.
- Les faisceaux doivent être localisés, limités en distance et activés seulement dans des situations visuellement justifiées.
- Les effets locaux peuvent être contrôlés côté client ; les événements météo et les états de gameplay doivent rester cohérents côté serveur.
- Le nombre de torches visibles dans une rue ne doit pas entraîner le même nombre de faisceaux épais simultanés.

## 14. Direction artistique LastDawn

Pour LastDawn, les rayons doivent servir la composition :
- lumière froide ou grise dans les zones abandonnées ;
- rayons chauds plus rares près des fenêtres, torches ou ouvertures ;
- brouillard volumétrique léger dans les rues larges et les vallées ;
- lumière visible dans les ruelles uniquement lorsque l'espace le justifie ;
- rayons fins et lisibles, sans halos exagérés ;
- conserver les textures pixelisées et la lecture des silhouettes.

Un faisceau très lumineux et lisse peut rapidement donner un rendu générique ou trop photoréaliste. Il vaut mieux un contraste affirmé, un volume discret et une couleur soigneusement choisie.

## 15. Fichiers source Bliss

- `shaders/lib/settings.glsl` — `TOGGLE_VL_FOG`, `VL_SAMPLES`, coefficients de brouillard.
- `shaders/lib/res_params.glsl` — résolution réduite du calcul volumétrique.
- `shaders/lib/overworld_fog.glsl` — densité spatiale, phase lumineuse et ray marching.
- `shaders/dimensions/composite2.fsh` — exécution de `GetVolumetricFog` et composition avec le volume nuageux.
- `shaders/lib/lpv_render.glsl`, `lpv_common.glsl` — système LPV optionnel ; ne pas le confondre avec le chemin solaire actif.
- `shaders/lang/en_us.lang` — description de l'option LPV fog light propagation et de son objectif.

## 16. Documentation Roblox

- [SunRaysEffect API](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect)
- [Atmosphere API](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Beam API](https://create.roblox.com/docs/reference/engine/classes/Beam)
- [ParticleEmitter API](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting)

## 17. Pages liées

- [Météo](../01-Meteo/README.md)
- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
- [Atmosphère et ciel](../04-Atmosphere-et-Ciel/README.md)
- [Ombres](../05-Ombres/README.md)
