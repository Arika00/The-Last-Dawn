---
title: "Rulesbook — construction d'Aldenord"
category: "Production"
status: "mixte"
source: "LastDawn_World_Archive_v0.4.html"
---

# Rulesbook — construction d'Aldenord

Ce document est la référence de production pour concevoir Aldenord. Il doit être consulté à chaque étape de planification, de modélisation et d'intégration dans Roblox. Il concerne **la ville uniquement** : ne pas étendre automatiquement le périmètre aux campagnes, routes lointaines ou autres éléments de l'île.

## 1. Identité non négociable

- Aldenord est une **ville-refuge tharvène**.
- Ce n'est ni une capitale ni un village.
- Elle se situe à l'extrême nord de la carte, sur l'île septentrionale.
- Une chaîne de montagnes protège la ville et doit être prise en compte dans sa silhouette et son implantation.
- Aldenord est le hub principal du jeu et le point de départ du joueur.
- La palette de matériaux acceptée comprend le crépi blanc, les tuiles orange et l'ardoise grise, en cohérence avec une identité tharvène marron / vert.

## 2. Une ville, pas un décor de forteresse

Aldenord doit donner l'impression d'un lieu habité et fonctionnel. La défense compte, mais la ville ne doit pas être composée uniquement de murs, de tours et de casernes. Son tissu urbain doit laisser une place lisible aux logements, commerces, ateliers, espaces collectifs et services.

La différence entre quartiers doit être visible dans les volumes, les matériaux, l'entretien, la densité et la qualité des espaces. La richesse doit se lire dans l'architecture sans transformer chaque quartier en caricature.

## 3. Ordre de conception obligatoire

Ne pas commencer par modéliser une grande quantité de maisons isolées. Le travail suit cet ordre :

1. **Emprise urbaine :** définir la forme générale de la ville et son rapport à la chaîne de montagnes, sans dessiner le reste de l'île.
2. **Défenses et accès :** déterminer les portions de murs, portes, tours et points de contrôle réellement nécessaires.
3. **Axes et places :** tracer les rues principales, les liaisons entre portes et centre, puis les places et passages secondaires.
4. **Quartiers :** organiser les zones résidentielles, commerciales, artisanales, civiques et de services.
5. **Gabarits :** fixer les hauteurs, largeurs de rue, densités, alignements et silhouettes dominantes.
6. **Bâtiments uniques :** placer les édifices qui structurent le plan et les fonctions du hub.
7. **Maisons et boutiques :** remplir les quartiers avec des familles de modèles réutilisables.
8. **Détails :** ajouter mobilier, enseignes, végétation urbaine, accessoires et traces de vie après validation des performances.

Toute modification majeure d'un axe ou d'un quartier doit être répercutée sur le plan général avant de multiplier les assets.

## 4. Implantation des commerces et ateliers

- Les commerces ordinaires doivent être visibles sur les axes fréquentés, notamment entre les accès de la ville et ses espaces centraux.
- Les boutiques-ateliers peuvent occuper le rez-de-chaussée de maisons de ville lorsque leur activité s'y prête.
- Les activités bruyantes, dangereuses ou salissantes — par exemple forge et tannerie — doivent être placées dans des zones adaptées, avec accès de service et gestion des nuisances.
- Les commerces ne doivent pas tous être des bâtiments autonomes : intégrer certains commerces aux bâtiments mixtes permet de densifier la ville sans multiplier inutilement les volumes.

## 5. Fonctions à envisager, sans obligation de tout construire

La liste ci-dessous est une réserve de fonctions possibles, pas une liste de bâtiments déjà validée ni un engagement à tous les construire :

- hall commun tharvène ;
- grenier surélevé ou bâtiment de réserves ;
- antenne ou bâtiment de la Guilde ;
- lieu lié aux grimoires et à leur échange ;
- armurerie ;
- portes, tours et système d'alerte sonore ;
- borne commune et bosquet de mémoire ;
- auberge ou maison d'accueil ;
- puits et points d'eau ;
- moulin si son fonctionnement est cohérent avec l'implantation urbaine ;
- infirmerie ;
- ateliers et boutiques ;
- logements de densités et de niveaux de richesse variés.

Le plan final devra sélectionner les fonctions utiles au gameplay et à la lecture de la ville. Il ne faut pas ajouter un bâtiment uniquement parce qu'il figure dans cette liste.

## 6. Cohérence architecturale

- Le cœur visuel doit rester tharvène : bois épais, pierre sombre, volumes robustes, halls communs et détails liés aux coutumes proposées.
- Le crépi blanc, les tuiles orange et l'ardoise grise sont acceptés ; ils doivent être distribués de façon cohérente plutôt qu'appliqués uniformément à toutes les façades.
- Les bâtiments d'un même quartier partagent une logique de matériaux et de gabarits, mais ne doivent pas être des copies strictes.
- La diversité doit venir de plusieurs silhouettes et plans de maisons, de variations de façade, d'extensions, d'étages, de toitures et d'usages, pas uniquement de changements de couleur.
- Les signes culturels proposés — branches nouées, bornes à encoches, arbres de mémoire — doivent être utilisés avec intention et sans surcharge décorative.

## 7. Performance Roblox : cible mobile

**Objectif de production : viser 60 FPS sur téléphone.** C'est une cible à mesurer et à optimiser, pas une garantie universelle sur tous les appareils. Le téléphone minimal de référence et les budgets chiffrés restent à choisir.

Les maisons actuelles peuvent atteindre environ 40 000 faces pour les versions les plus détaillées. Ce niveau de détail ne doit pas être considéré comme le standard à répéter dans toute la ville. Chaque famille de bâtiments devra être conçue avec plusieurs niveaux de détail et une version adaptée à la distance.

Règles de travail :

- privilégier un nombre limité de modèles uniques réutilisés intelligemment ;
- éviter de multiplier les MeshParts et objets décoratifs indépendants sans bénéfice visuel clair ;
- mutualiser les éléments répétitifs et utiliser des textures/variations de matériaux lorsque cela suffit ;
- réserver les détails géométriques coûteux aux bâtiments proches et aux points d'intérêt ;
- concevoir des versions simplifiées pour les bâtiments vus de loin ;
- réduire ou supprimer les détails intérieurs qui ne sont jamais visibles ;
- limiter les objets animés, effets, lumières et ombres coûteux dans les zones denses ;
- organiser le contenu pour permettre le chargement progressif et ne pas afficher inutilement toute la ville à pleine qualité ;
- tester régulièrement sur un vrai téléphone de référence, pas seulement dans Studio sur PC.

Ne pas fixer de plafond arbitraire de faces, de MeshParts ou de bâtiments avant d'avoir une première zone représentative et des mesures avec les outils de profilage Roblox. Le budget sera établi à partir de tests reproductibles : caméra dans une rue dense, place centrale, intérieur chargé et vue d'ensemble.

## 8. Validation d'une étape

Une étape n'est validée que si :

1. elle respecte l'identité et le rôle d'Aldenord ;
2. elle s'intègre au plan urbain global ;
3. elle n'introduit pas de bâtiments ou détails redondants sans raison ;
4. elle reste lisible à l'échelle du joueur ;
5. elle est testée en performance sur le matériel mobile de référence ;
6. ses règles réutilisables sont documentées avant de produire les variantes en série.

## 9. Décisions encore ouvertes

- dimensions et forme précises de la ville ;
- tracé des murs, nombre de portes et relation exacte avec le relief montagneux ;
- nombre et nom des quartiers ;
- densité de population et place d'éventuels réfugiés d'autres cultures ;
- nombre de bâtiments uniques et nombre d'instances de chaque famille ;
- présence et statut exact de la Guilde à Aldenord ;
- emplacement du service de grimoires ;
- téléphone minimal de référence et budgets de performance mesurés.

Tant que ces points ne sont pas décidés, les propositions de plan et les listes de bâtiments doivent rester modifiables.

---

## Pages de la même catégorie

- [Notes de production Roblox](../Roblox/roblox.md)
