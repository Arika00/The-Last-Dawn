# Grande épée : animations et intégration

Référence : Warmonger (For Honor). Ample, souple, lourd ; à pied l'épée est portée à l'épaule, en garde elle est tenue à deux mains.
Les gestes sont des courbes faites dans Blender (`sources/blender`), envoyées au jeu en modules (`Combat.GrandeEpeeCle.*`) et recalculées à l'identique.

## État au 26/12/2026 : 85/100 en relecture indépendante (77, puis 82, puis 85) ; barre à 88

| Point | Module en jeu | Source | Note |
| --- | --- | --- | --- |
| Repos, marche, course, accroupi | `CombatAnims.sword_hold`, `CombatData.Sword.holdLegsDoux` | `repos.py` | 84 |
| X, dégainer et ranger | `sword_draw`, `sword_sheathe` | (existant, tête écartée) | 84 |
| Coup droit, coup gauche | `GrandeEpeeDroiteR15`, `GrandeEpeeGaucheR15` | (validés, inchangés) | validés par Fafa |
| Coup haut | `GrandeEpeeCle.Haut` | `taille_haut.py` | 87 |
| Molette, pointe | `GrandeEpeeCle.Estoc` | `estoc.py` | 84 |
| Enchaînements | `GardeNordiqueR15`, `Locomotion.jambesArquees` | | 85 |
| Deux clics, charge imparable | `GrandeEpeeCle.Charge` | `charge.py` | 84 |
| A, feinte | `GrandeEpeeCle.Feinte*` | `feinte.py` | 88 |
| F, brise-garde | `GrandeEpeeCle.Pied` | `defense.py` | 85 |
| Bloquer, parer, garde brisée, se ressaisir | `Bloc`, `Parade`, `Ebranle`, `Vacille`, `Ressaisir` | `defense.py` | 82 |
| Ctrl, esquives | `Recul`, `EsqDroite`, `EsqGauche`, `EsqAvant` | `recul.py`, `esquives.py` | 86 |
| E, demi-épée | pas en jeu, en attente de l'accord de Fafa | `demi_epee.py` | 81 (proposition) |

Dégâts, portées et temps des coups : inchangés.

## Changements hors de l'arme (tous conditionnés à la grande épée)

- `Locomotion.jambesArquees` : pieds qui n'ont plus le droit de sauter d'une image à l'autre, appuis pendant les coups et la charge.
- `CombatServer` : la retraite (Ctrl) ne fait plus tomber la garde, comme à la rapière.
- `Contexte` : pas de coup d'épaule de bousculade quand l'épée est tenue à deux mains (il décollait la main gauche).
- `GardeNordiqueR15` : main gauche ramenée sur la poignée pendant coups, rebonds et fondus.
- `CombatAnims.sword_sig_victime` : la victime de la charge recule d'un demi-pas au lieu d'entrer dans l'attaquant.

Sauvegarde d'avant : `ServerStorage.Sauvegardes.avant_grande_epee_20261226`.

## Reste à faire

- E après accord ; esquive arrière à distinguer de l'avant ; recul d'armement de la pointe.
- Un petit à-coup de jambe par combat de 50 s (0,14 à 0,19 stud).
- Non testé : 30 images par seconde, second joueur en réseau.

## 26/12, retours après essai

- **Enchaînements** : neuf passages directs (`sources/blender/passages.py`), joués par `CombatClient.GrandeEpeeRaccords`. La fin d'un coup file vers l'armement du suivant, sans garde entre les deux. Temps des coups inchangés. Le serveur relaie l'axe visé aux autres joueurs (`SuiteGrandeEpee`).
- **E, demi-épée** : `CombatConfig.WEAPONS.Sword.technique`. Poussée à 0,44 s (3 dégâts, garde ouverte, étourdie 0,85 s, repousse), puis taille à 0,88 s (18 dégâts, blocable et parable si la poussée a raté). Recharge 4 s, coût d'endurance d'un coup lourd. La cible peut se ressaisir à la molette.
- **Deux clics** : `charge.py` version 2. Lame traînée derrière, coup d'épaule, grande taille horizontale à la place de l'estoc. Temps, dégâts et déplacement inchangés.
- **Logo orange et mot « IMPARABLE »** : plus affichés au-dessus de son propre personnage ; l'adversaire les voit toujours.
- **Course** : balancement de l'épaule gauche réduit (50° à 15°), coude presque fixe.
- **Dash** : trois niveaux dans `ReplicatedStorage.Combat.DashPoids` (léger 4 studs, moyen 3,2, lourd 2,4 ; recul 5 / 4 / 3), pour toutes les armes, client et serveur.
- **Rebond d'une lame bloquée, garde baissée** : l'épée passait une image par l'épaule et revenait par le sol ; corrigé.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_grande_epee_enchainements_20261226`.

## 26/12, mains et rythme des enchaînements

- **Mains et coudes** : dans les passages, les bras sont recalculés à partir des vraies poses de fin de coup et d'armement (`sources/blender/bras.py`, `GrandeEpeeCle.passage`). Le coude ne change plus de côté d'un coup.
- **Vrille** : `GrandeEpeeCle.naturel` répartit la rotation de la main entre l'avant-bras et le poignet, sur la garde et tous les gestes de l'arme. Épée, mains et coudes restent au même endroit.
- **Droite → haut, droite → droite, gauche → gauche** : la lame passe devant le corps, plus derrière le dos.
- **Rythme** : `CombatConfig.WEAPONS.Sword.light.chainAt = 0.6`. Un coup enchaîné part 0,2 s plus tôt (environ 0,97 s entre deux coups, au lieu de 1,16 s). Un coup seul garde sa durée.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_mains_raccords_20261226`.

## 26/12, coup imparable réduit à la grande taille

- **Deux clics** : plus de course, de coup d'épaule ni de poussée. Il s'enroule, lame derrière lui, puis balaie à l'horizontale (`taille_imparable.py`, `GrandeEpeeCle.Imparable`). Impact à 0,73 s (avant 1,4 s), 30 dégâts comme avant, touche jusqu'à environ 6 studs. La taille balaie large : un pas de côté ne suffit pas, il faut reculer.
- **Coups légers** : 0,44 / 0,14 / 0,44 s (avant 0,5 / 0,16 / 0,5). Environ 0,87 s entre deux coups enchaînés.
- **Endurance, PROVISOIRE** : `EnduranceConfig.PROVISOIRE = 0.5`. Coups, dashs, roulades et sprint coûtent moitié moins, toutes armes. Remettre 1 pour l'équilibrage normal.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_taille_imparable_20261226`.

## 26/12, transitions plus fluides

- **Cause de l'effet saccadé** : la lame freinait net à la fin du coup, puis s'arrêtait presque environ 0,1 s avant le suivant.
- **Élan** : à chaque changement de geste, la vitesse de chaque articulation continue puis s'éteint (ressort amorti dans `CombatClient.GrandeEpeeRaccords`). Les passages sont parcourus à vitesse régulière.
- **Trajectoires** : DG, HD, HG et HH relevées pour que la pointe reste au-dessus du sol malgré l'élan. Au pire des essais, elle descend de 0,06 stud sous le sol.
- **Main gauche** : `GardeNordiqueR15` la garde aussi sur la fusée pendant les passages (modifié dans Studio).
- Durées, dégâts et portée inchangés.
- Essais : 18 enchaînements sans saut, puis 180 actions contre le bot. Un seul à-coup du bras gauche, non reproduit sur les 90 dernières. Pas essayé avec un deuxième joueur ni à 30 images par seconde.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_inertie_20261226`.

## 26/12, un peu plus de poids

- **Coups légers** : 0,47 / 0,14 / 0,46 s, `chainAt = 0.65` (avant 0,44 / 0,14 / 0,44 et 0,6). Un enchaînement dure 0,91 s au lieu de 0,84 s, soit 8 % de plus. Dégâts et portée inchangés.
- **Lourdeur** : la lame repart un peu plus lentement entre deux coups, puis prend sa vitesse (`allure`).
- **Sol** : quand la pointe va toucher le sol, le buste se redresse de quelques degrés (`horsSol`). Au pire des essais : 0,05 stud sous le sol, puis seuil relevé de 0,06.
- Essais : 18 enchaînements et 140 actions contre le bot, garde levée et baissée, aucun saut. Pas essayé avec un deuxième joueur ni à 30 images par seconde.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_lourdeur_20261226`.

## 26/12, derniers points de la feuille de route

- **X** : le coude droit tournait de 95° en un trentième de seconde. `GrandeEpeeCle.degaine` répartit cette rotation (24° au plus par clé), main et épée au même endroit. La tête reste écartée tant que la lame est à côté.
- **Esquives (Ctrl)** : bassin et jambes partent de la pose affichée, au départ et à la fin. À-coups de pied sur 10 esquives : 36 avant, 1 après.
- **Entrée et sortie de garde** : départ doux (ressort amorti dans `CombatClient`), environ 0,16 s.
- Contrôles en jeu : repos, accroupi, pas, diagonales, course, X, garde, coups, pointe, coup de pied, E, esquives, et 9 frappes reçues du bot en garde. Refait à 30 images par seconde (bridé) : les coups touchent, aucune erreur.
- Les 30 points sont cochés. Ceux de 82 à 87 en relecture le sont sur l'accord de Fafa. Pas revus aujourd'hui : se ressaisir (molette après brise-garde) et un deuxième joueur en réseau.
- Pistes : esquive arrière à distinguer davantage de l'avant, recul d'armement de la pointe.
- Sauvegarde Studio : `ServerStorage.Sauvegardes.avant_degaine_bras_20261226`.
