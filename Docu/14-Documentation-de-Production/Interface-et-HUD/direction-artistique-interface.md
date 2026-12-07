---
title: "Direction artistique de l'interface"
category: "Production"
status: "mixte"
source: "Travail de production de l'interface : analyse de références et décisions"
---

# Direction artistique de l'interface

## Références

Deux jeux servent de références, pour des raisons différentes.

- **Red Dead Redemption 2 :** HUD adaptatif (les jauges se cachent quand elles ne servent pas), mini-carte ronde en bas à gauche, roue maintenue avec monde flouté et détail de l'objet visé au centre, menus plats à peu de niveaux, séparation entre une police de titre marquée et une police de lecture calme.
- **Crimson Desert :** sérieux visuel, grille d'inventaire dense, HUD réduit à un coin de l'écran, barre de commandes en bas. Son ergonomie est jugée complexe par une partie de la presse : on garde l'ambiance, pas la profondeur des menus.

Les mesures ci-dessous ont été relevées sur des captures d'écran des deux jeux. Ce sont des ordres de grandeur, pas des valeurs officielles.

| Élément | Ordre de grandeur |
|---|---|
| Panneau d'inventaire (RDR2) | environ 27 % de la largeur et 81 % de la hauteur de l'écran |
| Case d'inventaire | environ 9 % de la hauteur de l'écran, écart d'environ 6 px entre cases sur un écran de 1080 px de haut |
| Mini-carte | environ 27 % de la hauteur de l'écran |
| Marges aux bords de l'écran | 2,5 à 3,5 % |
| Roue | environ 59 % de la hauteur de l'écran, cœur environ 39 % |

## Principes de placement

- Garder une marge de sécurité d'environ 5 % au bord de l'écran.
- Réserver la périphérie à des éléments gros, contrastés et simples ; le texte dense va dans les menus.
- Un HUD regardé une fraction de seconde en combat est plus aéré qu'un menu.
- Cacher plutôt que rapetisser.

## Décisions de style

- **Palette de travail :** charbon `#171917` (fond), fer sombre `#292B28` (panneaux et cases), pierre `#77766C` (texte secondaire), ivoire `#C2BBA7` (texte et icônes). Sélection en ambre `#a66e38`, proche d'un bronze patiné.
- **Typographie (maquettes) :** petites capitales pour les catégories (Alegreya SC), police de lecture sobre (Alegreya Sans), serif élégante pour les noms d'objets (EB Garamond). Une hiérarchie, pas une seule police partout.
- **Flou :** le monde derrière un menu ou la roue est flouté, jamais assombri.
- **Objets :** rendus 3D en couleur ; les icônes dessinées ne sont que des remplaçants.
- **Identité :** éviter l'aspect « interface générée ». L'identité vient des objets et des illustrations, pas d'un empilement de rectangles noirs à traits blancs.

## Rendus

- **HUD et mini-carte :** rendu net (anti-crénelé), sans pixel art.
- **Carte plein écran :** rendu pixelisé volontaire, avec un niveau de qualité constant à tous les zooms.

## Directions écartées

- Pixel art pour les icônes du HUD.
- Textures de bois ou de cuir sur les panneaux de l'interface.
- Violet sur les emplacements d'équipement.
- Bâtiments blancs sur les cartes (corrigé, voir [Mini-carte](minicarte.md)).
- Une première maquette jugée trop générique.

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
