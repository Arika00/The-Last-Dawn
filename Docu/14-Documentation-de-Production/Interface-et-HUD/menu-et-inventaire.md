---
title: "Menu et inventaire"
category: "Production"
status: "proposition"
source: "Travail de production de l'interface (maquettes HTML et Framer)"
---

# Menu et inventaire

> Statut : spécification issue de maquettes. L'inventaire actuel du jeu n'a pas été modifié et reste tel quel pour le moment.

## Structure

- Une **barre de trois onglets de même taille**, collée au cadre : Inventaire, Cheval, Journal. Touches proposées : I, J, K. La carte s'ouvre avec « , ».
- La vie, le mana et la carte restent hors du menu.
- Le monde derrière est flouté, pas assombri.

## Onglet Inventaire / Équipement

- **Équipement à gauche :** casque, plastron, gants, bottes, un emplacement de dos (cape ou sac à dos), main gauche, main droite. Les emplacements sont **des icônes seules**, sans libellé, avec une icône fantôme pour indiquer ce que l'emplacement attend.
- **Aperçu du personnage** au centre de l'équipement.
- **Sac à droite :** grille d'emplacements fixes, avec poids porté, charge maximale et mobilité qui baisse en cas de surcharge.
- **Détail de l'objet** sous la grille : nom, type, poids, description.
- Quantités affichées par un petit chiffre dans le coin de l'emplacement, sans pastille blanche.

## Règles des armes

Identiques à celles de la [roue rapide](roue-rapide.md) : une main = un emplacement, deux mains = les deux, l'arc accepte une dague.

## Objets en jeu

Les objets sont des **rendus 3D en couleur** dans l'inventaire (par exemple via des cadres de visualisation 3D). Les icônes des maquettes ne sont que des remplaçants.

## Menus de test existants

Les menus d'administration F2 (`/admin`) et F3 (`/perso`) servent aux tests et ne sont pas à refaire. Exigence : un objet donné avec `/admin` doit arriver correctement dans le nouvel inventaire.

## Contraintes d'interface

Style : voir [Direction artistique de l'interface](direction-artistique-interface.md). Éviter l'aspect « interface générée » : des cases trop parfaites, la même police partout, des icônes de pack générique.

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
