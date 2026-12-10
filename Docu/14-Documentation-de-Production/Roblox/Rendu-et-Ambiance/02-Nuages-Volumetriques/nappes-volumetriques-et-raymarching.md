# Nuages volumétriques : couches procédurales et ray marching

## 1. Résumé

Dans l'archive Bliss analysée, les nuages de l'Overworld sont calculés dans `shaders/lib/volumetricClouds.glsl`. La macro `VOLUMETRIC_CLOUDS` est active, `HQ_CLOUDS` est défini, et le fichier contient un rendu volumétrique par ray marching.

Le shader ne dessine donc pas simplement une texture de nuage sur une sphère céleste. Pour un pixel, il construit un rayon de vue, vérifie les couches que ce rayon traverse, échantillonne une densité procédurale à plusieurs positions, estime l'éclairage et accumule la contribution jusqu'à ce que le volume soit suffisamment opaque ou que les échantillons soient épuisés.

La météo de Bliss pilote certains paramètres de ces volumes, mais le rendu et la sélection météo sont deux systèmes différents. Voir [Météo](../01-Meteo/README.md).

## 2. Trois couches, pas un unique plafond plat

La configuration définit trois ensembles de paramètres :

| Couche | Hauteur déclarée | Largeur ou forme utilisée | Densité par défaut | Couverture par défaut |
|---|---:|---|---:|---:|
| L0 | 250 | volume vertical de 100 unités | 0.5 | 0.7 |
| L1 | 500 | volume vertical de 100 unités | 0.5 | 0.7 |
| L2 | 2000 | couche supérieure de type altostratus | 0.1 | 0.3 |

Les hauteurs sont celles des paramètres du shader Minecraft ; elles ne sont pas directement des studs Roblox.

La couche 0 occupe nominalement la plage 250–350. La couche 1 commence à la valeur maximale entre sa hauteur déclarée et le haut de L0 ; avec les réglages présents, elle occupe donc 500–600. La couche 2 est repoussée au moins au-dessus du haut de la couche précédente ; elle se trouve à la hauteur 2000 dans cette configuration.

Les deux couches inférieures utilisent une forme de cumulus dans le code. La couche supérieure utilise une forme d'altostratus. Cette différence donne des silhouettes et une distribution de densité différentes selon l'altitude.

## 3. Construction de la densité par bruit procédural

Le shader utilise une texture de bruit nommée `noisetex`. Une fonction appelée `densityAtPos` reconstitue un champ qui se comporte comme un bruit tridimensionnel à partir d'une texture 2D empaquetée.

Le principe est le suivant :

1. Le point 3D est ramené à une échelle adaptée.
2. Sa partie entière identifie une cellule de bruit.
3. Sa partie fractionnaire décrit la position du point dans cette cellule.
4. Les coordonnées X/Z et la tranche Y sont converties en coordonnées dans la texture.
5. Deux composantes de la texture sont échantillonnées.
6. La valeur est interpolée selon la fraction verticale.

Le shader évite ainsi de devoir effectuer un échantillonnage 3D classique à chaque étape ; il exploite une texture 2D et un adressage calculé.

### Forme des couches basses

Les formes de cumulus combinent plusieurs fréquences :
- une structure large qui détermine les masses principales ;
- une structure plus petite qui brise les contours ;
- une érosion de détail qui retire des parties du volume ;
- un profil vertical qui réduit la densité vers le sommet de la couche.

Les variables de couverture modifient la quantité de terrain de bruit considérée comme nuage. La densité agit ensuite sur l'extinction et l'éclairage accumulés. La forme n'est donc pas déterminée par un seul bruit à une seule échelle.

### Forme de la couche haute

La fonction `GetAltostratusDensity` utilise également des échantillons de bruit à des échelles différentes. Elle construit un champ plus étendu et moins morcelé que les masses de cumulus.

Il ne faut pas assimiler cette couche à un simple plan texturé : elle possède aussi un calcul de densité, une extinction et une contribution lumineuse.

## 4. Ray marching : comment le pixel traverse les nuages

Le shader part de la position de la caméra et de la position reconstruite du pixel dans l'espace. Il convertit le rayon dans l'espace utilisé par la projection du shader, puis avance échantillon par échantillon.

À chaque échantillon dans une couche :
- il calcule la densité locale ;
- il ignore le travail si la densité est presque nulle ;
- il évalue l'atténuation de la lumière solaire ;
- il calcule la contribution lumineuse du volume ;
- il accumule cette contribution en tenant compte de la transparence restante.

La logique d'accumulation est conceptuellement comparable à :

    contribution = lumière_locale * (1 - exp(-densité * longueur_pas))
    couleur += transparence_restante * contribution
    transparence_restante *= exp(-densité * longueur_pas)

Le terme exponentiel représente une atténuation le long du trajet. À mesure que le rayon traverse le nuage, la lumière qui peut encore atteindre les échantillons suivants diminue.

Cette formulation est importante : additionner simplement toutes les couleurs des échantillons donnerait un nuage qui devient trop lumineux et ne respecterait pas l'accumulation de matière traversée.

## 5. Qualité et nombre de pas

La configuration active :
- `HQ_CLOUDS` ;
- `minRayMarchSteps = 15` ;
- `maxRayMarchSteps = 15` ;
- des valeurs LQ distinctes de 10 et 30 ;
- un niveau de détail des nuages fixé à 1 ;
- un niveau de détail des ombres de nuages fixé à 0.

Le nombre exact de boucles réellement exécutées peut encore être modulé par la direction du rayon et les optimisations de visibilité. Il faut donc lire ces valeurs comme les réglages déclarés, pas comme une garantie qu'un pixel exécute exactement quinze échantillons dans tous les cas.

Un échantillonnage faible réduit le coût, mais peut rendre les nuages plus instables, granuleux ou moins détaillés. Augmenter les pas améliore la qualité d'intégration, mais ne corrige pas à lui seul une mauvaise distribution de bruit ou des couches mal dimensionnées.

## 6. Éclairage et auto-ombrage

Les nuages sont éclairés par une composante directe associée au soleil et une composante ambiante provenant du ciel.

Le shader échantillonne aussi le champ de densité dans la direction du soleil. Cela donne une approximation de la quantité de matière située entre un point du nuage et la lumière. Une couche peut aussi intervenir dans l'occlusion lumineuse d'une autre couche.

Dans le code, la couche basse peut prendre en compte l'occlusion de la couche située au-dessus. La couche haute peut contribuer à l'atténuation lumineuse des volumes plus bas. C'est l'une des raisons pour lesquelles plusieurs couches ne produisent pas simplement l'addition de trois textures indépendantes.

La valeur `CLOUD_SHADOW_STRENGTH` est réglée à 1.0. Il existe également une logique séparée permettant aux ombres des nuages de contribuer au brouillard volumétrique. L'activation et la destination de chaque macro doivent toutefois être vérifiées individuellement avant de conclure qu'une même ombre intervient dans toutes les passes.

## 7. Mouvement des nuages

La variable `cloud_movement` est calculée à partir de `worldTime`, de `worldDay` et de `Cloud_Speed`. Le temps du monde et le compteur de jours déterminent donc le déplacement du bruit dans les coordonnées des nuages.

La formule tient compte du jour modulo 100 pour le terme temporel de déplacement. C'est un moyen de créer un déplacement cohérent et répétable sans stocker la position de chaque nuage comme un objet indépendant.

Cela ne signifie pas que chaque couche possède une simulation de vent physique complète. Le mouvement est obtenu en décalant les échantillonnages du bruit.

## 8. Intersection avec le terrain

Le shader contient une logique `CLOUDS_INTERSECT_TERRAIN`. Elle compare la progression du rayon volumétrique à une profondeur de scène et arrête le travail lorsque le rayon atteint la géométrie visible.

C'est important pour empêcher un nuage volumétrique de se dessiner à travers un relief ou un obstacle qui devrait le masquer. Le code se sert aussi de cette information pour éviter du ray marching lorsque le rayon a déjà dépassé la surface visible.

## 9. Adaptation Roblox : ce qui est possible

Roblox expose un objet `Clouds` à placer sous `Workspace.Terrain`. Ses propriétés permettent de contrôler le rendu global des nuages, notamment `Cover`, `Density` et `Color`. Le mouvement dépend aussi du vent global du monde.

Cela ne donne pas accès au code GLSL de Bliss : le nuage Roblox est un système moteur, pas le même ray marcher personnalisable par pixel. On peut toutefois reprendre la logique artistique de paramètres indépendants par profil, puis les convertir vers le système Roblox.

### Exemple Luau : animation d'un profil natif

~~~lua
local TweenService = game:GetService("TweenService")
local terrain = workspace.Terrain
local clouds = terrain:FindFirstChildOfClass("Clouds")

local function ApplyCloudProfile(profile, duration)
    if not clouds then
        warn("Terrain ne contient pas d'objet Clouds")
        return
    end

    local tween = TweenService:Create(
        clouds,
        TweenInfo.new(duration or 45, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut),
        {
            Cover = math.clamp(profile.Cover, 0, 1),
            Density = math.clamp(profile.Density, 0, 1),
            Color = profile.Color,
        }
    )

    tween:Play()
end

return ApplyCloudProfile
~~~

Les valeurs doivent être testées en jeu : la plage des propriétés Roblox ne reproduit pas les valeurs de couverture Bliss supérieures à 1.0.

### Pour obtenir une impression de plusieurs altitudes

Les Clouds natifs sont le choix de base pour le ciel global. Pour des volumes localisés ou un rendu plus graphique, des modèles de nuages peuvent être construits avec des MeshParts ou des particules, mais ils restent des approximations géométriques. Il faut éviter de poser des centaines de volumes transparents : le coût de transparence et le tri des couches peuvent devenir importants.

## 10. Recommandations LastDawn

Pour une direction artistique voxel/pixel semi-réaliste :
- conserver une silhouette lisible et des masses nuageuses larges ;
- éviter les nuages trop blancs et trop lumineux qui aplatissent le contraste ;
- préférer des transitions colorées par heure du jour ;
- laisser les nuages plus fins préserver les silhouettes du soleil ;
- ne pas ajouter de brouillard uniforme épais dans toutes les zones ;
- réserver les nuages très denses aux événements météo ou aux régions spécifiques ;
- tester la lisibilité des plateaux, murs et tours d'Aldenord depuis les longues distances.

Les nuages doivent donner une profondeur au ciel, pas masquer la lecture des bâtiments ou le relief.

## 11. Fichiers source Bliss

- `shaders/lib/settings.glsl` — macros d'activation, hauteurs, couverture, densité, pas de ray marching.
- `shaders/lib/volumetricClouds.glsl` — génération de densité, mouvement, éclairage, extinction et rendu des couches.
- `shaders/dimensions/composite2.fsh` — appel à `renderClouds` dans la passe volumétrique.
- `shaders/dimensions/deferred.vsh` — profil météo quotidien choisi en amont.

## 12. Pages liées et documentation Roblox

- [Météo](../01-Meteo/README.md)
- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [Atmosphère et ciel](../04-Atmosphere-et-Ciel/README.md)
- [Ombres](../05-Ombres/README.md)
- Roblox : [Clouds](https://create.roblox.com/docs/reference/engine/classes/Clouds), [Clouds environment](https://create.roblox.com/docs/environment/clouds)
