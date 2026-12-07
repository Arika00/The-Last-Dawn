---
title: "HUD en jeu"
category: "Production"
status: "mixte"
source: "Travail de production de l'interface (Roblox Studio)"
---

# HUD en jeu

Le HUD en jeu reste volontairement léger : l'écran doit rester dégagé, le texte fin est réservé aux menus. Les informations vitales sont regroupées dans un coin, autour de la mini-carte.

## Disposition actuelle

- **Bas droite :** la mini-carte, avec au-dessus, en arc, les icônes rondes de vie, de mana et, une fois à cheval, de la monture. Voir [Mini-carte](minicarte.md).
- **Anciens éléments retirés de l'affichage pour l'instant :** les barres de vie et de mana (bas centre) et les quatre losanges de sorts (bas gauche).
- **Endurance du joueur :** la jauge existante n'a pas été modifiée.
- **Inventaire :** non modifié (voir [Menu et inventaire](menu-et-inventaire.md)).

## Icônes rondes (script `HudRonds`)

Chaque icône est un disque noir bordé d'un anneau blanc ; l'anneau indique la valeur et se vide dans le sens des aiguilles d'une montre, à partir du haut. Le dessin est net (image de 128 px réduite à l'affichage), tout en blanc.

| Icône | Données lues | Affichage |
|---|---|---|
| Cœur | Santé du personnage | Toujours visible. Vie basse : l'icône pulse doucement, sans changer de couleur. |
| Goutte | Attributs `Mana` et `MaxMana` du personnage | Toujours visible. |
| Éclair dans un fer à cheval | Endurance de la monture | Visible seulement monté, avec un fondu. |
| Cœur dans un fer à cheval | Vie de la monture | Visible seulement monté, avec un fondu. |

La monture est détectée sur le modèle portant l'étiquette `EquusHorse`, appartenant au joueur (`OwnerUserId`) et marqué `Ridden`.

## Vie et endurance de la monture

Ces valeurs n'existaient pas dans le jeu. Le script serveur `HorseVitals` pose, sur chaque monture, quatre attributs : `HorseHealth`, `HorseMaxHealth`, `HorseStamina`, `HorseMaxStamina`. Les valeurs actuelles (80 sur 100 de vie, 60 sur 100 d'endurance) sont **des valeurs de test** à remplacer par les vrais systèmes.

## Réglages

- **Taille :** proportionnelle à la mini-carte (environ 14 % de son diamètre) et modulée par le réglage « VIE / MANA » du menu Paramètres.
- **Position :** l'angle de départ de l'arc, l'écart avec la mini-carte et l'espacement sont des constantes en tête du script.

## Éléments désactivés, non supprimés

Les scripts `HudBarres` (barres) et `HudLosanges` (losanges de sorts) sont désactivés, pas supprimés. Leurs versions d'origine sont conservées dans `ServerStorage.Sauvegardes.avant_hud_rdr2`.

## À vérifier

- Le comportement avec la vraie mise en selle (le test a utilisé un faux cheval).
- Si `HudLosanges` gérait aussi les touches des sorts et de la potion rapide : à confirmer avant de le retirer définitivement.

---

## Pages de la même catégorie

- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
