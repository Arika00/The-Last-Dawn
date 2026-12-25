# V19 : plus de petits pas

Statut au 25 décembre 2026. Seul `AppuisV8` a changé (pas en garde). Sauvegarde : `ServerStorage.Sauvegardes.avant_cadence_V19`. Banc : `B.balaye` (vitesse imposée), `B.folie` (direction et vitesse au hasard toutes les 0,15 à 0,9 s).

## Ce qui restait

| Cas | Avant | Maintenant |
|---|---|---|
| Rapière en garde, vitesse imposée 3,5 à 9 | 4,5 à 13,6 pas/s | 2,7 à 3,7 (jusqu'à 8) |
| 12 armes en garde, vitesse imposée 2,6 à 8 | - | 2,7 à 3,7 |
| Directions au hasard, épée en garde | 7 pas au pire sur 1 s | 6 |
| Vitesse 12 en garde | glisse sans fin | glisse 0,2 s, puis pas |

## Règles (`M.step`)

- Une foulée ne dure jamais moins de 0,24 s en régime établi, quelles que soient l'arme, la direction et la vitesse.
- Les grandes foulées (hanches tournées, V17) commencent à 3,8 studs/s et valent aussi pour la rapière au-dessus de 4,4. En dessous, elle garde ses pas d'escrime.
- Après trois pas rapprochés (changements de direction), les suivants prennent tout leur temps (0,27 s).
- Un pied trop loin derrière est levé et emporté, au lieu de provoquer un pas précipité.
- Une esquive bloque les jambes 0,6 s au plus et une seule fois par accélération.

## Contrôles

Vitesses normales inchangées (2,5 à 3,6 pas/s). Escaliers en garde (épée, rapière) et marteau sur marches de 0,71 : rien de cassé. Pas minuscules (moins de 0,35 stud) pendant l'essai au hasard : 4 sur 254. Aucune erreur en console.

## Limites

- **Hors garde**, marche et course n'ont pas été touchées : 1 à 4,5 pas/s en ligne droite. En changeant de sens toutes les 0,15 à 0,9 s, jusqu'à 7 poses de pied sur 1 s.
- Garde à mains nues + Shift en descendant un escalier : 4 images sur 156 où un pied touche une marche.
- Au-dessus de 9 studs/s en garde (vitesse que le jeu n'atteint pas hors esquive) : jusqu'à 5,5 pas/s.
- Non vérifié à deux joueurs.
