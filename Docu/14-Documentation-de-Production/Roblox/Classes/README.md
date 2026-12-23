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
| Puissance offensive | Force brute +12 % (coup imparable, coup en course), Dextérité +10 % (légères, coup dans le dos), Perforation +12 % (estoc), Puissance d'impact +20 % d'endurance retirée au blocage, Élan +3 % par coup d'affilée (3 max), Exécution* +12 % sous 30 % de vie |
| Technique martiale* | Enchaînement -6 % de coût par coup d'affilée (3 max), Riposte +15 %, Feinte -50 % de coût, Contre-attaque +15 %, Maîtrise technique (en attente des techniques de la touche A) |
| Défense* | Blocage -25 % de coût, Parade +15 d'endurance, Stabilité -12 % de recul et de déséquilibre, Robustesse -8 % de dégâts physiques, Ténacité -30 % de durée des entraves |
| Mobilité | Vitesse +8 % au sprint, Accélération +25 %, Agilité +12 % en latéral, Esquive -25 % de coût, Furtivité -25 % de distance de repérage par les PNJ |
| Condition physique | Vitalité +20 %, Endurance +20 %, Souffle +20 %, Résilience +30 %, Port de charge -40 % de pénalité |

\* Nom provisoire, absent de la demande d'origine.

Les bonus de dégâts s'additionnent et sont plafonnés à +25 %.

## Prix en pièces d'argent

Les améliorations se paient en pièces d'argent. Aucune économie pour l'instant : chaque joueur reçoit 2 000 pièces pour tester, et `/argent` en ajoute.

| Niveau atteint | Prix de base par cran |
|---|---|
| 26 à 50 | 10 |
| 51 à 70 | 20 |
| 71 à 80 | 30 |
| 81 à 90 | 50 |
| 91 à 95 | 80 |
| 96 à 99 | 120 |

La classe change le prix : -20 % sur ses 3 spécialités, +30 % sur ses points faibles (plafond de 66 ou moins). Monter une classe à fond coûte entre 29 000 et 32 000 pièces environ.

## Plafonds et arbre

- Chaque classe a un plafond par attribut : 59, 66, 73, 80, 87, 94 ou 99. Un plafond est toujours le dernier cran d'un symbole.
- Chaque classe a 3 spécialités plafonnées à 99. Le total des plafonds est proche d'une classe à l'autre (environ 2 100 à 2 200).
- L'arbre a 5 branches. Dans chaque branche, les attributs vont du plus fort au plus faible pour la classe. Le premier est ouvert ; le suivant s'ouvre quand le précédent atteint « Épée simple » (32).

| Classe | Spécialités |
|---|---|
| Chevalier | Riposte, Parade, Stabilité |
| Mercenaire | Force brute, Exécution, Port de charge |
| Berserker | Élan, Dextérité, Enchaînement |
| Assassin | Contre-attaque, Furtivité, Esquive |
| Gardien | Blocage, Stabilité, Robustesse |
| Briseur | Puissance d'impact, Force brute, Vitalité |
| Duelliste | Perforation, Riposte, Feinte |
| Flagellant | Puissance d'impact, Ténacité, Résilience |
| Archer | Perforation, Vitesse, Esquive |
| Mage | Maîtrise technique, Souffle, Endurance |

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
| 95 | Éclipse animée |

- **Attribut** : son symbole suit son niveau.
- **Au-dessus de la tête (temporaire)** : le niveau général, c'est-à-dire la part du potentiel de la classe déjà achetée, pondérée par son profil. 100 correspond à tous les plafonds atteints ; chaque classe peut donc arriver à l'éclipse. À couper avec `SYMBOLE_TETE = false`.
- **Sceau** : rang du joueur (8 apparences), à définir.

![Les symboles](symboles/planche.png)

Modèles 3D, textures et icônes : dossier `symboles/` (fichier Blender, GLB, atlas et scripts de construction).

## Interface

Touche **N**. On choisit un attribut, on prépare avec + et - (ou « Symbole suivant »), puis on paie le total. Le serveur recalcule les prix, les plafonds et l'ordre de l'arbre.

![L'interface, classe au maximum](interface.jpg)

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
| `scripts/ClassesSymboleTete.client.luau` | `StarterPlayer.StarterPlayerScripts` |
| `scripts/ClassesMessages.client.luau` | `StarterPlayer.StarterPlayerScripts` |

`ReplicatedStorage.Classes` contient aussi le RemoteEvent `Message`, la RemoteFunction `Action` et le dossier `Symboles` (modèles 3D).

Scripts existants modifiés pour lire les attributs : `CombatServer`, `CombatClient`, `CombatIA`, `EnduranceService`, `EnduranceRules`, `PoidsRules`, `StatutsService`, `EquipementServer`. `CameraConfig` libère le curseur quand la fenêtre est ouverte. Leur version d'avant (sauf `CameraConfig`) est dans `ServerStorage.Sauvegardes.avant_classes_23_12`.
