---
title: "Notes de production Roblox"
category: "Production"
status: "mixte"
source: "LastDawn_World_Archive_v0.4.html"
---

# Notes de production Roblox

Ce wiki sert aussi de documentation de référence pour la production du jeu Roblox **LastDawn**. Le développement utilise **Luau**.

## Le lore doit soutenir le gameplay

Les systèmes visibles dans le jeu doivent avoir une explication simple dans l'univers :

- **Choix de première arme :** l'armurerie du village est un lieu réel de l'introduction.
- **Tutoriel de mouvement et de combat :** il est intégré à la défense du village.
- **Vie et mana :** les ressources sont introduites pendant la séquence jouable.
- **Aide aux civils :** le joueur découvre son rôle de garde avant d'être aventurier.
- **Défaite face à une créature gigantesque :** montre une menace hors de portée du personnage.
- **Réveil dans la Guilde :** marque le passage vers la boucle principale du jeu.
- **Grimoire :** remis après admission et évaluation d'aptitude.
- **Reroll :** réalisé par échange roleplay auprès d'un PNJ spécialisé.

## Ne pas laisser le lore contredire les systèmes

Si le grimoire transmet l'affinité, l'interface ne doit pas prétendre que le joueur est né avec cette affinité, sauf si cette règle change.

Si la Guilde est indépendante mais négocie avec les dirigeants, elle ne doit pas être présentée comme dirigeant toutes les villes.

Si les forteresses se disputent les ressources, les quêtes et les contrats peuvent refléter ces intérêts divergents.

Si les monstres existaient avant la catastrophe, les bestiaires et les dialogues historiques doivent reconnaître leur présence ancienne.

## Référence pour une IA de développement

Toute IA qui utilise ce wiki doit :

1. Traiter les pages portant le statut canon comme la vérité de référence.
2. Ne pas promouvoir les propositions en canon sans instruction explicite.
3. Préserver les mystères et ne pas inventer leur résolution.
4. Distinguer le lore des besoins techniques Roblox.
5. Demander une clarification uniquement lorsqu'une décision non définie bloque réellement l'implémentation ; sinon, proposer une solution clairement étiquetée.
6. Utiliser Luau pour les scripts Roblox lorsque le langage est requis.


## Aldenord : objectif de performance mobile

La ville principale doit viser **60 FPS sur téléphone**. Cet objectif doit être vérifié par des mesures sur un appareil mobile de référence ; il ne constitue pas une garantie sur tous les téléphones. Les modèles de maisons les plus détaillés peuvent atteindre environ 40 000 faces : ils ne doivent pas être répétés tels quels dans toute la ville. Le rulesbook d'Aldenord définit les principes de réutilisation, de niveaux de détail, de chargement et de profilage. Les budgets chiffrés restent à établir à partir de tests.

---

## Pages de la même catégorie

- [Rulesbook — construction d'Aldenord](../Aldenord/regles-ville.md)
