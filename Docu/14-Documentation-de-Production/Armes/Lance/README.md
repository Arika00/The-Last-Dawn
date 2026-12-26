# Lance (`Spear`)

## IMPARABLE (clic gauche + clic droit), 26/12/2026

Départ : enregistrement du 16 novembre. Le geste filmé (saut façon Valkyrie) avait déjà été remplacé le 18 puis le 21 novembre par la charge, la balayette et la pique plantée. Ce geste actuel avait deux défauts.

| Point | Avant | Maintenant |
| --- | --- | --- |
| Retour après la balayette | la pointe faisait un tour complet en 0,13 s : derrière le dos, à travers le bouclier, 1,5 stud sous le sol | la lance revient devant pendant que la main monte, en 0,37 s |
| Accélération de la pointe à ce moment | jusqu'à 205 studs/s en une image | 22 |
| Pli du poignet | 47° | 33° au plus |
| Sauts relevés en jeu, avec bouclier | 14 (pointe 214 au plus) | 6 (pointe 105 au plus, à la frappe de la balayette) |
| Lance sans bouclier : moment des dégâts | 0,53 à 0,60 s, pendant la charge ; la pique visible ne touchait rien | 1,37 s, quand la pique arrive |
| Lance sans bouclier : durée du coup | 1,14 s (le geste, lui, dure 2,18 s) | 2,18 s |
| Lance sans bouclier : départ le plus loin qui touche (essais à 8 et 10 studs) | 8 studs | 10 studs, comme avec le bouclier |

Dégâts de base inchangés : 28 sans bouclier, 30 avec. Durée, portée et chute de la cible inchangées avec le bouclier.
L'effet de balayage au sol se voit maintenant aussi sans bouclier ; l'éclat du coup de bouclier reste réservé au bouclier.

Reste : l'avant-bras tourne beaucoup sur lui-même pendant la remontée (la main passe de sous la lance à au-dessus) ; cela ne se voit pas sur les images, le poignet ne plie pas.

## Fichiers

- `ReplicatedStorage.Combat.CoupSpecialLanceBCL` : table `RETOUR` (0,90 à 1,27 s), qui remplace les clés Blender de ce passage quand `balK` vaut 0,65.
- `ReplicatedStorage.Combat.CombatConfig` : `WEAPONS.Spear.signature`.
- `CombatClient` : `fxSpecialLance`, `playAnim`.
- `sources/luau/calcul_retour_balayette.lua` : calcul de la table.
- `revue/imparable_retour_avant_apres.jpg`.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_bouclier_centurion`.
