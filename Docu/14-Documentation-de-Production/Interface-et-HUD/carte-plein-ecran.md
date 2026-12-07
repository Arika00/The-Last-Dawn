---
title: "Carte plein écran"
category: "Production"
status: "mixte"
source: "Travail de production de l'interface (Roblox Studio)"
---

# Carte plein écran

La carte plein écran s'ouvre avec la touche « , » après un court geste de lecture du personnage. Elle est vue de dessus, avec le relief ombré, un grain léger et un rendu pixelisé.

## Tuiles et niveaux de détail

La carte est faite de tuiles de 64 × 64 cases. Le niveau de détail suit le zoom : les cases de la carte font toujours entre 3 et 6 pixels à l'écran. Au zoom maximum, une case vaut 1 stud ; en dézoomant, chaque case couvre 2, 4, 8… studs.

## Couleurs

Comme pour la mini-carte, les bâtiments utilisent les couleurs du module `ReplicatedStorage.HUD.MapColors` (voir [Mini-carte](minicarte.md)), ce qui a corrigé les bâtiments blancs.

## Cache de carte

Objectif : la carte se charge une fois, sans tuiles qui apparaissent une par une, et garde la même qualité à tous les zooms.

- **Relevé en arrière-plan :** 6 secondes après l'arrivée du joueur, le terrain est relevé par blocs de 64 × 64 studs dans un rayon de 720 studs, le plus proche d'abord, avec un budget de 5 ms par image carte fermée (3 ms carte ouverte).
- **Niveaux larges :** ils sont calculés par moyenne à partir du relevé au pixel près, au lieu d'un relevé séparé. Le rendu en dézoomant est donc doux, sans détail perdu au hasard.
- **Ouverture :** les tuiles couvertes par le cache s'affichent d'un coup. Seules les zones jamais relevées passent encore par le relevé progressif d'origine.
- **Mémoire :** plafond de 1 600 blocs, soit environ 50 Mo.
- **Blocs vides :** un bloc sans aucun point (monde pas encore chargé à cet endroit) est refait jusqu'à trois fois.

### Mesures de test

Dans l'éditeur, le relevé tourne à environ 70 000 rayons par seconde dans la ville. Environ 870 blocs étaient prêts après 30 secondes, et 24 tuiles visibles se sont affichées en environ une seconde à l'ouverture.

### Limites

- Le monde utilise le streaming (rayon cible d'environ 1 024 studs). Une zone trop éloignée du joueur n'est pas chargée et ne peut pas être relevée : la ville d'Aldenord, à plus de 1 000 studs du point d'arrivée, apparaît seulement quand le joueur s'en approche. La carte se remplit là où le joueur va et garde ce qu'elle a vu.
- Le cache ne se met pas à jour si le monde change en cours de partie ; il se reconstruit à chaque lancement.
- L'effet sur les images par seconde n'a pas été mesuré.

## À faire

Voir [Suivi et à faire](suivi-et-a-faire.md) : brouillard d'exploration doux, noms de quartiers, marqueur de la monture.

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Mini-carte](minicarte.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
