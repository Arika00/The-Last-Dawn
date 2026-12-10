# Sources, méthode d'analyse et attribution

## 1. Archive étudiée

L'analyse de Bliss documentée ici est fondée sur le fichier fourni dans cette conversation :

`Bliss_v2.1.2_(Chocapic13_Shaders_edit) (1).zip`

Les affirmations d'activation/désactivation font référence à cette copie précise de l'archive et à son fichier de configuration `shaders/lib/settings.glsl`. Une autre version, un autre preset ou des options utilisateur modifiées peuvent produire un état différent.

## 2. Méthode de vérification

Pour chaque effet, l'analyse distingue :

- **Le code présent** : un fichier ou une fonction existe dans l'archive.
- **L'activation du preset** : les macros/paramètres qui conditionnent réellement la branche sont définis ou commentés.
- **Le point d'appel** : une passe appelle effectivement la fonction.
- **La sortie visuelle** : le résultat est ensuite composé avec les buffers du pipeline.
- **L'adaptation Roblox** : ce qui est possible avec les API et objets documentés de Roblox.

Une fonction présente dans un fichier ne suffit pas à prouver que le preset la rend. Les options conditionnelles ont donc été vérifiées dans les réglages.

## 3. Attributions contenues dans l'archive

Le fichier `CREDITS.txt` de cette copie attribue explicitement le shader de base à **Chocapic13** et cite plusieurs contributeurs ou sources d'idées et de code, dont EminGt, Gri573, Null, Sasha/WoMspace, SixthSurge et Zombye.

Ces attributions doivent être conservées lorsque le shaderpack est décrit ou référencé.

Le fichier `LICENSE.md` inclus dans l'archive reproduit les conditions de partage attribuées à Chocapic13. Il rappelle notamment que le code provenant des shaders Chocapic13 ne doit pas être revendiqué comme étant le code d'un autre auteur et qu'une redistribution doit respecter les conditions d'attribution et de nommage qui y figurent.

## 4. Politique de cette documentation

Cette documentation :
- analyse les systèmes et décrit leur fonctionnement ;
- indique les chemins des fichiers source et les macros pertinentes ;
- reformule les algorithmes au lieu de recopier de longs blocs GLSL ;
- fournit des exemples Luau originaux lorsque cela aide à comprendre l'adaptation Roblox ;
- n'intègre pas l'archive Bliss, ses shaders complets ou ses assets dans le dépôt LastDawn.

Les exemples Luau sont des exemples pédagogiques à valider dans Studio. Ils ne constituent pas une implémentation finalisée de l'architecture graphique du jeu.

## 5. Références Roblox

Les comportements Roblox sont documentés par le Creator Hub officiel, notamment :

- [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting)
- [Atmosphere](https://create.roblox.com/docs/reference/engine/classes/Atmosphere)
- [Clouds](https://create.roblox.com/docs/reference/engine/classes/Clouds)
- [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect)
- [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain)
- [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam)
- [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects)
- [Global lighting](https://create.roblox.com/docs/environment/lighting)

Les références externes peuvent évoluer. Les articles doivent être relus si les API Roblox changent.

## 6. Étiquettes de certitude

- **Observé** : valeur ou branche trouvée dans le fichier source.
- **Actif** : option définie et chemin d'appel identifié dans cette configuration.
- **Désactivé** : macro commentée ou branche conditionnelle non remplie.
- **Présent mais non confirmé actif** : code repéré, mais appel/activation insuffisamment démontré.
- **Proposition LastDawn** : architecture ou rendu recommandé, non tiré directement du shader.
