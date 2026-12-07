---
title: "Suivi et à faire — interface"
category: "Production"
status: "mixte"
source: "Travail de production de l'interface"
---

# Suivi et à faire — interface

## Terminé

- Icônes rondes de vie et de mana, avec icônes de la monture visibles seulement monté ([HUD en jeu](hud-en-jeu.md)).
- Mini-carte déplacée en bas à droite, contour noir fin, repères alignés sur N, E, S, W.
- Rendu de la mini-carte en vue inclinée avec ombres ([Mini-carte](minicarte.md)).
- Couleurs réelles des bâtiments sur la mini-carte et la carte plein écran.
- Cache de la carte plein écran : relevé en arrière-plan, ouverture instantanée, qualité constante au zoom ([Carte plein écran](carte-plein-ecran.md)).

## À faire ensuite

- **Brouillard d'exploration doux :** la carte montre ce qui a été parcouru ; autour du joueur et de ce qui est connu, le brouillard laisse deviner un peu de terrain, sans grand bloc noir. La progression devra être sauvegardée.
- **Zoom de la mini-carte à cheval.**
- **Marqueur de la monture** sur la carte.
- **Noms de quartiers** sur la carte plein écran, visibles en zoomant.
- **Vraies valeurs** de vie et d'endurance de la monture, à la place des valeurs de test.

## Gardé de côté

- Zone teintée du front des Terres Oubliées (la carte n'est pas terminée).
- Marqueurs de quête avec zone de recherche floue (dépend des quêtes).
- Marqueurs partagés avec le groupe (demande d'abord un système de groupe, pas encore fait).

## Écarté

- Lieux ajoutés automatiquement à la carte : le contenu n'existe pas encore.
- Itinéraire jusqu'à un marqueur : il n'y a pas encore de routes.
- Voyage rapide depuis la carte : à la place, des charrettes avec un conducteur qui emmène le joueur directement.

## En pause

- Menu diégétique par grimoire ([Grimoire en jeu](grimoire-en-jeu.md)).
- Refonte de l'inventaire ([Menu et inventaire](menu-et-inventaire.md)) : l'inventaire actuel n'est pas modifié pour le moment.
- Roue rapide ([Roue rapide](roue-rapide.md)) : spécifiée, pas implémentée.

## Points à arbitrer

- **Touche Tab :** le devblog du 2 décembre place l'inventaire sur Tab ; la roue rapide utilise Tab maintenu et le menu I, J, K.
- **Menu pause :** le devblog du 2 décembre envisage un ordre de navigation (carte, personnage, journal, paramètres) à rapprocher des onglets prévus ici.
- **Grimoire et lore :** le grimoire est remis après l'admission à la Guilde.

## À vérifier

- Effet du relevé de la carte sur les images par seconde, y compris sur téléphone (objectif de 60 FPS d'Aldenord).
- Test des marqueurs de la mini-carte avec un vrai marqueur.
- Tache sombre (cases sans relevé) vue sur un toit.
- Rôle exact de `HudLosanges` avant suppression définitive.
- Une erreur du moteur météo (texture vide) est apparue dans la console pendant les tests ; elle n'est pas liée à l'interface.

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
