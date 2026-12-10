# Système météo cyclique et profils journaliers de Bliss

## 1. Résumé technique

Dans l'archive analysée, Bliss utilise une table de **dix profils météo**. Le shader choisit un profil suivant le jour du monde, puis transmet ses paramètres aux passes qui calculent les nuages et le brouillard. Ce mécanisme donne une variation prévisible et persistante d'un jour à l'autre.

Ce n'est pas un simulateur météorologique complet. Le shader ne simule pas ici des masses d'air, une pression atmosphérique, l'humidité, la température ou la formation physique des fronts. Il choisit des valeurs artistiques de couverture et de densité qui modifient ensuite les effets visuels.

**État constaté dans cette archive :**
- `Daily_Weather` est défini : le cycle est activé.
- `CHOOSE_RANDOM_WEATHER_PROFILE` est commenté : le choix aléatoire n'est pas utilisé.
- Le compteur est calculé avec le jour du monde modulo dix.
- Les profils sont déclarés dans `shaders/lib/settings.glsl`, puis sélectionnés dans `shaders/dimensions/deferred.vsh`.
- Les valeurs sont transmises à d'autres passes et consommées par `volumetricClouds.glsl` et `overworld_fog.glsl`.

## 2. Sélection : un cycle déterministe de dix jours

Le mécanisme équivaut à :

    dayCounter = worldDay modulo 10
    profileA = weatherParameters_A[dayCounter]
    profileB = weatherParameters_B[dayCounter]

Les tableaux sont indexés de zéro à neuf. Le jour 0 sélectionne DAY0, le jour 1 sélectionne DAY1, etc. Après DAY9, le cycle revient à DAY0.

Dans la source, le calcul est :

    int dayCounter = int(mod(worldDay, 10));

Une branche utilisant un hash du jour est disponible derrière `CHOOSE_RANDOM_WEATHER_PROFILE`, mais cette option est commentée dans la configuration analysée. Deux mondes ayant le même compteur de jour suivent donc la même séquence avec ce réglage.

### Pas de transition explicite entre DAYn et DAYn+1

Le code sélectionne directement un index dans les tableaux. Il ne fait pas une interpolation temporelle entre deux profils journaliers. Le changement de profil est donc une bascule au changement de jour du monde, même si les paramètres de pluie font ensuite varier certains résultats en continu avec `rainStrength`.

LastDawn peut garder l'idée des profils récurrents tout en ajoutant une transition progressive côté Roblox. Cette transition progressive serait une amélioration de production, pas une fonction constatée dans ce morceau du shader.

## 3. Ce que contient un profil

Chaque jour est décrit par deux vecteurs de quatre composantes.

Le premier vecteur regroupe :
- couverture de la couche de nuages 0 ;
- couverture de la couche 1 ;
- couverture de la couche 2 ;
- densité de brouillard uniforme associée au profil.

Le deuxième vecteur regroupe :
- densité de la couche 0 ;
- densité de la couche 1 ;
- densité de la couche 2 ;
- densité de brouillard nuageux associée au profil.

« Couverture » et « densité » ne sont pas interchangeables. La couverture détermine principalement la proportion/forme de l'espace occupée par les nuages dans le modèle de densité. La densité règle ensuite la quantité d'extinction/scattering appliquée au volume présent. Une couverture forte ne signifie donc pas automatiquement que le volume est extrêmement opaque.

## 4. Valeurs exactes des dix profils

Valeurs retranscrites depuis `shaders/lib/settings.glsl`. Le fichier source ne donne pas de nom météorologique à chaque journée ; les profils restent donc identifiés par DAY0 à DAY9.

| Profil | Couverture L0 / L1 / L2 | Densité L0 / L1 / L2 | Brouillard uniforme | Brouillard nuageux |
|---|---:|---:|---:|---:|
| DAY0 | 0.7 / 0.7 / 0.1 | 0.5 / 0.5 / 0.1 | 0.00 | 0.00 |
| DAY1 | 0.7 / 1.1 / 1.0 | 0.5 / 0.5 / 0.5 | 0.01 | 0.10 |
| DAY2 | 0.9 / 0.0 / 0.0 | 0.25 / 0.0 / 0.0 | 0.00 | 0.00 |
| DAY3 | 0.8 / 1.0 / 0.0 | 0.7 / 0.7 / 0.0 | 0.00 | 0.00 |
| DAY4 | 0.0 / 0.0 / 0.6 | 0.0 / 0.0 / 1.0 | 0.00 | 0.00 |
| DAY5 | 0.8 / 0.0 / 1.5 | 0.5 / 0.0 / 0.1 | 0.00 | 0.00 |
| DAY6 | 0.0 / 0.8 / 1.5 | 0.0 / 1.0 / 0.02 | 0.00 | 0.00 |
| DAY7 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 | 0.00 | 0.00 |
| DAY8 | 0.6 / 0.7 / 0.3 | 1.0 / 0.5 / 1.0 | 0.00 | 0.00 |
| DAY9 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 0.1 | 0.00 | 1.00 |

### Lecture des valeurs

- DAY7 est le seul profil avec les trois couvertures et les trois densités à zéro : il neutralise les contributions de ces couches selon ces paramètres.
- DAY4 concentre ses paramètres sur la couche haute L2.
- DAY5 et DAY6 ont une couverture haute de 1.5, valeur supérieure à 1.0. Il ne faut donc pas interpréter ces paramètres comme des pourcentages bornés à 0–100 %.
- DAY9 possède un brouillard nuageux de 1.0 alors que les autres profils sont à zéro.
- DAY1 est le seul autre profil avec un brouillard uniforme strictement supérieur à zéro dans cette table.

Ces remarques décrivent les nombres, pas une prévision météo physique.

## 5. Comment la pluie transforme le profil

Dans `volumetricClouds.glsl`, les valeurs quotidiennes sont mélangées avec des valeurs propres à la pluie, en utilisant `rainStrength`.

Forme simplifiée observée :

    couverture L0 = mix(couverture quotidienne L0, Rain_coverage, rainStrength)
    couverture L1 = mix(couverture quotidienne L1, 0, rainStrength)
    couverture L2 = mix(couverture quotidienne L2, 1.5, rainStrength)

    densité L0 = mix(densité quotidienne L0, 1.0, rainStrength)
    densité L1 = mix(densité quotidienne L1, 0.0, rainStrength)
    densité L2 = mix(densité quotidienne L2, 0.05, rainStrength)

Dans cette configuration, `Rain_coverage` vaut 0.95. Quand `rainStrength` monte, le profil est progressivement poussé vers ces valeurs. Cela modifie la répartition des nuages entre les couches plutôt que d'ajouter simplement une couche uniforme de gris.

La pluie agit aussi sur le brouillard. Dans `overworld_fog.glsl`, le terme de brouillard pluvieux dépend notamment de `rainStrength`, de gradients verticaux et de `noPuddleAreas`.

## 6. Le brouillard est également piloté par l'heure

Dans `climate_settings.glsl`, `FogDensities()` construit quatre poids temporels : matin, midi, soir et nuit. Le temps est calculé à partir de `worldTime % 24000`.

| Moment | Brouillard uniforme | Brouillard nuageux |
|---|---:|---:|
| Matin | 0.01 | 0.05 |
| Midi | 0.00 | 0.00 |
| Soir | 0.05 | 0.00 |
| Nuit | 0.20 | 0.05 |

Le code utilise des fonctions de rampe avec `clamp` : les plages se chevauchent et contribuent selon l'heure. Ce n'est pas un simple système à quatre états qui changerait brutalement à une heure fixe.

Le multiplicateur global `TOD_Fog_mult` vaut 1.0. Les densités du profil journalier sont combinées avec celles de l'heure à l'aide d'un maximum : les valeurs du profil peuvent donc imposer un plancher supérieur à la valeur de base calculée par le cycle jour/nuit.

Enfin, `PER_BIOME_ENVIRONMENT` est actif. Les paramètres d'environnement des marais, jungles, forêts sombres ainsi que les branches de tempête de neige et de sable peuvent intervenir dans le calcul de densité. Le brouillard n'est donc pas déterminé par le calendrier seul.

## 7. Ce que le système ne fait pas

Dans les fichiers étudiés, rien ne prouve que le cycle quotidien :
- calcule une pression ou une température ;
- simule des fronts ou des déplacements de cellules météorologiques ;
- choisit indépendamment une probabilité de pluie par jour ;
- gère la durée physique d'une averse ;
- prévoit la météo à partir d'une simulation climatique.

La météo du jeu Minecraft fournit notamment `rainStrength`. Le shader réutilise cette donnée pour faire évoluer le rendu. Il ne faut pas attribuer au système de dix jours la génération complète de la pluie.

## 8. Architecture à reprendre dans LastDawn

Séparer trois responsabilités :

1. **WeatherService serveur** : choisit le profil courant, conserve le jour et publie un état cohérent à tous les joueurs.
2. **WeatherPresentation client** : anime progressivement Atmosphere, Clouds, Lighting, particules, sons, flaques décoratives et effets locaux.
3. **BiomeEnvironment** : applique les modificateurs propres à une zone, sans réécrire le profil global.

La météo de gameplay (pluie qui ralentit, visibilité, événements, effets de combat) doit être contrôlée côté serveur. Les effets visuels peuvent être rendus localement.

### Exemple Luau : sélection déterministe

Les nombres ci-dessous sont de simples paramètres d'illustration à adapter aux unités Roblox, pas une copie numérique directe des valeurs GLSL.

~~~lua
local WeatherProfiles = {
    { Name = "Profile00", CloudCover = 0.35, CloudDensity = 0.35, Fog = 0.00 },
    { Name = "Profile01", CloudCover = 0.75, CloudDensity = 0.55, Fog = 0.08 },
    { Name = "Profile02", CloudCover = 0.20, CloudDensity = 0.15, Fog = 0.00 },
    { Name = "Profile03", CloudCover = 0.65, CloudDensity = 0.55, Fog = 0.00 },
    { Name = "Profile04", CloudCover = 0.30, CloudDensity = 0.20, Fog = 0.00 },
    { Name = "Profile05", CloudCover = 0.70, CloudDensity = 0.40, Fog = 0.00 },
    { Name = "Profile06", CloudCover = 0.70, CloudDensity = 0.45, Fog = 0.00 },
    { Name = "Profile07", CloudCover = 0.00, CloudDensity = 0.00, Fog = 0.00 },
    { Name = "Profile08", CloudCover = 0.55, CloudDensity = 0.65, Fog = 0.02 },
    { Name = "Profile09", CloudCover = 0.80, CloudDensity = 0.60, Fog = 0.12 },
}

local function GetDailyProfile(worldDay: number)
    assert(worldDay >= 0, "worldDay must be non-negative")
    local index = (math.floor(worldDay) % #WeatherProfiles) + 1
    return WeatherProfiles[index]
end

return GetDailyProfile
~~~

### Exemple de transition côté client

La transition progressive est une proposition Roblox. Elle évite une bascule brutale des valeurs visuelles au début d'un nouveau jour.

~~~lua
local TweenService = game:GetService("TweenService")
local Lighting = game:GetService("Lighting")
local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")
local clouds = workspace.Terrain:FindFirstChildOfClass("Clouds")

local function ApplyWeatherVisuals(profile, duration)
    duration = duration or 35

    if atmosphere then
        TweenService:Create(
            atmosphere,
            TweenInfo.new(duration, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut),
            { Density = profile.Fog }
        ):Play()
    end

    if clouds then
        TweenService:Create(
            clouds,
            TweenInfo.new(duration, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut),
            { Cover = profile.CloudCover, Density = profile.CloudDensity }
        ):Play()
    end
end
~~~

Les valeurs doivent être testées en jeu : les propriétés Roblox ont leur propre plage et comportement. Les couches de nuages natives ne correspondent pas aux trois volumes GLSL de Bliss.

## 9. Réglages précis relevés

| Paramètre | Valeur | Rôle |
|---|---:|---|
| `Daily_Weather` | activé | Active les profils journaliers |
| `CHOOSE_RANDOM_WEATHER_PROFILE` | désactivé | Le cycle est déterministe |
| `worldDay % 10` | actif | Répétition après dix jours |
| `TOD_Fog_mult` | 1.0 | Intensité globale de la composante liée à l'heure |
| `Morning_Uniform_Fog` | 0.01 | Brouillard uniforme du matin |
| `Noon_Uniform_Fog` | 0.00 | Brouillard uniforme de midi |
| `Evening_Uniform_Fog` | 0.05 | Brouillard uniforme du soir |
| `Night_Uniform_Fog` | 0.20 | Brouillard uniforme de nuit |
| `Rain_coverage` | 0.95 | Cible de couverture de la couche basse sous pluie |

## 10. Fichiers source Bliss

- `shaders/lib/settings.glsl` — activation et valeurs DAY0 à DAY9.
- `shaders/dimensions/deferred.vsh` — sélection du profil par le compteur de jours.
- `shaders/dimensions/deferred.fsh` — stockage/intermédiaire des paramètres.
- `shaders/dimensions/composite2.vsh` — lecture et transmission aux passes volumétriques.
- `shaders/lib/volumetricClouds.glsl` — transformation des couches sous pluie.
- `shaders/lib/overworld_fog.glsl` — brouillard nuageux, pluvieux et orageux.
- `shaders/lib/climate_settings.glsl` — densité de brouillard liée à l'heure et aux biomes.

## 11. Pages liées

- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
- [Volumetric Lighting](../03-Volumetric-Lighting/README.md)
- [Atmosphère et ciel](../04-Atmosphere-et-Ciel/README.md)
- Roblox : [Clouds](https://create.roblox.com/docs/reference/engine/classes/Clouds), [Atmosphere](https://create.roblox.com/docs/reference/engine/classes/Atmosphere), [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting)
