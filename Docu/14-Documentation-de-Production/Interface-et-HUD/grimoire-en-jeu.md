---
title: "Grimoire en jeu"
category: "Production"
status: "proposition"
source: "Travail de production de l'interface (Blender)"
---

# Grimoire en jeu

> Statut : piste mise en pause. Seul le modèle 3D d'une première version existe ; rien n'est branché dans le jeu.

## Idée

Rendre le menu diégétique : le personnage ouvre son grimoire et y voit son personnage et son équipement. À l'ouverture, la caméra passerait par-dessus l'épaule droite, avec le monde flouté. La roue rapide resterait en écran classique.

## Choix déjà faits

- Le livre est tenu dans la main gauche, ouvert face à la caméra.
- Le personnage reste immobile et la caméra est verrouillée pendant que le livre est ouvert.
- Couverture en cuir sombre usé, très sobre, sans ornement.
- Textures en 64 × 64.

## Modèle de première version

- Trois pièces : moitié gauche, moitié droite, dos. Origines sur la charnière, pour animer l'ouverture.
- Livre ouvert d'environ 2,6 × 1,6 studs pour 0,35 d'épaisseur ; un voxel de 0,117 stud (la moitié de celui des maisons).
- Pages en gradins, plus basses près du dos.
- Un atlas de 64 × 64 (cuir usé, papier ancien, garde, tranche des pages, dos) et une copie agrandie 8 fois pour garder des pixels nets si le moteur lisse les textures.
- Les pages sont volontairement vierges : le contenu viendra de l'interface posée dessus.

## Non fait

- État fermé et animation d'ouverture (le pivot des moitiés devra être placé au milieu de l'épaisseur).
- Import dans Roblox Studio et vérification de l'échelle (on part de 1 unité = 1 stud, comme pour le pack de maisons).
- Mouvement de caméra.

## À arbitrer avec le lore

La page [Notes de production Roblox](../Roblox/roblox.md) indique que le grimoire est remis après l'admission à la Guilde. Un menu qui passe entièrement par le grimoire devra tenir compte de ce moment du jeu.

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Suivi et à faire](suivi-et-a-faire.md)
