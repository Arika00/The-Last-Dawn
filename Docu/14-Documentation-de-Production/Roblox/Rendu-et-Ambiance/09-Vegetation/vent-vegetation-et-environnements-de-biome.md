# Vent, végétation et environnements de biome

## 1. Éléments actifs dans cette archive

Le preset définit `WAVY_PLANTS`, avec `WAVY_STRENGTH = 1.0` et `WAVY_SPEED = 1.0`.

Le fichier `shaders/world0/shadow.vsh` contient une fonction de déplacement des plantes et des conditions qui sélectionnent différents types de géométrie végétale : herbe, saplings, vignes et géométrie végétale attachée au sol ou au plafond.

La déformation est limitée par une distance proche de la caméra (condition sur la longueur de position inférieure à 24 unités dans ce passage). La fonction tient compte du pivot/base de la géométrie pour ne pas déplacer uniformément toute la plante.

## 2. Limite de ce que prouve le fichier consulté

La recherche effectuée a trouvé l'utilisation explicite de `WAVY_PLANTS` dans la passe d'ombre `world0/shadow.vsh`. Ce constat suffit à décrire la déformation des éléments végétaux dans cette passe, mais ne permet pas, à lui seul, d'affirmer que chaque passe de géométrie visible applique exactement la même déformation avec les mêmes paramètres.

Il faut éviter de promettre une synchronisation parfaite des feuilles visibles et de leurs ombres sans vérifier le chemin de rendu complet.

## 3. Déformation pivot-aware

La routine distingue des éléments qui poussent depuis le sol, depuis un plafond ou depuis un point dans l'air. Elle utilise notamment les coordonnées de texture et la normale pour décider quelle partie de la géométrie peut bouger.

L'idée est importante : si une plante est déplacée uniformément, son point d'attache se détache du sol. En déplaçant surtout les parties hautes et libres, on obtient une oscillation plus crédible.

Une animation réussie doit donc séparer :
- la racine qui reste ancrée ;
- la tige qui se courbe ;
- les feuilles ou extrémités qui amplifient le mouvement ;
- la réponse différente selon l'orientation de la plante.

## 4. Environnements de biome

La macro `PER_BIOME_ENVIRONMENT` est active. Plusieurs catégories environnementales sont déclarées :
- marais ;
- jungle ;
- forêt sombre ;
- tempêtes de neige ;
- tempêtes de sable.

Ces branches interviennent dans les calculs d'ambiance et de brouillard. Les couleurs et densités d'air peuvent donc varier selon la zone, au lieu de traiter toute la dimension comme un unique environnement.

### Saisons : désactivées dans ce preset

La macro `Seasons` est commentée dans `settings.glsl`. Des paramètres ou morceaux de code saisonniers peuvent exister, mais les saisons ne sont pas activées par ce réglage.

Ne pas affirmer que cette archive active un cycle saisonnier complet. La météo journalière et les environnements de biome, eux, sont des systèmes séparés.

## 5. Équivalent Roblox

Pour l'herbe native de Terrain, Roblox permet une animation de végétation liée au vent global. Le moteur peut gérer le balancement des brins sans script qui déplace chaque brin individuellement.

Pour les modèles végétaux personnalisés :
- utiliser des animations préconstruites ou des bones lorsqu'un mesh est conçu pour cela ;
- réserver les mouvements les plus visibles aux feuilles et tiges fines ;
- garder les troncs et racines stables ;
- regrouper les végétaux proches ;
- réduire les détails et l'animation lointaine.

Une déformation de sommet libre comme dans un shader GLSL ne se remplace pas automatiquement par une simple boucle Luau. Il faut choisir un système Roblox réellement disponible pour l'asset.

## 6. Recommandations LastDawn

Pour un monde voxel/pixel détaillé :
- le mouvement doit rester subtil ;
- les buissons et herbes peuvent osciller légèrement ;
- les arbres massifs ne doivent pas se balancer comme des tiges ;
- les branches secondaires peuvent recevoir un mouvement plus faible et décalé ;
- le vent peut varier selon le biome, la météo et la hauteur ;
- les animations ne doivent pas brouiller la silhouette des bâtiments ou des routes.

Aldenord doit rester lisible depuis les plateaux et les remparts. Une végétation trop animée peut créer du bruit visuel et accentuer le coût GPU.

## 7. Architecture Luau possible

La logique de vent devrait être centralisée. On peut définir un état serveur ou partagé du vent (direction, intensité, profil météo) et ne faire varier les détails visuels que localement.

Pour une animation de modèles personnalisés, préférer des rigs de bones prévus pour la déformation. Ne pas lancer un script par feuille ou par herbe.

Pseudo-code de gestion d'état :

    WindState = {
        Direction = Vector3,
        Strength = number,
        Gust = number,
        Profile = string
    }

Le client convertit ensuite cet état en animation adaptée à chaque type de végétation. Cette architecture est une proposition pour LastDawn, pas une fonction constatée dans Bliss.

## 8. Sources Bliss et Roblox

Bliss :
- `shaders/lib/settings.glsl` — WAVY_PLANTS et options de biome ; Seasons commenté.
- `shaders/world0/shadow.vsh` — routine `calcMovePlants` et déplacement de géométrie végétale dans la passe d'ombre.
- `shaders/lib/climate_settings.glsl` — modificateurs d'environnement de biome.

Roblox :
- [Terrain environment](https://create.roblox.com/docs/parts/terrain) — herbe et vent global.
- [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace) — environnement global.

## 9. Pages liées

- [Météo](../01-Meteo/README.md)
- [Nuages volumétriques](../02-Nuages-Volumetriques/README.md)
- [Pipeline et performance](../11-Pipeline-et-Performance/README.md)
