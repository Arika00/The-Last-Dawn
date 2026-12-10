# Diffusion atmosphérique Rayleigh/Mie et couleur du ciel

## 1. Deux phénomènes à distinguer

Le ciel et le brouillard volumétrique interagissent visuellement, mais leurs calculs sont distincts.

- **Diffusion atmosphérique du ciel** : calcule la couleur de la lumière traversant l'atmosphère et la couleur perçue du ciel.
- **Brouillard volumétrique** : calcule l'atténuation et la lumière diffusée le long d'un segment entre la caméra et une surface ou un point de scène.

Dans l'archive Bliss, `shaders/lib/ROBOBO_sky.glsl` contient les coefficients et calculs de diffusion atmosphérique du ciel. `shaders/lib/overworld_fog.glsl` contient un autre ensemble de paramètres et un calcul de volume de brouillard. Il ne faut pas fusionner les deux systèmes en une seule passe.

## 2. Diffusion Rayleigh

La diffusion Rayleigh décrit la diffusion de la lumière par des particules beaucoup plus petites que la longueur d'onde de la lumière. Pour le rendu d'un ciel, elle contribue à la variation de couleur selon la direction d'observation et la position du soleil.

Dans Bliss, les coefficients Rayleigh sont réglables séparément par canal rouge, vert et bleu. Les valeurs présentes sont rouge 5.8, vert 1.35 et bleu 3.31.

Ce sont les constantes de cette configuration de shader, pas des valeurs physiques à reprendre dans Roblox. Le fichier applique ensuite des facteurs d'échelle et utilise ces coefficients dans ses calculs de diffusion/atténuation.

## 3. Diffusion Mie

La diffusion Mie est utilisée pour représenter l'influence de particules plus grandes, notamment les aérosols et particules atmosphériques. Elle contribue notamment à la diffusion plus concentrée autour de la direction du soleil et au rendu de la brume atmosphérique.

Dans les paramètres Bliss, les coefficients Mie RGB sont tous réglés à 3.0. Un paramètre d'anisotropie `sky_mieg` vaut 0.80 dans la configuration analysée.

La séparation des deux familles permet de contrôler le caractère de la lumière :
- Rayleigh influence plus largement la couleur et la diffusion atmosphérique ;
- Mie peut renforcer la diffusion orientée et l'apparence d'un halo ou d'une brume lumineuse.

Ce résumé décrit l'intention de rendu ; les fonctions exactes et facteurs d'échelle sont définis dans `ROBOBO_sky.glsl`.

## 4. Absorption et extinction

La fonction d'atmosphère ne se limite pas à additionner une couleur bleue au ciel. Elle possède une notion d'atténuation liée à la distance parcourue dans le milieu. Le code référence également un coefficient d'ozone dans son calcul d'extinction.

Le résultat final dépend donc :
- de la direction du rayon ;
- de la position du soleil ;
- de la longueur parcourue ;
- des coefficients de diffusion ;
- des coefficients d'atténuation ;
- des couleurs de lumière solaire et lunaire utilisées par le pipeline.

C'est cette relation entre direction, distance et lumière qui donne un ciel plus riche qu'un simple dégradé RGB.

## 5. État de la configuration Bliss

La configuration contient :
- des paramètres Rayleigh distincts pour le ciel ;
- des paramètres Mie distincts pour le ciel ;
- des coefficients Rayleigh/Mie propres au brouillard ;
- un calcul atmosphérique utilisé dans la détermination de la couleur de la source solaire ;
- un calcul de brouillard séparé dans la passe volumétrique.

Les coefficients du ciel ne doivent pas être confondus avec ceux de `overworld_fog.glsl`. Des valeurs semblables peuvent être nommées pareil tout en participant à des calculs différents.

## 6. Équivalent Roblox : Atmosphere

Roblox fournit un objet `Atmosphere` sous le service `Lighting`. Les principales propriétés comprennent :
- `Density` : importance de la densité atmosphérique ;
- `Haze` : apparence de brume ;
- `Glare` : éclat autour du soleil ;
- `Color` : couleur atmosphérique ;
- `Decay` : couleur de la lumière qui s'éloigne du soleil ;
- `Offset` : ajuste le placement de l'effet atmosphérique.

Cet objet est une solution moteur. Il ne donne pas à Luau l'accès aux coefficients et aux shaders GLSL de Bliss. Il faut donc travailler avec les propriétés exposées et valider le rendu en jeu.

### Exemple Luau

~~~lua
local Lighting = game:GetService("Lighting")
local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")

if not atmosphere then
    atmosphere = Instance.new("Atmosphere")
    atmosphere.Name = "LastDawn_Atmosphere"
    atmosphere.Parent = Lighting
end

atmosphere.Density = 0.22
atmosphere.Haze = 1.0
atmosphere.Glare = 0.08
atmosphere.Color = Color3.fromRGB(195, 190, 178)
atmosphere.Decay = Color3.fromRGB(105, 118, 135)
atmosphere.Offset = 0.1
~~~

Ces nombres sont seulement un preset de test pour une atmosphère discrète et désaturée. Ils doivent être comparés sur plusieurs scènes : ville, forêt, vallée, intérieur et ciel dégagé.

## 7. Le soleil, l'heure et les rayons

L'heure Roblox est contrôlée par `Lighting.ClockTime`. Le soleil change de position en fonction de l'heure et de la latitude géographique. Il est donc possible de faire varier les propriétés d'Atmosphere au cours du temps, ou de piloter le SunRaysEffect séparément.

Le SunRaysEffect ne remplace pas l'Atmosphere. Il produit un halo et des rayons autour du soleil, façonnés par les objets entre la caméra et le soleil. Voir [Volumetric Lighting](../03-Volumetric-Lighting/README.md) pour ses limites et le contraste avec les faisceaux locaux.

## 8. Proposition pour la direction artistique de LastDawn

Le but n'est pas de reproduire un ciel photoréaliste. Pour une direction dark fantasy pixelisée :
- garder des valeurs de couleur atmosphérique légèrement désaturées ;
- éviter une brume uniforme qui détruit les détails des bâtiments ;
- faire varier les teintes selon la région et l'heure ;
- utiliser la brume pour séparer les plateaux lointains et renforcer le relief ;
- garder les nuages suffisamment contrastés pour que les silhouettes se lisent ;
- réserver les halos solaires puissants à certains instants cinématiques.

Le ciel doit contribuer à la composition de la scène plutôt que devenir un filtre qui recouvre tout.

## 9. Sources Bliss

- `shaders/lib/ROBOBO_sky.glsl` — diffusion Rayleigh/Mie, atténuation et calcul de l'atmosphère du ciel.
- `shaders/lib/settings.glsl` — coefficients RGB du ciel et coefficients de brouillard.
- `shaders/dimensions/deferred.vsh` — préparation des couleurs et direction des sources solaires/lunaires.
- `shaders/lib/overworld_fog.glsl` — autre système, dédié au brouillard volumétrique.

## 10. Documentation Roblox

- [Atmosphere API](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- [Atmospheric effects](https://create.roblox.com/docs/environment/atmosphere)
- [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)

## 11. Pages liées

- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [Météo](../01-Meteo/README.md)
- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
