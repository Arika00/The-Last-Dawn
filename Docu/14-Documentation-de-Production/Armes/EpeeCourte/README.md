# Épée courte (Épée d'armes, `ArmingSword`)

Référence : le Warden de For Honor, à une main. Épée toujours à droite, main gauche libre pour l'équilibre. Coups nets et compacts, pied droit devant.
Tout est EN JEU depuis le 26/12/2026. Film des gestes : `revue/epee_courte_gestes.mp4`.

## Les 30 points

« Mesuré » : poses affichées relevées image par image dans Studio (sauts, lame ou main dans le corps, pieds). Le rendu 3D de Studio n'était pas visible pendant le travail : l'image a été contrôlée dans Blender, pas dans la fenêtre du jeu.

| Point | État | Détail |
| --- | --- | --- |
| X | coché | bras droit redessiné : la lame sort dans l'axe du fourreau puis passe devant le corps (elle traversait la hanche de 0,16) |
| Repos | à faire | pose inchangée, pointe à hauteur de poitrine et non basse |
| Respiration | à revoir | non contrôlée |
| Accroupi, marche accroupie | coché | aucun saut, main gauche au ras du corps sans y entrer |
| Pas, inversions, diagonales | coché | aucun saut, pieds jamais croisés en garde |
| Course, freinage | à revoir | trois petits sauts de pied, pieds croisés au demi-tour |
| Pieds au sol | à revoir | glissement non mesuré |
| Clic droit, trois gardes, six changements | coché | aucun saut, à l'arrêt et en marche (changement d'axe réel) |
| Droite, gauche, haut | coché | 0,90 s, petit pas du pied droit, aucun contact lame / corps |
| Molette | coché | fente courte redessinée |
| Enchaînements | coché | neuf passages directs, aussi avec des clics irréguliers |
| Deux clics | coché | grand pas passé, taille du haut droit au bas gauche |
| E | coché | battement, coup d'épaule qui ouvre la garde, taille |
| Bloquer, parer, riposter | à revoir | redessinés, aucun saut en bloquant le bot ; riposte pas testée à part |
| A, feinte | coché | aucun saut |
| F | à revoir | coup de pied et coup d'épaule en course redessinés ; réaction de la cible pas revue |
| Molette après brise-garde | à revoir | geste ajouté, pas testé |
| Ctrl | coché | huit directions, garde tenue ; plus de pas inutiles à l'arrivée |
| Face, profil, dos dans Blender | coché | `revue/` |
| Deux caméras, 30 images/s, validation Studio | à faire | 30 images/s : joué sans erreur, touches pas contrôlées ; reste l'œil de Fafa |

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

- `sources/blender/` : `gestes.py` (coups), `passages.py` (enchaînements), `relatifs.py` (esquives, F, défense), `fourreau.py` (X), `ea_clip.py` (calcul). Utilise `ge_lib.py` et `rendu.py` (dossier GrandeEpee).
- `sources/luau/` : copies des modules `ReplicatedStorage.Combat` et `CombatClient`. Le module `EpeeCourteCourbes` du jeu contient en plus `poses`, `degaine` et `bosses`.
- Retouches dans le jeu : `CombatClient` (garde posée sur le geste sans passer par l'attente, `gesteEC15`, rebond de la lame, bond avant), `Deplacements` (avancer + Ctrl), `Locomotion` (`fixe15`, `apresGeste15` : pas de marche fantôme après un geste).
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_epee_courte_20261226`.

Épée + bouclier : garde ses anciens gestes (copies `_BCL`), et n'a pas de E.

L'attaque en course (`saut`) et l'attaque de dos gardent les anciennes animations.
