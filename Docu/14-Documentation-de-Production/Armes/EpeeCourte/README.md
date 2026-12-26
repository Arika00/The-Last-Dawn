# Épée courte (Épée d'armes, `ArmingSword`)

Référence : le Warden de For Honor, à une main. Épée toujours à droite, main gauche libre pour l'équilibre. Coups nets et compacts, pied droit devant.
Tout est EN JEU depuis le 26/12/2026. Films : `revue/epee_courte_gestes.mp4` (coups) et `revue/epee_courte_revue.mp4` (enchaînement vers le E, course, coup arrière, feinte).

## Les 30 points, revue du 26/12 (seuil : 87)

« Mesuré » : poses affichées relevées image par image dans Studio (sauts, lame ou main dans le corps, pieds). Le rendu 3D de Studio n'était pas visible pendant le travail : l'image a été contrôlée dans Blender, pas dans la fenêtre du jeu.

| Point | Avant | Après | Ce qui a changé ou été vérifié |
| --- | --- | --- | --- |
| Dégainer, rengainer (X) | 88 | 89 | la fin rejoint la nouvelle tenue, 0 saut |
| Repos | 60 | 89 | une main, pied droit devant comme en garde, pointe basse à droite du genou (avant : deux mains, pied gauche devant) |
| Respiration | 70 | 88 | le buste se soulève, le bras libre suit : pointe 0,29 stud (avant 0,05) |
| Accroupi | 88 | 88 | inchangé |
| Pas, inversions, diagonales | 88 | 88 | inchangé |
| Course, demi-tour, freinage | 78 | 87 | même niveau que la rapière sur le même parcours (8 petits écarts contre 5) |
| Pieds au sol | 75 | 87 | glissement mesuré : 1,2 stud/s en marche, 0,6 à 0,9 en course |
| Gardes et six changements | 90 | 90 | inchangé |
| Droite, gauche, haut | 85 | 90 | arme basse, le coup part de la tenue et y revient sans passer par la garde (coude : jusqu'à 60° en une image avant, 0 saut maintenant) |
| Molette | 84 | 88 | poignet repris (tour de 58° en une image ramené à 40°, sans saut) |
| Neuf enchaînements | 88 | 91 | deux fois plus doux au poignet, aussi en riposte rapide |
| Deux clics | 89 | 89 | se lie maintenant à un coup léger |
| E | 86 | 90 | un coup léger se lie au E (Warden : léger puis coup d'épaule) |
| Bloquer, parer, riposter | 78 | 88 | pose de blocage refaite, riposte testée contre le bot |
| Esquive de buste (A) | 88 | 88 | inchangé |
| Feinte | 80 | 90 | geste propre à l'épée courte (la rapière et la grande épée en avaient un, pas elle) |
| F et réaction de la cible | 75 | 87 | réaction de la cible contrôlée, 0 saut |
| Molette après brise-garde | 60 | 87 | contrôlé en rejouant le message du jeu, pas en vrai combat |
| Ctrl | 89 | 89 | poignet limité à 86° (il montait à 97°) |
| Attaque en pleine course | 55 | 89 | redessinée : grand coup tombant, pied droit posé à l'impact (Warden : Rushing Slash) |
| Ennemi derrière | 60 | 88 | redessinée : il se retourne et la lame suit le corps |
| Coups donnés en marchant | 80 | 87 | 11 petits sauts de pied avant réglage, 2 après |
| 30 images/s | non noté | 88 | trois coups, enchaînement, feintes, E, deux clics, molette : 0 saut important |
| Deux caméras | non noté | non noté | pas visible depuis ici |
| Validation Studio | non noté | non noté | l'œil de Fafa |

Corrigé en dernier : quand un coup arrivait sur la garde haute, l'avant-bras gauche sautait (45° en une image), parce que l'ancienne garde transparaissait dessous. Maximum relevé maintenant : 13°, sur les trois axes.

## Cohérence avec les autres armes

| | Rapière | Épée courte | Grande épée |
| --- | --- | --- | --- |
| Un coup toutes les | 0,79 s | 0,82 s | 0,91 s |
| Dégâts du coup léger | 11 | 12 | 14 |
| Pointe la plus loin (coup léger) | 6,4 à 6,6 | 4,0 à 4,4 | 6,0 à 6,5 |
| Pointe la plus loin (molette) | 7,05 | 4,79 | 6,81 |

L'épée courte est au milieu pour le rythme et les dégâts, et la plus courte : elle compense par l'élan de ses pas. Aucune valeur de combat n'a été changée pendant cette revue.

## Valeurs changées

| Valeur | Avant | Après |
| --- | --- | --- |
| Coup léger : armement / frappe / retour | 0,375 / 0,17 / 0,375 s | 0,36 / 0,15 / 0,39 s |
| Un coup toutes les | 0,92 s | 0,84 s |
| Élan du coup léger | 6 | 8, et 0,1 s plus tôt, avec le pas |
| Portée sans élan : droite / gauche / haut | 5,7 / 5,5 / 4,0 studs | 5,2 / 5,15 / 5,25 studs |
| Portée sans élan de la fente | 5,4 studs | environ 5,65 studs |
| E | n'existait pas | 3 (épaule) + 18 (taille), portée de la poussée 5, recharge 4 s |
| Avancer + Ctrl en garde | roulade | bond vers l'avant, garde tenue |

Dégâts inchangés pour les coups existants.

## Fichiers

- `sources/blender/` : `gestes.py` (coups), `passages.py` (enchaînements), `relatifs.py` (esquives, F, défense), `fourreau.py` (X), `tenues.py` (repos, marche), `course.py` (attaque en course, coup arrière, feinte), `passages2.py` (léger vers E, deux clics, molette), `ea_clip.py` (calcul). Utilise `ge_lib.py` et `rendu.py` (dossier GrandeEpee).
- `sources/luau/` : copies des modules `ReplicatedStorage.Combat` et `CombatClient`.
- Retouches dans le jeu : `CombatClient` (garde posée sur le geste sans passer par l'attente, `gesteEC15`, rebond de la lame, bond avant), `Deplacements` (avancer + Ctrl), `Locomotion` (`fixe15`, `apresGeste15` : pas de marche fantôme après un geste).
- Hors garde : `EpeeCourteRaccords.horsGarde` fait partir le geste de la tenue de repos et l'y ramène (même calcul que les enchaînements).
- Sauvegardes Studio : `ServerStorage.Sauvegardes.avant_epee_courte_20261226` et `avant_revue_epee_courte`.

Épée + bouclier : garde ses anciens gestes et ses anciennes tenues (copies `_BCL`), et n'a pas de E.
