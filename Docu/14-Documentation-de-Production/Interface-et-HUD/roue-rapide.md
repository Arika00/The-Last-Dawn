---
title: "Roue rapide"
category: "Production"
status: "proposition"
source: "Travail de production de l'interface (maquettes HTML et Framer)"
---

# Roue rapide

> Statut : spécification issue de maquettes. Elle n'est pas encore implémentée dans le jeu.

## Principe

La roue s'ouvre en maintenant **Tab**, **en jeu uniquement** (jamais dans le menu d'inventaire). Pendant son ouverture, le monde derrière est flouté, pas assombri. On vise un segment à la souris et on relâche Tab pour valider. La référence d'usage est la roue d'objets d'un jeu comme Red Dead Redemption 2 : se soigner ou boire une potion en plein combat.

## Deux onglets

Les onglets sont de même taille. Les pages se changent avec **E** et **A**.

### Principal (6 segments)

Dans le sens des aiguilles d'une montre depuis le haut :

1. Lanterne
2. Arme équipée en main droite
3. Arme équipée en main gauche (bouclier, ou vide)
4. Appeler le cheval
5. Potion de soin
6. Potion de mana

La roue ne sert **pas** à changer d'arme dans le sac : elle sort les armes déjà équipées dans les emplacements de main.

Règles des armes :

- une arme à une main occupe un emplacement, l'autre reste vide ou porte un bouclier ;
- une arme à deux mains occupe les deux emplacements (un seul segment) ;
- l'arc est une arme à deux mains qui accepte en plus une dague, et seulement une dague.

### Cheval

Onglet actif seulement quand le joueur est sur sa monture ou à côté. Il permet de prendre ou de sortir des objets de la monture. Exemple : une lanterne attachée au cheval dans la personnalisation donne un segment pour l'allumer. Le contenu précis est à définir ; les maquettes proposaient lanterne de selle, sacoches et arme rangée à la selle.

## Centre de la roue

Il affiche le nom de l'objet visé, son type et des caractéristiques compactes en une ligne (pas de barres de statistiques), plus l'indication « Relâcher Tab ». Les objets sont montrés en 3D.

## Style

Segments sombres séparés par de fins écarts, cœur plus clair, sélection marquée par un arc ambre (`#a66e38`). Voir [Direction artistique de l'interface](direction-artistique-interface.md).

## À arbitrer

Le devblog du 2 décembre associe l'inventaire à Tab. Cette spécification réserve Tab maintenu à la roue et prévoit I, J, K pour les onglets du menu : voir [Suivi et à faire](suivi-et-a-faire.md).

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
