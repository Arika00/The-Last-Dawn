# Rendu et Ambiance — Étude de Bliss et adaptation Roblox

Cette documentation analyse l'archive Bliss fournie pour comprendre **comment ses effets sont construits**, ce qui est activé dans cette configuration et comment transposer les intentions visuelles dans Roblox sans prétendre que le moteur expose les mêmes outils.

Bliss est un shaderpack Minecraft fondé sur GLSL et un pipeline multi-passes. Roblox expose un moteur de rendu géré par la plateforme et des API Luau : les algorithmes et leurs limites ne sont pas interchangeables.

Chaque article distingue :
1. **Observation Bliss** : élément constaté dans l'archive.
2. **État de configuration** : actif, désactivé ou seulement présent dans le code.
3. **Principe graphique** : raison du résultat visuel.
4. **Équivalent Roblox** : possibilités et limites réelles des API.
5. **Proposition LastDawn** : méthode adaptée à la DA et aux contraintes du jeu.

## Index

| Système | Dossier | Sujet |
|---|---|---|
| Météo | [01-Meteo](01-Meteo/README.md) | Profils journaliers, pluie, brouillard météo et biomes |
| Nuages volumétriques | [02-Nuages-Volumetriques](02-Nuages-Volumetriques/README.md) | Couches, bruit procédural, ray marching et auto-ombrage |
| **Volumetric Lighting** | [03-Volumetric-Lighting](03-Volumetric-Lighting/README.md) | Brouillard volumétrique, diffusion et rayons solaires |
| Atmosphère et ciel | [04-Atmosphere-et-Ciel](04-Atmosphere-et-Ciel/README.md) | Diffusion Rayleigh/Mie et couleur du ciel |
| Ombres | [05-Ombres](05-Ombres/README.md) | Projection, filtrage et ombres transparentes |
| Eau | [06-Eau](06-Eau/README.md) | Vagues, normales, réfraction, réflexions et caustiques |
| Occlusion et GI | [07-Occlusion-et-GI](07-Occlusion-et-GI/README.md) | GTAO et LPV |
| Post-processing | [08-Post-Processing](08-Post-Processing/README.md) | TAA, bloom, exposition et tone mapping |
| Végétation | [09-Vegetation](09-Vegetation/README.md) | Déformation par le vent et biomes |
| Matériaux | [10-Materiaux](10-Materiaux/README.md) | POM, SSS, spéculaire et transparence |
| Pipeline et performance | [11-Pipeline-et-Performance](11-Pipeline-et-Performance/README.md) | Ordre des passes et budget GPU |

## À retenir

- Un shader GLSL n'est pas un script Luau. Roblox ne permet pas de remplacer librement les shaders internes du moteur avec un fichier fragment personnalisé.
- Atmosphere, Clouds, SunRaysEffect, Beam, ParticleEmitter et les lumières locales produisent des effets utiles, mais ne reproduisent pas automatiquement un ray marcher volumétrique par pixel.
- Un effet désactivé dans l'archive n'est pas décrit comme un élément du rendu actif.
- Les valeurs Bliss appartiennent au contexte de son moteur et de ses unités ; elles ne sont pas des valeurs Roblox à copier.
- Les exemples Luau sont des propositions originales, pas des extraits de code Bliss.

## Source principale

Archive locale fournie : `Bliss_v2.1.2_(Chocapic13_Shaders_edit) (1).zip`.

Les chemins source donnés dans les articles sont internes à cette archive, principalement sous `shaders/lib/` et `shaders/dimensions/`. Les états décrits correspondent à cette copie précise.

## Liens transversaux

- La météo choisit des paramètres de couverture/densité ; voir [Nuages volumétriques](02-Nuages-Volumetriques/README.md).
- La météo module aussi les densités de brouillard ; voir [Volumetric Lighting](03-Volumetric-Lighting/README.md).
- Le ciel atmosphérique et le brouillard volumétrique partagent des notions de diffusion, mais ce sont des calculs distincts.

## Références Roblox

- [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- [Atmosphere](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- [Clouds](https://create.roblox.com/docs/reference/engine/classes/Clouds)
- [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam)
- [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain)
