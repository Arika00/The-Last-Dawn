# Épée courte (Épée d'armes, `ArmingSword`)

Référence : le Warden de For Honor, à une main. Épée toujours à droite, main gauche libre pour l'équilibre. Coups nets et compacts.

## État des lieux du 26/12/2026

| Point | Note | Constat | Suite |
| --- | --- | --- | --- |
| Repos, respiration | 86 | propre, mais pointe haute alors qu'on la veut basse | à corriger |
| Accroupi | 82 | main gauche qui entre dans le corps (0,13 stud) | à corriger |
| Pas, diagonales, course | 86 | mesures propres en garde, un petit saut de pied hors garde | à revoir à l'image |
| X | 82 | la lame traverse la hanche (0,17 stud) | à corriger |
| Clic droit, gardes droite et gauche, changements d'axe | 88 à 90 | belles poses, aucun saut sur 6 changements | gardé |
| Garde haute | 86 | poignée au-dessus de l'épaule, pas devant le front | à corriger |
| Coup droit | 62 | corps plié en deux, la lame traverse la tête (0,12 stud) | refait dans Blender |
| Revers gauche | 70 | corps trop plié, armement peu lisible | refait dans Blender |
| Coup haut | 55 | la main gauche monte sur la poignée (geste à deux mains) | refait dans Blender |
| Molette, fente | 86 | bonne pose, épaule un peu sèche au retour | à affiner |
| Enchaînements | 60 | retour en garde entre deux coups | après accord sur les coups |
| Deux clics | 55 | saut jambe levée, réception accroupie : acrobatie | refait dans Blender |
| E | - | n'existait pas | dessiné dans Blender |
| F, esquives | 74 | tout le corps sautait au départ et à la fin | raccords corrigés, 80 |
| Bloquer, parer, riposter | 80 | jambes qui sautaient | raccords corrigés, à revoir à l'image |

## Fait en jeu

- `CombatClient.RaccordDoux` : un saut de pose devient un élan amorti (~0,12 s). Sauts d'articulations des jambes : 70 avant, 0 après sur 22 s contre le bot. Uniquement l'épée courte.
- Rythme : coup léger 0,36 / 0,15 / 0,39 s, `chainAt = 0.78`, soit un coup toutes les 0,84 s (avant 0,375 / 0,17 / 0,375 et 0,92 s). Dégâts et portée inchangés.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_epee_courte_20261226`.

## Proposé dans Blender, PAS en jeu (attend l'accord de Fafa)

`revue/epee_courte_gestes.mp4`. Les cinq gestes partent des gardes du jeu et y reviennent exactement (`sources/blender/gestes.py`).

- Droite, gauche, haut : 0,90 s, une main.
- Deux clics : grand pas passé, taille du haut droit vers le bas gauche. Temps inchangés (0,77 / 0,18 / 0,54).
- E : battement de lame (0,22 s), coup d'épaule qui ouvre la garde (0,46 s), taille (0,76 s). 1,24 s en tout. Dégâts, recharge et effets à fixer.

Pas encore fait : 30 images par seconde, deuxième joueur, enchaînements directs entre les nouveaux coups.
`ea_clip.py` utilise `ge_lib.py` et `rendu.py` (dossier GrandeEpee).
