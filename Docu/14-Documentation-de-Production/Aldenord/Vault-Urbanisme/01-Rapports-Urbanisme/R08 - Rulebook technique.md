---
title: R08 - Rulebook technique
tags:
  - aldenord
  - rapport
  - technique
statut: en cours, à valider
date: 2026-11-26
---

# R08 - Rulebook technique

Retour : [[00 - Index]] | Précédent : [[R07 - Quartiers et fonctions]]

> [!abstract] Objectif
> Définir les contraintes de construction qui permettent de passer des références visuelles (notamment les builders Minecraft suivis) à une ville cohérente, construite dans Blender puis intégrée à Roblox.

## 1. Niveau de réalisme et langage visuel confirmé

- [x] **The Last Dawn vise un voxel nettement plus réaliste que Minecraft et Vintage Story.**
- [x] La comparaison avec Minecraft et Vintage Story décrit une progression du réalisme visuel et architectural, pas une résolution technique de 128×128.
- [ ] Définir séparément les contraintes techniques réelles du système de construction voxel (taille des cellules, unités Roblox, modularité, etc.).

> [!important] Principe directeur
> **Le voxel est notre technique de construction, pas notre limite de réalisme.** Les blocs et volumes doivent permettre de créer une architecture médiévale crédible, avec des proportions, des détails, des matériaux et des irrégularités convaincants. Éviter l'aspect trop cubique ou simplifié associé à Minecraft.

## 2. Conséquences pour la conception d'Aldenord

La direction recherchée implique notamment :

- Des proportions architecturales crédibles : hauteurs d'étages, épaisseur des murs, dimensions des ouvertures et volumes des toitures.
- Des façades riches et structurées, sans répétition mécanique des mêmes modules.
- Des matériaux lisibles et travaillés : pierre, bois, torchis et couvertures, avec variations, usure et imperfections.
- Des constructions qui paraissent réellement bâties et habitées, plutôt que simplement assemblées à partir de cubes.
- Des silhouettes et des volumes convaincants à hauteur du joueur, à distance et en vue plongeante.
- Adapter les références de builders Minecraft à l'ambition visuelle de The Last Dawn : retenir leurs méthodes de composition et de construction, sans reprendre leur niveau de simplification.
- Garder en tête les contraintes de Roblox et les performances, notamment sur mobile.

## 3. Échelle et dimensions à clarifier

- [ ] Ancienne référence du vault : personnage de 180 cm = 5,25 studs.
- [ ] Une réduction de 20 % avait aussi été évoquée ; elle n'est pas considérée comme validée ici.
- [ ] Définir les unités et dimensions techniques du système voxel avant de fixer les gabarits.
- [ ] Recalculer ensuite les largeurs des rues du [[R02 - Hiérarchie des rues]], les hauteurs d'étages et les dimensions des portes.

## 4. Direction visuelle déjà demandée

- [ ] Textures pixel art : ancienne contrainte notée dans le vault, résolution exacte à confirmer séparément de la grille voxel.
- [ ] Aucune texture Roblox par défaut.
- [ ] Aucun reflet ou matériau brillant non souhaité.
- [ ] Pierre jamais trop propre : usure, relief et contraste obligatoires.
- [ ] Dégradé d'usure en bas des murs, sans plâtre ; ancien ajout souhaité pour les maisons.
- [ ] Palette sombre, désaturée et usée ; éviter les couleurs trop vives.
- [ ] Conserver une lecture claire des volumes malgré le style pixel/voxel.

## 5. Pipeline de production

1. Recherche et références visuelles.
2. Rapport d'analyse et propositions de règles.
3. Validation des règles avec le créateur.
4. Plan d'implantation et gabarits sur la grille.
5. Construction dans Blender.
6. Vérification des dimensions, raccords, silhouettes et performances.
7. Validation sur rendu.
8. Import et test dans Roblox.

- [ ] Les fichiers de travail doivent rester sur le lecteur D: (ancienne contrainte du vault).
- [ ] Vérifier les performances sur téléphone ; l'objectif de 60 FPS est mentionné dans [[R05 - Le wow cinématique]].

## 6. Questions ouvertes

- Quelles sont les dimensions techniques réelles du système voxel ?
- Quelle est la taille d'une cellule en studs ?
- Le personnage de référence fait-il toujours 5,25 studs pour 180 cm ?
- La réduction de 20 % s'applique-t-elle à toute la ville ou à certains éléments ?
- Les textures pixel art sont-elles également en 128×128, ou ont-elles leurs propres résolutions ?

## Règles proposées (à valider avant [[Décisions validées]])

- Le niveau de réalisme visuel et architectural visé est supérieur à celui de Vintage Story, lui-même plus réaliste que Minecraft.
- Aucune dimension technique de grille ou de cellule voxel n'est considérée comme validée à ce stade.
- La résolution des textures sera définie indépendamment de la grille voxel.
- Toute référence issue des vidéos des builders sera analysée puis adaptée à la grille et aux contraintes Roblox.
