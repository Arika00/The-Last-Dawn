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

## 1. Système de construction confirmé

- [x] **Architecture voxel : les blocs et les constructions suivent une grille 128×128.**
- [ ] Définir précisément ce que représente le 128×128 : dimensions d'une zone de travail, résolution/grille d'un bloc, ou autre unité du système.
- [ ] Définir la taille physique d'une cellule voxel en studs Roblox et son équivalent en mètres.
- [ ] Définir si les dimensions des bâtiments doivent être des multiples stricts de la cellule ou si certaines pièces peuvent utiliser des fractions.

> [!warning] Ne pas confondre
> La grille voxel 128×128 décrit le système de construction annoncé pour le jeu. Elle ne signifie pas automatiquement que toutes les textures sont en 128×128 pixels. La résolution des textures reste une question séparée.

## 2. Conséquences pour la conception d'Aldenord

Tant que les unités exactes ne sont pas définies, les points suivants sont des principes de travail, pas encore des dimensions validées :

- Concevoir les maisons, murs, tours, arches, escaliers et toitures à partir d'une grille commune.
- Vérifier que les largeurs de rues et les passages restent compatibles avec cette grille.
- Éviter les petits décalages arbitraires qui créent des raccords incohérents entre bâtiments.
- Prévoir des modules réutilisables (murs, angles, fenêtres, poutres, toits, escaliers) sans rendre les maisons identiques.
- Adapter les techniques observées chez les builders Minecraft au système voxel du jeu et aux contraintes de Roblox, plutôt que reproduire leurs constructions à l'identique.
- Tester les silhouettes et la lecture des volumes à distance, à hauteur du joueur et en vue plongeante.

## 3. Échelle et dimensions à clarifier

- [ ] Ancienne référence du vault : personnage de 180 cm = 5,25 studs.
- [ ] Une réduction de 20 % avait aussi été évoquée ; elle n'est pas considérée comme validée ici.
- [ ] Convertir la grille voxel en studs seulement après avoir défini l'unité de base.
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

- Que représente exactement le « 128×128 » dans le système voxel ?
- Quelle est la taille d'une cellule en studs ?
- Le personnage de référence fait-il toujours 5,25 studs pour 180 cm ?
- La réduction de 20 % s'applique-t-elle à toute la ville ou à certains éléments ?
- Les textures pixel art sont-elles également en 128×128, ou ont-elles leurs propres résolutions ?

## Règles proposées (à valider avant [[Décisions validées]])

- La grille voxel 128×128 est la référence de conception des blocs et des constructions.
- Aucune conversion en studs ni dimension définitive ne sera imposée avant clarification de l'unité de la grille.
- La résolution des textures sera définie indépendamment de la grille voxel.
- Toute référence issue des vidéos des builders sera analysée puis adaptée à la grille et aux contraintes Roblox.
