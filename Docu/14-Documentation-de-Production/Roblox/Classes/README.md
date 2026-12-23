---
title: "Système de classes (bêta)"
category: "Production"
status: "mixte"
source: "Studio, place 010, 23/12/2026"
---

# Système de classes (bêta)

Choix d'une classe liée à ses armes, puis progression par attributs payée en pièces d'argent. Tous les réglages sont dans `ReplicatedStorage.Classes.ClassesConfig`.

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
| Puissance offensive | Force brute +12 % (coup imparable, coup en course), Dextérité +10 % (légères, coup dans le dos), Perforation +12 % (estoc), Puissance d'impact +20 % d'endurance retirée au blocage, Élan +3 % par coup d'affilée (3 max) |
| Technique martiale* | Enchaînement -6 % de coût par coup d'affilée (3 max), Riposte +15 %, Feinte -50 % de coût, Contre-attaque +15 %, Maîtrise technique (en attente des techniques de la touche A) |
| Défense* | Blocage -25 % de coût, Parade +15 d'endurance, Stabilité -12 % de recul et de déséquilibre, Robustesse -8 % de dégâts physiques, Ténacité -30 % de durée des entraves |
| Mobilité | Vitesse +8 % au sprint, Accélération +25 %, Agilité +12 % en latéral, Esquive -25 % de coût, Furtivité -25 % de distance de repérage par les PNJ |
| Condition physique | Vitalité +20 %, Endurance +20 %, Souffle +20 %, Résilience +30 %, Port de charge -40 % de pénalité |

\* Nom provisoire, absent de la demande d'origine.

Les bonus de dégâts s'additionnent et sont plafonnés à +25 %.

## Prix en pièces d'argent

Les améliorations se paient en pièces d'argent. Aucune économie pour l'instant : chaque joueur reçoit 2 000 pièces pour tester, et l'onglet **Argent** du menu admin (F2) ou `/argent` en ajoute. Tout script serveur peut donner des pièces avec `ServerStorage.DonnerPiecesArgent:Invoke(joueur, montant)`.

| Niveau atteint | Prix de base par cran |
|---|---|
| 26 à 50 | 10 |
| 51 à 70 | 20 |
| 71 à 80 | 30 |
| 81 à 90 | 50 |
| 91 à 95 | 80 |
| 96 à 99 | 120 |

La classe change le prix : -20 % sur ses 3 spécialités, +30 % sur ses 3 points faibles.

## Plafond général et build

- **Attributs** : tous peuvent monter jusqu'à « Éclipse lunaire » (99), dans toutes les classes et sans verrou.
- **Général** : c'est lui qui est plafonné. Une classe ne peut acheter que 925 crans en tout, sur 1 850 possibles (`BUDGET` dans `ClassesConfig`). Cela fait environ 12 attributs au maximum, ou plus d'attributs à mi-hauteur.
- **Build** : quand le plafond est atteint, la fenêtre affiche « Build complet » et plus rien ne s'achète. Deux joueurs de la même classe peuvent donc avoir des builds différents.
- Chaque classe garde son propre build.

| Classe | Spécialités (-20 %) | Points faibles (+30 %) |
|---|---|---|
| Chevalier | Riposte, Parade, Stabilité | Vitesse, Élan, Furtivité |
| Mercenaire | Force brute, Puissance d'impact, Port de charge | Feinte, Agilité, Furtivité |
| Berserker | Dextérité, Élan, Enchaînement | Blocage, Parade, Furtivité |
| Assassin | Contre-attaque, Esquive, Furtivité | Force brute, Blocage, Robustesse |
| Gardien | Blocage, Stabilité, Robustesse | Élan, Vitesse, Furtivité |
| Briseur | Force brute, Puissance d'impact, Vitalité | Dextérité, Vitesse, Esquive |
| Duelliste | Perforation, Riposte, Feinte | Force brute, Robustesse, Port de charge |
| Flagellant | Puissance d'impact, Ténacité, Résilience | Perforation, Feinte, Furtivité |
| Archer | Perforation, Vitesse, Esquive | Force brute, Blocage, Robustesse |
| Mage | Maîtrise technique, Endurance, Souffle | Force brute, Puissance d'impact, Blocage |

## Symboles

Échelle cachée de 25 à 100. Le chiffre n'est jamais montré aux joueurs.

| À partir de | Symbole |
|---|---|
| 25 | Lame brisée |
| 32 | Épée simple |
| 39 | Épées croisées |
| 46 | Bouclier |
| 53 | Casque |
| 60 | Casque ailé |
| 67 | Couronne de lauriers |
| 74 | Couronne de fer |
| 81 | Couronne ailée |
| 88 | Soleil divin |
| 95 | Éclipse lunaire |

- **Attribut** : son symbole suit son niveau.
- **Grand symbole de la fenêtre** : le niveau général, c'est-à-dire la part du plafond général déjà utilisée. 100 correspond à un build complet.
- **Sceau** : rang du joueur (8 apparences), à définir.

![Les symboles](symboles/planche.png)

Modèles 3D, textures et icônes : dossier `symboles/` (fichier Blender, GLB, atlas et scripts de construction).

## Interface

Touche **F4**. On choisit un attribut, on prépare avec + et - (ou « Symbole suivant »), puis on paie le total. Le serveur recalcule les prix et le plafond général.

![L'interface, build complet](interface.jpg)

## Mécaniques protégées

Aucun attribut ne modifie la fenêtre de parade, la vitesse des attaques, la vitesse de changement de garde, l'invincibilité des esquives, la durée des étourdissements de parade ou les indicateurs adverses. Il n'y a ni critique aléatoire ni parade automatique.

## Commandes du chat

| Commande | Effet | Accès |
|---|---|---|
| `/classe [nom]` | Voir ou choisir sa classe | tous |
| `/ameliorer <attribut> [nombre]` | Payer une amélioration | tous |
| `/attributs` | Voir les niveaux chiffrés | admin |
| `/argent <n>` | Ajouter des pièces d'argent | admin |
| `/rang <1-8>` | Changer le sceau | admin |
| `/reinit` | Remettre la classe à zéro et rendre les pièces | admin |

## Scripts

| Fichier | Emplacement dans Studio |
|---|---|
| `scripts/ClassesConfig.luau` | `ReplicatedStorage.Classes` |
| `scripts/ClassesRules.luau` | `ReplicatedStorage.Classes` |
| `scripts/ClassesServer.server.luau` | `ServerScriptService` |
| `scripts/ClassesProgression.client.luau` | `StarterPlayer.StarterPlayerScripts` |
| `scripts/ClassesMessages.client.luau` | `StarterPlayer.StarterPlayerScripts` |

`ReplicatedStorage.Classes` contient aussi le RemoteEvent `Message` et la RemoteFunction `Action`. Les modèles 3D des symboles, inutilisés en jeu pour l'instant, sont dans `ServerStorage.Symboles_Classes`.

Scripts existants modifiés pour lire les attributs : `CombatServer`, `CombatClient`, `CombatIA`, `EnduranceService`, `EnduranceRules`, `PoidsRules`, `StatutsService`, `EquipementServer`. `AdminMenuClient` et `AdminMenuServer` ont l'onglet Argent. `CameraConfig` libère le curseur quand la fenêtre est ouverte. Leur version d'avant (sauf `CameraConfig` et le menu admin) est dans `ServerStorage.Sauvegardes.avant_classes_23_12`.
