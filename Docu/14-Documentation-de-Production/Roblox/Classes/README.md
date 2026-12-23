---
title: "Système de classes (bêta)"
category: "Production"
status: "mixte"
source: "Studio, place 010, 23/12/2026"
---

# Système de classes (bêta)

Choix d'une classe liée à ses armes, puis progression par attributs. Aucun HUD pour l'instant. Tous les réglages sont dans `ReplicatedStorage.Classes.ClassesConfig`.

## Classes

| Classe | Armes | Coups propres |
|---|---|---|
| Chevalier | Épée d'armes | oui |
| Mercenaire | Grande épée nordique | oui |
| Berserker | 2 haches | oui |
| Assassin | 2 dagues | oui |
| Gardien | Lance et bouclier | oui |
| Briseur | Marteau de recrue | oui |
| Duelliste | Rapière | à faire |
| Flagellant | Goupillon | à faire |
| Archer | Arc nordique | à faire |
| Mage | Bâton de mage | à faire |

Les noms de classes sont provisoires. Une arme sans coups propres frappe comme à mains nues.

## Attributs

Niveau de 25 à 99, gardé séparément pour chaque classe. Le bonus indiqué est celui du niveau 99.

| Catégorie | Attributs |
|---|---|
| Puissance offensive | Force brute +12 % (coup imparable, coup en course), Dextérité +10 % (légères, coup dans le dos), Perforation +12 % (estoc), Puissance d'impact +20 % d'endurance retirée au blocage, Élan +3 % par coup d'affilée (3 max), Exécution* +12 % sous 30 % de vie |
| Technique martiale* | Enchaînement -6 % de coût par coup d'affilée (3 max), Riposte +15 %, Feinte -50 % de coût, Contre-attaque +15 %, Maîtrise technique (en attente des techniques de la touche A) |
| Défense* | Blocage -25 % de coût, Parade +15 d'endurance, Stabilité -12 % de recul et de déséquilibre, Robustesse -8 % de dégâts physiques, Ténacité -30 % de durée des entraves |
| Mobilité | Vitesse +8 % au sprint, Accélération +25 %, Agilité +12 % en latéral, Esquive -25 % de coût, Furtivité -25 % de distance de repérage par les PNJ |
| Condition physique | Vitalité +20 %, Endurance +20 %, Souffle +20 %, Résilience +30 %, Port de charge -40 % de pénalité |

\* Nom provisoire, absent de la demande d'origine.

Les bonus de dégâts s'additionnent et sont plafonnés à +25 %.

## Coût des points

| Niveau atteint | Coût par point |
|---|---|
| 26 à 50 | 1 |
| 51 à 70 | 2 |
| 71 à 80 | 3 |
| 81 à 90 | 5 |
| 91 à 95 | 8 |
| 96 à 99 | 12 |

Un attribut de 25 à 99 coûte 233 points. Pour la bêta, chaque classe démarre avec 100 points ; le gain de points en jeu reste à définir.

## Ce que voient les joueurs

- **Symbole** : niveau général de la classe (11 symboles). C'est la moyenne des catégories, pondérée par le profil de la classe.
- **Sceau** : rang du joueur (8 apparences). La façon de monter en rang reste à définir.
- Les niveaux chiffrés ne sont visibles que par les admins.

## Mécaniques protégées

Aucun attribut ne modifie la fenêtre de parade, la vitesse des attaques, la vitesse de changement de garde, l'invincibilité des esquives, la durée des étourdissements de parade ou les indicateurs adverses. Il n'y a ni critique aléatoire ni parade automatique.

## Commandes du chat

| Commande | Effet | Accès |
|---|---|---|
| `/classe [nom]` | Voir ou choisir sa classe | tous |
| `/ameliorer <attribut> [nombre]` | Dépenser des points | tous |
| `/attributs` | Voir les niveaux chiffrés | admin |
| `/points <n>` | Ajouter des points | admin |
| `/rang <1-8>` | Changer le sceau | admin |
| `/reinit` | Rendre tous les points de la classe | admin |

## Scripts

| Fichier | Emplacement dans Studio |
|---|---|
| `scripts/ClassesConfig.luau` | `ReplicatedStorage.Classes` |
| `scripts/ClassesRules.luau` | `ReplicatedStorage.Classes` |
| `scripts/ClassesServer.server.luau` | `ServerScriptService` |
| `scripts/ClassesMessages.client.luau` | `StarterPlayer.StarterPlayerScripts` |

`ReplicatedStorage.Classes` contient aussi le RemoteEvent `Message`.

Scripts existants modifiés pour lire les attributs : `CombatServer`, `CombatClient`, `CombatIA`, `EnduranceService`, `EnduranceRules`, `PoidsRules`, `StatutsService`, `EquipementServer`. Leur version d'avant est dans `ServerStorage.Sauvegardes.avant_classes_23_12`.
