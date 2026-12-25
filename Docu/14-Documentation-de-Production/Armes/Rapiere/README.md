# Rapière — animations et intégration

Profil de combat : corps de profil, main libre en équilibre (dans le dos), petits pas, pointe stable en bas.
Tout est fait dans Blender (`D:\1- ROBLOX PROJECT\Perso\Anim_Rapiere`), puis exporté en modules Lua pour le jeu.

## État (23/12/2026)

| Case de la roadmap | Fichier Blender | Module en jeu | État |
| --- | --- | --- | --- |
| X · Dégainer, pointe loin du bras libre | `DH_Rapiere_Postures.blend` | `RapiereAnims` (`rapier_draw`, `rapier_sheathe`) | validé dans Blender, intégré |
| Idle · silhouette au repos, arme en main | `DH_Rapiere_Postures.blend` | `RapiereAnimsBoucles` (`rapier_hold`) | validé dans Blender, intégré |
| Respiration et transferts de poids | `clips.py` (`vivant`) | `rapier_hold` (boucle de 6 s) | validé dans Blender, intégré |
| C · posture basse sans collision | `DH_Rapiere_Postures.blend` | `rapier_bas` (haut du corps) | validé dans Blender, intégré |
| Pas latéraux et inversions sans croiser les pieds | `DH_Rapiere_PasLateraux.blend` | `RapiereAnimsPas` + `Locomotion` | validé, intégré, coché |
| Garde droite (clic droit, axe droit) | `DH_Rapiere_Gardes.blend` | `RapiereAnimsGardes` (`dir_Rapier_garde_DROITE`) | validé dans Blender, intégré |
| Garde gauche (axe gauche) | `DH_Rapiere_Gardes.blend` | `dir_Rapier_garde_GAUCHE` | validé, intégré, coché |
| Garde haute (axe haut) | `DH_Rapiere_Gardes.blend` | `dir_Rapier_garde_HAUT` | validé, intégré, coché |
| Droite · Pointe extérieure (estoc, clic gauche en garde droite) | `DH_Rapiere_Attaques.blend` (`estoc_droite.py`) | `RapiereAnimsAttaques` (`dir_Rapier_light_DROITE`, `dir_Rapier_riposte_DROITE`) | validé, intégré, coché |
| Gauche · Dégagement intérieur (clic gauche en garde gauche) | `DH_Rapiere_EstocGauche.blend` (`estoc_gauche.py`) | `RapiereAnimsAttaques` (`dir_Rapier_light_GAUCHE`, `dir_Rapier_riposte_GAUCHE`) | validé, intégré, coché |
| Haut · Pique haute (clic gauche en garde haute) | `DH_Rapiere_PiqueHaute.blend` (`estoc_haut.py`) | `RapiereAnimsAttaques` (`dir_Rapier_light_HAUT`, `dir_Rapier_riposte_HAUT`) | validé, intégré, coché |
| Enchaîner les frappes (droite / gauche / haut dans n'importe quel ordre) | — | `CombatClient.RapiereRaccords` | intégré, coché |
| Clic droit : entrer en garde et revenir au repos (trois axes) | `DH_Rapiere_EntreeGarde.blend` (`entree_garde.py`) | `RapiereAnimsEntree` + `CombatClient` (`s.rg`) | validé, intégré, coché |
| Six changements d'axe en garde | `DH_Rapiere_ChangementsAxe.blend` (`passages_garde.py`) | `RapiereAnimsPassages` + `CombatClient` (`s.rg`, mode pass) | validé, intégré, coché |
| Molette · Fente en ligne | `DH_Rapiere_FenteLigne.blend` (`fente_ligne.py`) | `RapiereAnimsAttaques` (`dir_Rapier_thrust_ESTOC`) | validé, intégré, coché |
| Bloquer, parer et riposter sur les trois axes | `DH_Rapiere_Defense.blend` (`defense.py`) | `RapiereAnimsDefense` + `CombatClient` (`reactionEpee`, lame en travers) | validé, intégré, coché |
| A (avant : T) · Interrompre la préparation par une feinte | `DH_Rapiere_Feinte.blend` (`feinte.py`) | `RapiereAnimsFeinte` + `CombatClient.playFeint` | validé, intégré, coché |
| F · Brise-garde et réaction de la cible | `DH_Rapiere_BriseGarde.blend` (`brise_garde.py`) | `RapiereAnimsBriseGarde` + `CombatClient` (kick, playAnim `dePose`) + `CombatServer` | 90/100, intégré, coché |
| Molette · Reprendre ses appuis après un brise-garde | `DH_Rapiere_BriseGarde.blend` | `dir_Rapier_ressaisir_<AXE>`, `dir_Rapier_vacille_<AXE>` | 90/100, intégré, coché |
| Ctrl · Esquiver puis reprendre la garde sans saut de pose | `DH_Rapiere_Recul.blend` (`recul.py`) | `RapiereAnimsEsquives` (`dir_Rapier_recul_<AXE>`) + `Deplacements` + `CombatServer` | 89/100, intégré, coché |
| E · Contournement (gauche ou droite) et deux estocs | `DH_Rapiere_Contournement.blend` (`contournement.py`) | `RapiereAnimsContournement` + `CombatClient.Contournement` + `TechniqueA.TECHNIQUES.Rapier` | 90/100, intégré (remplace l'esquive de buste et la contre-pointe) |
| Deux clics · Fente profonde (imparable) | `DH_Rapiere_FenteProfonde.blend` (`signature.py`) | `RapiereAnimsSignature` (`dir_Rapier_signature_HAUT`) + `CombatConfig.Rapier.signature` | 91/100, intégré, coché |
| Avancer, reculer, quatre diagonales | `DH_Rapiere_Deplacements.blend` | `RapiereAnimsPas` + `Locomotion` | validé, intégré, coché |
| Maj · Marche → course → freinage | — | `CombatData.Weapons.Rapier.holdLegsDoux` + `CombatClient` (sortie de posture lissée) | 89/100, intégré, coché |
| C · Marcher accroupi (4 directions) | `DH_Rapiere_Postures.blend` (`rapier_bas`) | `rapier_bas` | partie rapière propre ; en attente : à-coup du buste à l'inversion de direction (système de marche) |
| Pieds au sol au départ, en appui, à l'arrêt | — | — | en attente : glissement des pieds à l'arrêt (système de marche, voir questions) |
| Contrôles avant publication (face/profil/dos, 2 caméras, 30/60 img/s, rendu Studio) | `revue/revue_*.png` | — | 70 à 78/100 à la relecture indépendante : décochés, à refaire (lame coupée de profil, captures trop peu nombreuses) |

Pendant ce travail, la note de 88/100 tient lieu de validation (prompt du 25/12) ; Fafa garde le dernier mot en jeu.

## Décisions

- **Fourreau** : à la hanche gauche, plus en arrière et plus incliné qu'au départ (position `(-0.8, 0, -0.45)`,
  inclinaison 72°, écart 8°) pour ne plus faire « canne » vu de dos (`CombatData.FOURREAUX_HANCHE.rapiere`).
- **Idle** : pointe portée en avant, lame lisible depuis la caméra du jeu, main gauche dans le dos.
- **Dégainé** : la main gauche tient et recule le fourreau, la lame glisse dans son axe ; après la sortie,
  le coude reste sous l'épaule.
- **Pas en garde (clic droit)** : pas chassés de profil. Le pied du côté du déplacement part en premier, l'autre
  le rejoint ; en avançant le pied avant mène, en reculant le pied arrière. Les pieds ne se croisent jamais
  (écart mini mesuré en jeu : 0,5 à 0,7 stud, pied droit toujours devant). Bassin bas, garde immobile.
- **Garde provisoire** : en attendant la section « Gardes » de la roadmap, la rapière garde sa tenue en garde
  (`gardeTenue = true` dans `CombatData.Weapons.Rapier`).

## Modifications du jeu (place 010)

- `ReplicatedStorage.Combat.RapiereAnims`, `RapiereAnimsBoucles`, `RapiereAnimsPas` : générés par
  `export_rapiere.py` (copies dans `sources/`).
- `ReplicatedStorage.Combat.Locomotion` :
  - `HOME = PI.home or …` : une arme peut donner ses pieds au repos (rapière : pied droit devant) ;
  - `PI.mener` : le pied mené est choisi selon la direction (pas chassés) ;
  - `lo.pasMener` : pendant ces pas, `L.LeadBias` n'échange plus la profondeur des pieds (sinon, en allant à
    gauche, le pied gauche passait devant).
- `ReplicatedStorage.Combat.CombatData` : fourreau de rapière déplacé, `gardeTenue = true`.
- Sauvegarde avant ces changements : `ServerStorage.Sauvegardes.avant_rapiere_pas_lateraux_20261223`.

## Contrôles faits

- Blender : aucun contact lame / bras / corps sur toutes les images (dégainé, Idle, C, pas), poignet ≤ 59°.
- Jeu : pas à droite et à gauche, inversion droite → gauche → droite ; pied droit toujours devant, aucun croisement.

## Avancer, reculer, diagonales (24/12/2026)

- En avançant (et en diagonale avant), le pied droit (avant) mène ; en reculant (et en diagonale arrière), le pied
  gauche (arrière) mène. De côté (moins de ~22° d'avance ou de recul), le pied du côté du déplacement mène.
- Le pied gauche ne passe jamais devant le pied droit au moment de choisir sa cible (`pasIK.ecartZ = 0.7`).
- Pas plus rapides et plus courts que l'épée : `pasT = 0.2` s, `predK = 0.13`.
- Allure en garde de la rapière : `CombatData.Weapons.Rapier.gardeVitesse = 0.75` (lu dans `CombatClient`).
- Mesures en jeu (garde) : les pieds ne se croisent jamais sur le côté (écart mini 0,48 à 0,96 stud selon la
  direction). En pleine marche avant, l'écart entre les pieds monte par moments à 2,6–3,4 studs.

## Garde droite (24/12/2026)

- Pose `GARDE_D` (poses.py) : bassin plus bas, main à droite à hauteur de poitrine, bras à demi tendu (coude ~110°),
  lame qui revient vers l'axe, pointe à hauteur du visage adverse ; main gauche dans le dos. Poignet ≤ 55°, aucun contact.
- En jeu : `dir_Rapier_garde_DROITE` (module `RapiereAnimsGardes`, appelé par `RapiereAnims`). Les axes HAUT et GAUCHE
  utilisent la tenue en attendant leurs gardes ; `gardeTenue` est retiré de `CombatData.Weapons.Rapier`.
- Vérifié en jeu : en garde droite, main à (1,12 ; 0 ; −1,33) et lame vers (−0,09 ; 0,54 ; −0,84), comme dans Blender.

## Garde gauche et garde haute (24/12/2026)

- `GARDE_G` : main passée devant la poitrine, à gauche de l'axe (−0,5 ; 0,15 ; −1,5), lame vers l'axe depuis la gauche,
  pointe à hauteur du visage. Poignet 18°. Intégrée (`dir_Rapier_garde_GAUCHE`), vérifiée en jeu.
- `GARDE_H` (refaite à la demande de Fafa : « une rapière ne se tient pas comme ça ») : main au centre devant la poitrine
  (0,56 ; 0,03 ; −1,63), bras à demi tendu, lame qui vise légèrement vers le haut. Poignet 47°, coude 118°.
  Intégrée (`dir_Rapier_garde_HAUT`), vérifiée en jeu. Les trois gardes sont faites.
- Passages d'une garde à l'autre : le jeu interpole les articulations (pas la main). Contrôlé dans Blender avec la même
  interpolation : aucun contact sur H↔D, H↔G, D↔G, attente→H.

## Estoc droite · Pointe extérieure (24/12/2026)

- Blender : `DH_Rapiere_Attaques.blend`, script `estoc_droite.py`. Part de la garde droite, armement court (le poignet monte la pointe), fente du pied droit (0,8 stud), bras tendu, retour en garde. 30 images.
- Orientation de la lame : la poignée tourne dans le poing (`prise` dans `rapiere_lib`, canal `Grip` en jeu : 0° → 50° à l'armement → 80° à la frappe) pour que la lame reste dans l'axe de l'avant-bras et vise la cible tout le coup.
- Contrôles Blender : aucun contact bras/lame/corps, poignet ≤ 17° pendant la fente, coude 28° bras tendu.
- Jeu : `Rapier` ajouté à `CombatConfig.WEAPONS` (avant, la rapière frappait comme les poings). Temps : light 0,367 / 0,167 / 0,433 s, dégâts 11, fente 6. Les autres directions de la rapière ont les coups génériques `UNE_MAIN` en attendant les leurs.
- Le module `RapiereAnimsAttaques` recale les clés sur les temps de `CombatRules.timing` (light et riposte).
- Test en Play : pointe à 6,8 studs devant les hanches à la frappe, lame (0,06 ; 0,08 ; −1,00) droit devant, retour exact en garde, console sans erreur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_estoc_droite_rapiere_20261224`.

## Estoc gauche · Dégagement intérieur (24/12/2026)

- Blender : `DH_Rapiere_EstocGauche.blend`, script `estoc_gauche.py`. Depuis la garde gauche, la pointe passe en dessous d'un petit cercle du poignet (images 0-6), ressort horizontale sur la ligne intérieure (6-11), fente (11-16), tenue, retour.
- Bras tendu dans l'axe du corps (main x 0,15 au lieu de 0,38 pour l'estoc droite), pointe au centre, buste tourné un peu plus (64°).
- Main en supination (quarte) tout le coup : la tranche de fente est choisie dans la même famille que la garde gauche, donc l'avant-bras ne roule pas pendant la frappe.
- Retour en deux temps (la main repasse au centre puis remonte en garde) : le retour direct pliait le poignet jusqu'à 85°.
- Contrôles Blender : aucun contact, poignet ≤ 38° sur tout le coup, 17° bras tendu.
- Test en Play : la pointe plonge à −0,75 sous la ligne puis remonte, portée 6,7 studs, pointe au centre (x ≈ 0), retour exact en garde gauche, console sans erreur.

## Pique haute (24/12/2026)

- Blender : `DH_Rapiere_PiqueHaute.blend`, script `estoc_haut.py`. Depuis la garde haute, la main recule un peu et la pointe monte vers le visage (images 0-11), fente (11-16), tenue, retour direct en garde haute.
- Fente : main à hauteur d'épaule (y 0,98 contre 0,74 pour l'estoc droite), pointe qui vise la tête, légèrement montante.
- Main en demi-supination (celle de la garde haute) tout le coup : pas de roulis de l'avant-bras.
- Contrôles Blender : aucun contact, poignet 16-37° pendant le coup (47° = la garde haute elle-même), coude 50° bras tendu.
- Test en Play : la pointe arrive à 6,5 studs devant et 1,7 stud de haut (hauteur de tête), main à 1,0, retour exact en garde haute, console sans erreur.

## Enchaînements entre les trois coups (24/12/2026)

- Avant : chaque coup finissait dans sa garde, puis le suivant repartait de la garde de son axe (fondu de 0,1 s) : on voyait le corps revenir en garde puis repartir, et une image de garde au moment du changement.
- `CombatClient.RapiereRaccords` (source : `sources/RapiereRaccords.lua`), sur le modèle de `HachesRaccordsV2` : si un coup est en attente, le retour du coup en cours (à partir de 62 %) part directement vers l'armement du coup suivant, selon l'axe de garde du moment ; le coup suivant reprend sa propre animation à 30 % de son armement (le dégagement de l'estoc gauche est conservé). Petit décalage par articulation (jambes avant, poignet après).
- Aucun temps de coup ni aucune fenêtre de frappe n'est modifié (le serveur ne voit aucune différence).
- `CombatClient` : quatre appels ajoutés à côté de ceux des haches (`queue`, `link`, `finish`, `frame`), le maintien de la pose de raccord passe la garde (`linger.rr`), et le canal `Grip` est tenu pendant l'image entre deux coups (sinon la lame sautait d'une image).
- Test en Play (axe changé pendant chaque coup) : droite → gauche → gauche → droite → haut → droite → droite, un coup par seconde, aucun saut d'image de la main ni de la lame, console sans erreur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_raccords_rapiere_20261224`.

## Coups rapides accélérés (24/12/2026)

- `CombatConfig.WEAPONS.Rapier.light` : armement 0,31 s, frappe 0,145 s, retour 0,37 s (avant 0,367 / 0,167 / 0,433) : 0,83 s par coup au lieu de 0,97 s, environ 15 % plus rapide. Dégâts et allonge inchangés.
- La riposte suit (0,70 s au lieu de 0,82 s) car elle est calculée à partir du coup rapide. Les animations se recalent seules sur ces temps, les raccords aussi.
- Test en Play : trois coups enchaînés, un toutes les 0,83 s, aucun saut d'image, console sans erreur.
- Retouche (même jour) : encore 5 % : armement 0,295 s, frappe 0,138 s, retour 0,352 s, soit 0,785 s par coup (riposte 0,66 s).
- Retouche (même jour) : encore 10 % : armement 0,266 s, frappe 0,124 s, retour 0,317 s, soit 0,707 s par coup (riposte 0,60 s), environ 27 % plus rapide qu'au départ. Test : quatre coups enchaînés, un toutes les 0,7 s, aucun saut d'image.

## Enchaînement plus rapide (24/12/2026)

- `CombatConfig.WEAPONS.Rapier.light.chainAt = 0.4` : quand un coup est en attente, le suivant part à 40 % du retour au lieu de la fin (réglage global `CHAIN_AT = 1` inchangé pour les autres armes). Un coup toutes les 0,53 s en enchaînement (0,71 s avant), un coup isolé garde son retour complet.
- `CombatRules.timing` transmet `chainAt` ; `CombatServer` (`a.tChain`) et `CombatClient` (`me.cancelAt`, deux endroits) l'utilisent, donc le serveur accepte le coup suivant au même moment que le client.
- `RapiereRaccords` : le raccord va du début du retour (58 %) jusqu'au point d'enchaînement réel, puis continue dans l'armement du coup suivant ; fondus d'entrée élargis pour qu'un clic tardif ne fasse pas claquer la lame.
- Test en Play : onze coups enchaînés en changeant d'axe (droite, gauche, haut, droite, gauche, gauche, droite...), aucun saut d'image, les mouvements les plus rapides sont les fentes elles-mêmes, pas les transitions.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_enchainement_rapide_rapiere_20261224`.

## Clic droit : entrée en garde et retour au repos (24/12/2026)

- Avant : chaque articulation passait en ligne droite de l'attente à la garde (environ 0,2 s), sans geste.
- Blender : `DH_Rapiere_EntreeGarde.blend`, script `entree_garde.py`. Entrée (0,30 s) : la main se ramène un peu et la lame se présente (pointe plus haute), puis elle s'étend sur la ligne et se pose sur l'axe, sans rebond ; genoux qui fléchissent. Sortie (0,33 s) : la main se ramène, la pointe se relève puis redescend en attente, genoux qui se déplient. Garde gauche : la main passe devant le corps lame haute. Trajectoires en courbe de Bézier passant près d'une pose de passage par axe.
- Contrôles Blender : aucun contact sur les six transitions, lame jamais au sol, poignet jamais plus plié que dans les gardes validées.
- Jeu : `RapiereAnimsEntree` (`dir_Rapier_entree_<AXE>`, `dir_Rapier_sortie_<AXE>`), appelé par `RapiereAnims`. `CombatClient` : progression `s.rg` (0 repos, 1 garde) jouée dans un sens ou dans l'autre ; relâcher pendant l'entrée, recliquer pendant la sortie ou changer d'axe en route repart de la pose affichée (fondu 0,12 s) ; poids qui part de l'attente animée et y revient en douceur.
- Test en Play : entrée, garde, sortie ; clic droit bref (relâché pendant l'entrée) ; coup en garde puis sortie : aucun saut d'image, `Guarding` reste vrai pendant le coup, console sans erreur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_entree_garde_rapiere_20261224`.

## Six changements d'axe en garde (25/12/2026)

- Avant : fondu exponentiel entre les poses des gardes (léger, apprécié) : la main allait en ligne droite et la pointe quittait la ligne.
- Blender : `DH_Rapiere_ChangementsAxe.blend`, script `passages_garde.py`. Passages de 0,233 s (8 images, départ et arrivée très doux) : la main suit une courbe un peu en avant du corps, la pointe reste pointée vers l'adversaire ; entre droite et gauche elle passe un peu sous la ligne (petit dégagement). Aucun contact, poignet ≤ 56° (celui des gardes).
- Jeu : `RapiereAnimsPassages` (`dir_Rapier_pass_<A>_<B>`, trois chemins + leurs inverses, bras droit seul, corps pris dans la garde ; l'écart entre poses Blender et gardes du jeu est réparti le long du passage). `CombatClient` : mode `pass` de `s.rg` en garde hors coup ; nouvel axe en plein passage : on repart de la pose affichée ; le fondu d'axe `s.gW` est fini d'office pendant le passage (sinon un reste de l'ancien axe décalait la main de 0,1 stud à la fin).
- Test en Play (axe changé toutes les 0,6 s, plus un double changement en 0,1 s) : aucun saut, pointe qui reste devant pendant que la main traverse.
- Blender : ce travail se fait désormais dans une session Blender séparée (Blender lancé en arrière-plan pour les exports), sans toucher à la session ouverte de l'utilisateur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_passages_garde_rapiere_20261225`.

## Molette · Fente en ligne (25/12/2026)

- Blender : `DH_Rapiere_FenteLigne.blend`, script `fente_ligne.py`. Depuis la garde droite : le bras s'allonge d'abord sur la ligne (bras avant le pied), puis grande fente (pied avant à 1,3 stud, jambe arrière tendue, bras tendu à hauteur d'épaule, lame à l'horizontale), retour en garde. Même tranche de main de l'armement à la fente (pas de roulis). Aucun contact, poignet ≤ 59° (garde droite), 5 à 28° pendant la fente.
- Jeu : `dir_Rapier_thrust_ESTOC` (16 clés, denses pendant la fente), recalé sur les temps de l'estoc (`CombatConfig.WEAPONS.Rapier.thrust`, 0,965 s, frappe 0,41 s), fondu d'entrée 0,16 s pour partir de n'importe quel axe. Canal `Grip` animé comme les estocs.
- Test en Play : pointe à 7,1 studs devant à la frappe (6,7 pour les estocs rapides), retour en garde, aucun saut. À noter : en jeu la lame part un peu vers la gauche et vers le bas (environ 11°) par rapport à Blender ; à vérifier (visée de l'estoc vers le réticule ?).
- Recharge de l'estoc inchangée (`ESTOC_COOLDOWN`).

## Défense : bloquer, parer, riposter (25/12/2026)

- Blender : `DH_Rapiere_Defense.blend`, script `defense.py` (dans `sources/blender/`). Pour chaque axe : lame en travers (droite = sixte, lame à droite pointe haute ; gauche = quarte, main à gauche lame verticale ; haut = quinte, lame couchée en travers devant le haut de la tête), blocage (choc de 2 images, la main et le corps encaissent, genoux qui plient, retour en garde, 0,5 s), parade active (battement sec au-delà de la parade qui chasse la lame adverse, puis la pointe revient sur la ligne, 0,4 s). Passage garde ↔ parade par une pose intermédiaire cherchée (haut : la lame monte d'abord verticale puis se couche : poignet 77° → 52°). Aucun contact, poignet ≤ 57°.
- Jeu : `RapiereAnimsDefense` (`dir_Rapier_pare_<AXE>`, `dir_Rapier_bloc_<AXE>`, `dir_Rapier_parade_<AXE>`, seules les articulations qui bougent sont écrites, le reste vient de la garde). `CombatClient.reactionEpee` accepte la rapière (sans les variantes « dans le dos » de l'épée d'armes). Lame en travers : entrée en 0,12 s et sortie en 0,15 s pour la rapière (avant : changement de pose d'un coup). La riposte rapière existait déjà.
- Test en Play (réactions déclenchées à la main sur les trois axes : parade, lame en travers, blocage) : aucun saut d'image, console sans erreur (hors `PeauMobileClient`, sans rapport).
- Les scripts Blender de la rapière (`rapiere_lib.py`, `poses.py`, `clips.py`, coups, entrée en garde, passages, fente, défense) sont maintenant dans `sources/blender/`.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_defense_rapiere_20261225`.

## T · Feinte façon For Honor (25/12/2026)

- Blender : `DH_Rapiere_Feinte.blend`, script `feinte.py` (dans `sources/blender/`). Trois temps en 0,5 s : le coup continue un instant (bras qui pousse, épaules engagées, poids sur l'avant), rappel sec (pointe retirée et relevée, bassin qui recule et s'abaisse sur la jambe arrière, buste et tête qui se redressent), petit rebond du poids vers l'avant puis garde de l'axe tenu. Les poses sont reliées par une courbe continue (Catmull-Rom) : pas d'arrêt sec entre deux poses. Aucun contact, poignet ≤ 58°.
- Limite : pieds plantés, le bassin ne peut pas reculer plus loin qu'à l'armement ; le recul se lit par l'engagement juste avant et l'assise sur la jambe arrière.
- Jeu : `RapiereAnimsFeinte` (`dir_Rapier_feinte_<AXE>`, chargé par `RapiereAnims`). `CombatClient.playFeint` : branche rapière, la 1re clé est la vraie pose du coup au moment de T, la feinte de Blender est rejointe en 0,1 s (le coup n'en est pas toujours exactement à l'armement), la rotation de la poignée dans la main (propre aux coups de la rapière) revient en douceur jusqu'au rappel au lieu de sauter à la fin. Les autres armes gardent la feinte générique.
- Test en Play (feinte déclenchée à 0,05 s, 0,15 s et 0,25 s après le début du coup, sur les trois axes) : trajectoire de la lame continue, plus de saut au départ de la feinte, console sans erreur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_feinte_rapiere_20261225`.

### Feinte v2 (25/12/2026, après autocritique)

- La v1 ne vendait rien : bassin 5 à 7 cm, buste 3°, et un « rappel » qui se lisait comme un salut (lame qui se dresse, coude tendu).
- v2 (`feinte.py`, 0,53 s) : engagement avec appel du pied avant (pied levé puis frappé ~13 cm plus loin, genou qui plie, bassin qui descend de 13 cm et avance de 15 cm, buste et main qui partent dans l'axe), rappel sec (coude qui plie, main près de la poitrine, pointe qui reste sur la ligne, bassin qui recule de 17 cm, pied avant qui revient en glissant), reprise avec léger dépassement. La main gauche suit le bassin (elle touchait le torse). Aucun contact ; poignet ≤ 61° (droite), 22° (gauche), 65° (haut, élan de la main réduit de 30 %).
- Test en Play (feinte à 0,05 et 0,15 s du début du coup, trois axes) : pied avant mesuré qui avance de 12 cm puis revient, bassin qui plonge et recule comme dans Blender, trajectoire de lame continue. La v1 est gardée dans `ServerStorage.Sauvegardes.avant_feinte_rapiere_20261225.RapiereAnimsFeinte_v1`.

## Coups sans pas et jambes après un coup (25/12/2026)

- Demande : quand on frappe, les jambes ne doivent plus changer de posture (garder la garde arquée) ; après un coup, les jambes se remettaient parfois à marcher vite.
- Cause du « remarche vite » : pendant l'élan du coup (≈ 6 studs/s), `Locomotion` considère qu'on frappe en marchant (`actK` tombe à 0 dès 1,5 stud/s) et lance des pas en accéléré. Correction : `CombatClient` passe `jambesFixes` à `Loco.pre` pendant une action de rapière (coups et feinte) et `Locomotion` garde alors `actK = actW` (une ligne). Test : après une série droite/gauche/haut/droite, plus aucun pas ne part.
- Coups sans pas (Blender, `coups_sans_pas.py`, démo `DH_Rapiere_CoupsSansPas.blend`) : les trois coups (droite, gauche, haut) gardent les pieds de la garde ; le bassin descend et tourne (genoux qui plient), n'avance que de 18 cm au lieu de 35 (l'élan du jeu porte le reste), le bras garde le même geste. Aucun contact, poignet ≤ 54° / 36° / 47°. Jeu : module `RapiereCoupsSansPas` (clés), lu par `RapiereAnimsAttaques` à la place de KD/KG/KH. La fente en ligne (molette) garde son grand pas.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_jambes_fixes_rapiere_20261225` (Locomotion, CombatClient, RapiereAnimsAttaques).

## F · Brise-garde, réaction de la cible et Molette · se ressaisir (25/12/2026)

Référence For Honor : un brise-garde qui se voit partir (armement lisible), une vraie réaction de la cible qui ouvre sa garde, et un contre (se ressaisir) qui coupe l'avantage de l'attaquant. Adapté à la rapière : coup de pied d'arrêt du pied avant pendant que la pointe reste en ligne (menace conservée), la cible perd sa ligne (lame chassée hors de la ligne), le ressaisir replace la pointe d'un coup sec.

- Blender (`brise_garde.py`, démo `DH_Rapiere_BriseGarde.blend`, planches `_cap/bg*.png`, `_cap/eb*.png`) :
  - `briseGarde` (0,77 s) : poids sur la jambe arrière, genou armé à 0,2 s (pied levé de 0,92), pied qui chasse à 1,1 stud du sol à 0,37 s (contact = `KICK.startup`), retrait, pied replanté. Le bras droit n'est pas écrit : la lame reste tenue par la garde en cours (bras vérifié dans Blender dans le repère du buste).
  - `ebranle_<AXE>` (0,83 s) : buste rejeté (12°), tête qui part, genoux qui plient sur l'arrière, lame chassée selon la garde (droite : grande ouverture à droite ; gauche : lame qui se redresse ; haut : lame qui monte), puis retour en garde. Bras chassé cherché pour garder le poignet ≤ 58°.
  - `ressaisir_<AXE>` (0,33 s) : appuis replantés, buste qui se ramasse, lame qui claque en ligne. `vacille_<AXE>` (0,37 s) : l'attaquant se fait reprendre (stagger de la rapière).
  - Contrôles : aucun contact (main gauche suivie dans le repère du buste), poignet max 53 / 47 / 58 / 60.
- Jeu : `RapiereAnimsBriseGarde` (chargé par `RapiereAnims`) ; `CombatConfig.KICK.rapiere` (anim + petit pas glissé 9 studs/s pendant 0,16 s) ; `CombatClient.kick` joue le brise-garde de la rapière et le pas ; `CombatServer` envoie la même anim aux autres joueurs ; la cible rapière joue `ebranle` (au lieu du stagger générique), le ressaisi joue `ressaisir`, `stagger` d'une rapière = `vacille`.
- `playAnim` : nouvelles anims `dePose` (part de l'anim) : elles partent de la pose où en est le perso (articulations manquantes : celles de la garde tenue) et rejoignent Blender en douceur, même en garde. Corrige les sauts mesurés (1,73 stud en une image au ressaisir, 1,10 au vacille).
- Test en Play (crochets temporaires retirés) : brise-garde sur les 3 axes, ébranlé, ressaisi, vacille : aucun saut d'image (pointe image par image), pied du coup mesuré à 0,84 du sol et 1,9 stud devant. Non testé : un vrai brise-garde entre deux joueurs (pas de second joueur en Studio).
- Notes : brise-garde 90, ébranlé 90, se ressaisir 90, vacille 88 (lisibilité de dos du pied un peu basse).
- Sauvegarde : `ServerStorage.Sauvegardes.avant_brise_garde_rapiere_20261225`.

## Ctrl · Esquiver puis reprendre la garde, et A · esquive de buste + contre-pointe (25/12/2026)

Référence For Honor : l'esquive se transforme en attaque (héros vifs), sans jamais lâcher la garde. Rapière : retraite sautée de l'escrime et inquartata (le buste sort de la ligne pendant que la pointe part).

- Ctrl en garde sans direction : avant, la garde tombait (client ET serveur), la pose debout passait une image puis la garde revenait (saut de pose). Maintenant la rapière garde sa garde comme l'épée d'armes (`Deplacements.dodge`, `CombatServer` Dodge) et joue `dir_Rapier_recul_<AXE>` (Blender `recul.py`, 0,5 s) : charge sur la jambe avant, pied arrière qui part, pied avant qui suit, réception genoux fléchis ; bras droit non écrit (la lame reste celle de la garde). Mesuré : garde tenue du début à la fin, 5,8 studs de recul, aucun saut de la pointe. Ctrl + direction en garde (dash 8 directions) : déjà propre, aucun saut mesuré.
- A (`TechniqueA.TECHNIQUES.Rapier`, branché dans `CombatClient`) : pas de côté arrière gauche (invulnérabilité du dash, validée par le serveur comme un pas de côté, 2,2 studs en 0,22 s) pendant `esquiveBuste` (le bassin glisse à gauche et tourne, le buste se penche, la tête s'efface ; Blender `esquive_buste.py`), puis à 0,245 s `contrePointe` : coup léger du serveur (même dégâts, mêmes temps) dont l'animation est l'estoc sans pas porté buste encore effacé. `startAttack` accepte une animation imposée (`me.animForce`).
- `playAnim` (`dePose`) : nouvelle option `versGarde` : la fin du geste rejoint la garde de l'axe tenu (la contre-pointe finit dans la garde gauche ou haute sans grand balayage). L'esquive tient sa dernière pose jusqu'à la contre-pointe (sinon : saut de 4,9 studs mesuré au départ de l'estoc depuis la garde gauche).
- Contrôles Blender : aucun contact, poignet ≤ 53 (esquive, recul) et ≤ 58 (contre-pointe). Test en Play (crochets retirés) : A sur les 3 axes, recul sur 2 axes : aucun saut, pointe à 3,5–3,8 studs du corps.
- Limite connue : après un déplacement, les pieds repassent de la pose de garde de l'animation (pied avant à 0,78 stud) à la pose d'appui de `AppuisV8` (0,4) : c'est le système de marche, non modifié ici.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_esquives_rapiere_20261225`.

## Deux clics · Fente profonde, coup imparable (25/12/2026)

Référence For Honor : l'imparable se voit venir (armement long, aura blanche du jeu), part d'un coup, et se punit s'il rate. Rapière : la « grande fente » de l'escrime, préparée par un rassemblement.

- Blender (`signature.py`, démo `DH_Rapiere_FenteProfonde.blend`, planche `_cap/sig.png`) : rassemblement (0 à 0,5 s : pied avant qui recule de 18 cm, poids qui s'assoit, buste qui se ferme à 40°, bras replié, pointe sur la cible, prise qui tourne), petit temps d'arrêt, puis grande fente en 0,17 s (pied avant 1,6 stud plus loin, jambe arrière tendue, bassin qui descend de 34 cm, bras tendu à l'épaule), tenue, retour lent en garde (0,47 s). Main gauche dans le dos (repère du buste). Aucun contact, poignet ≤ 60.
- Jeu : `CombatConfig.Rapier.signature = { windup 0,6 ; active 0,167 ; recovery 0,6 ; dmg 24 ; chip 0 ; lunge 14 }` (le serveur gère déjà l'imparable générique : clic droit + clic gauche, aura, ni garde ni parade) ; `RapiereAnimsSignature` recale les clés de Blender sur ces temps. L'animation part de la garde tenue (`dePose`, même sans geste en cours : correction générale dans `playAnim`) et finit dans la garde de l'axe tenu (`versGarde`).
- Test en Play (crochets retirés) : depuis les 3 gardes, aucun saut ; pointe à 3,8 studs du corps à la frappe + 2,5 studs d'élan.
- Note : 91/100 (départ explosif de la fente volontairement sec après le temps d'arrêt).
- Sauvegarde : `ServerStorage.Sauvegardes.avant_fente_profonde_rapiere_20261225`.

## Course, accroupi, pieds au sol et contrôles avant publication (25/12/2026)

Mesures (pointe réelle de la lame à chaque image, voir `revue/mesures_jeu_20261225.md`) :

- **Maj · marche → course → freinage** : à l'arrêt, la rapière tient le bassin de profil (28°). Au départ de la marche, ce
  maintien lâchait à vitesse exponentielle (5,6° de bassin en une image, pointe qui saute de 0,51 stud). Correctif propre
  à la rapière : `holdLegsDoux = 0.3` dans `CombatData.Weapons.Rapier` ; `CombatClient` fait alors sortir la posture sur
  une rampe lissée de 0,3 s (et rentrer sur 0,6 s). Après : 0 saut, bassin 2 à 3° par image, lame à 1,45 stud mini
  du corps, pointe toujours au-dessus du sol. Note 89/100.
- **Départ d'un geste « dePose » depuis le repos** : la fente profonde lancée garde baissée partait de la pose de garde
  (saut de 1,67 stud). `playAnim` part maintenant de la pose affichée (articulations du haut du corps lues sur les
  Motor6D) quand aucun geste n'est en cours. Après : 0 vrai saut.
- **C · accroupi** : `rapier_bas` sans contact (1,06 stud mini), pointe à 1,5 stud du sol au plus bas. Reste un à-coup de
  20° du buste à l'inversion de direction : présent aussi sans arme, donc dans le système de marche → en attente.
- **Pieds au sol** : à l'arrêt, les jambes reprennent la posture de profil par un fondu, les pieds glissent d'environ
  1,1 stud. Le corriger demande un pas de replacement dans la locomotion (AppuisV8) → en attente, question à Fafa.
- **Contrôles avant publication** : planches face / profil / dos de toutes les animations (`_cap/revue_*.png`, 17 clips) ;
  captures Studio depuis la caméra du jeu et une 2e caméra trois-quarts avant (garde, accroupi) : prise lisible, lame
  dégagée du corps ; contacts et à-coups mesurés à 60 img/s et à 30 img/s (une image sur deux) sur course, accroupi,
  coups, feinte, brise-garde, pas de côté et fente : aucun contact, seuls « sauts » restants = départs d'estoc voulus ;
  console sans erreur.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_depose_pose_courante_20261225` (CombatClient, CombatData).

## Relecture indépendante et premier tour de reprise (25/12/2026)

Un relecteur qui n'avait pas vu le travail a noté les 30 points (moyenne 81,5/100, aucun au-dessus de 88 sauf les pas
latéraux à 88). Les auto-notes 88 à 91 étaient trop hautes. Défauts transversaux repris dans ce premier tour :

- **Départ des estocs (p257, p258, p259, p261, p263) et de la fente profonde (p262)** : la fin d'armement s'arrêtait
  puis la frappe partait à pleine vitesse (saut de 0,6 stud à la pointe en une image). Dans Blender, la courbe de frappe
  accélère maintenant sur deux images (`u = 1 - (1 - u ** 1.6) ** 2.2`, fente profonde `** 1.5`), le point d'arrivée et
  les temps ne changent pas. En jeu : pointe à 0,41–0,48 stud/image au départ, plus aucun saut à 60 ni à 30 img/s.
- **Contact caché de la fente profonde** : en contrôlant aussi les images intermédiaires (pas de 0,25 image), l'avant-bras
  droit entrait de 1 cm dans le buste au départ de la fente. Le coude s'ouvre maintenant en partant ; 0 contact à tous
  les pas, poignet ≤ 60. Les trois estocs ont aussi été contrôlés aux images intermédiaires : 0 contact.
- **A lancé garde baissée (p263)** : saut de 1,8 stud au départ de l'esquive. Cause : le départ « dePose » prenait un reste
  de geste périmé (fin du dégainé). Les gestes dePose partent maintenant de la pose réellement affichée à l'image d'avant
  (`s.poseAff`), et l'esquive garde le bras de l'arme tel qu'il est (`brasFige`). Mesuré : 0 saut depuis le repos et
  depuis la garde.
- **Entrée en garde (p252)** : la lame partait d'un coup (0,6 stud en une image, saut à 30 img/s). Fondu de poids sur
  40 % de l'entrée au lieu de 20 %. Mesuré : 0,42 max, 0 saut à 30 img/s.
- Démos Blender rebakées : `DH_Rapiere_CoupsSansPas.blend`, `DH_Rapiere_EsquiveBuste.blend`, `DH_Rapiere_FenteProfonde.blend`.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_depart_estoc_20261225` (modules et CombatClient) ; côté Blender
  `_sauvegardes/avant_depart_estoc_20261225`.

Trouvé en jeu, hors rapière (système de marche, non modifié) : au relâchement de la garde, le bassin remonte de
0,81 stud en une image (Root.Transform Y −1,18 → −0,37) ; la posture basse de garde vient de la locomotion. Visible à
chaque fin de garde.

Encore sous 88 selon la relecture, à reprendre aux tours suivants : gardes droite et gauche (lame trop haute, viser
10–15° au-dessus de l'horizontale), Idle (fourreau vertical vu de dos, bras gauche plaqué), respiration (périodes qui
tombent juste, amplitude invisible), accroupi (main plus haute, avant-bras décollé), avancer/reculer (enjambée de
3,4 studs), défense (poignet 77° vers la quinte), feinte (poignet 61–65°, appel du pied invisible), brise-garde
(coup de pied lisible de dos), recul (le corps ne vend pas la retraite), fente en ligne (écart de 11° jeu/Blender),
planches (lame coupée de profil, images sur les moments clés), captures deux caméras de tous les gestes.

## Changement de touches (25/12/2026, toutes les armes)

- **A = feinte** (`CombatConfig.FEINT_KEY = Q` physique ; avant : T, qui ne sert plus à rien).
- **E = technique spéciale de l'arme** (`CombatConfig.TECHNIQUE_KEY`, avant `TECHNIQUE_A_KEY`). Une invite E à l'écran
  (relever un allié, forge) passe en priorité : la technique ne part pas (`CombatClient.Commandes`).
- **Losange A retiré du HUD** : `HudLosanges` rangé dans la sauvegarde, ligne « A E R / POTIONS » retirée de Paramètres.
- Dans les sections plus haut, « T » désigne l'ancienne touche de feinte et « A » l'ancienne touche de technique.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_touches_A_feinte_E_technique_20261225`.

## Jambes arquées tenues en garde, et E · contournement (25/12/2026)

**Jambes (demande : la posture arquée doit rester pendant tout le clic droit).** Le système de marche a été modifié, dans des
branches réservées à la rapière ; les autres armes gardent leur comportement.

- `Locomotion` : le profil du bassin (31°) dessiné dans Blender est gardé en marchant en garde (il était remplacé) ; pendant un
  geste de la rapière, les pas calculés s'effacent en 0,12 s et l'ancien module de pas est remis à zéro (il gardait l'élan de la
  fente : jambe arrière étirée de 0,86 stud après un coup) ; les inclinaisons d'inertie ne touchent plus au bassin ni aux jambes.
- `Locomotion.AppuisV8` : foulée de garde plus courte (le pied arrière traînait, genou à 10–25°) ; les hanches descendent au lieu
  de tendre un genou ; à l'arrêt, deux petits pas ramènent les pieds dans la posture ; le dash garde le pied droit devant.
- `CombatClient` : pendant un geste de la rapière, les jambes restent celles de Blender (dès 1,5 stud/s, donc à chaque élan, le jeu
  n'en gardait que 10 %) ; au départ d'un geste, elles partent de la pose affichée et le rejoignent en 0,14 s.
- Mesures en Play, image par image, garde tenue : genou le plus tendu 38° en marche + coups + brise-garde + E (29° sur un parcours
  avec inversions rapides, contre 10° avant), 0 pied sous le sol, 0 saut au départ d'un coup en marchant (0,56 stud avant),
  0 anomalie en relâchant / reprenant le clic droit et en pivotant de 220°.

**E · contournement.** Le perso sort de la ligne et tourne de 95° autour de l'adversaire en 0,37 s en le gardant face à lui, puis
porte deux estocs enchaînés. Côté : touche de déplacement tenue (Q ou D), sinon l'axe de garde (droite = droite, le reste = gauche).
Sans adversaire à moins de 11 studs : pas de côté de 6 studs. La caméra suit l'adversaire pendant l'enchaînement, même hors garde.

- Animations Blender (`contournement.py`) : `contourne_G/_D` (12 images, buste couché dans le mouvement, lame en ligne) et
  `pointe_G/_D` (premier estoc, buste encore effacé de ce côté). Second estoc : coup léger normal, sur l'axe de garde tenu.
  Contrôle toutes les demi-images : 0 contact, poignet ≤ 58 (droite) et ≤ 32 (gauche), lame jamais sous le sol.
- Serveur inchangé : un pas de côté (invulnérabilité 0,07 s) puis deux coups légers. C'est le déplacement qui esquive.
- Mesures : 95° à gauche et à droite, touches à 0,7 s et 1,13 s. Contre l'adversaire d'entraînement : 2 estocs sur 3 esquivés (E
  pressé 0,03 et 0,47 s après le départ de l'attaque) ; E pressé 0,05 s avant l'impact ne suffit pas. Il peut bloquer ou parer
  les deux estocs.
- Limite : les autres joueurs voient le pas de côté normal et les coups légers normaux, pas les animations propres au contournement.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_jambes_arquees_et_E_20261225`.

### Jambe avant qui changeait de pose au clic droit (25/12/2026, d'après la vidéo de l'utilisateur)

- **Défaut** : 0,37 s après le clic droit, le genou avant sautait de 0,39 stud en une image (retour inverse à chaque coup et au
  relâchement). Mes mesures précédentes suivaient l'angle du genou et la place des pieds, pas l'orientation de la jambe.
- **Cause** : les poses Blender rentrent le genou avant vers l'intérieur (x 0,08, pied à 0,44) ; les appuis de garde
  (`AppuisV8.finish`, activés quand la garde est montée à 95 %) le mettent au-dessus du pied (x 0,42).
- **Correction** : `Locomotion.jambesArquees`, une seule règle pour la rapière au repos, en garde et pendant les gestes. Bassin,
  flexion et pieds inchangés. Au repos, la semelle arrière reste posée (elle flottait jusqu'à 0,09 stud).
- **Mesures** : genou avant à x 0,36–0,42 à l'arrêt, du repos au relâchement ; 0 saut en garde (clic droit répété, marche, coup, E, Ctrl).
  Le F lève le genou vite : c'est le coup de pied. Reste : au départ de la marche libre, le pied arrière pivote de 20° en une image.
- À faire côté Blender : corriger le genou avant dans les poses sources pour que Blender et le jeu soient identiques.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_genoux_arques_20261225`.

### Clic droit relâché pendant un coup, et pied qui pivote au départ du coup (25/12/2026, d'après la 2e vidéo)

- **Jambes qui se tendent au relâchement** : relâcher le clic droit pendant un coup faisait passer par la posture debout (genou de
  63 à 11° en 0,1 s, puis retour à la posture en 0,8 s). La posture arquée au repos n'était réactivée qu'après 0,25 s
  d'immobilité, et l'élan du coup remettait ce compteur à zéro. Elle reste maintenant prête sous chaque geste (`CombatClient`,
  `gesteR` / `tenir`). Mesuré : genou jamais sous 44° dans la même situation, à l'arrêt.
- **Pied avant qui pivote 0,13 s au départ du coup** : visible sur la vidéo, non reproduit à l'identique en test. Deux protections :
  le raccord des jambes au départ d'un geste passe de 0,14 à 0,22 s, et `jambesArquees` (partie 2, `lo.suite`) garde la place affichée
  d'un pied qui sauterait par rapport au corps (plus de 0,09 stud ou 8° par image à 60 img/s), puis rejoint la nouvelle en 0,2 s.
  Actif à l'arrêt et pendant les estocs ; pas pendant la marche, le coup de pied, les esquives.
- **Mesures** : 1 018 images, trois axes de garde, corps désaligné de 6 à 38°, clics rapides, relâchements en plein coup : 0 saut.
- Vu pendant les tests, non corrigé : collé contre un poteau de la zone d'entraînement, la garde ne pivote plus et le pied avant peut
  monter dessus.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_relachement_garde_20261225`.

### Pas des coups : les pieds glissaient pendant le spam de clics (25/12/2026)

- **Défaut** : chaque estoc fait avancer le corps de 0,75 stud, mais les jambes restaient figées : le perso glissait sur le sol. Les
  mesures précédentes suivaient les pieds par rapport au corps, elles ne pouvaient pas le voir.
- **Correction** : `Locomotion.jambesArquees`, partie 3 (`lo.pasCoup`, extrait dans `sources/Locomotion_pasDesCoups.lua`). Pendant les
  estocs, les pieds sont plantés dans le monde ; l'élan est un vrai pas d'escrime : le pied avant se lève et se pose avec la pointe
  (0,13 s), le pied arrière le rejoint (0,17 s), genoux toujours pliés. Temps, portée et élan des coups inchangés.
- **Mesures** (6 estocs enchaînés, corps avancé de 4,2 studs) : distance glissée pied posé, avant 4,78 → 0,57 ; arrière 4,63 → 0,26.
  Genou le plus tendu 47°. Vérifié aussi en marchant, après E et avec relâchement de la garde.
- Concerne les estocs rapides et la riposte ; la fente en ligne (molette) et la fente profonde (deux clics) gardent leurs propres appuis.
- Planches : `revue/studio_pas_des_coups_1.jpg` et `_2.jpg`. Sauvegarde : `ServerStorage.Sauvegardes.avant_pas_des_coups_20261225`.

### Technique E : second estoc plus vif (25/12/2026)

- Réglage : `CombatConfig.WEAPONS.Rapier.suiteE` (`chainAt` 0,2 ; `duree` 0,65). Extraits : `sources/suiteE_second_estoc.lua`.
- Mesures sur une cible : écart entre les deux touches 0,43 s → 0,32 s ; dégâts inchangés (11 + 11). La main revient bien en arrière
  entre les deux. Les estocs normaux au clic gardent leur rythme (0,43 s). Cliquer pendant le E ne ralentit pas le second coup.
- Vérifié par le serveur : le coup vif n'est accordé qu'une fois, juste après le pas de côté.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_E_deuxieme_coup_20261225`.

### Technique E : elle touche enfin un adversaire qui se défend (25/12/2026)

- **Défaut** (bot du terrain d'entraînement) : 6 estocs du E, 0 touche. Les essais précédents se faisaient sur une cible immobile.
  1. Le bot pivote instantanément : le contournement ne découvrait jamais son flanc, il bloquait ou parait.
  2. Cible en mouvement : l'orientation du joueur arrive en retard au serveur, la pointe passait à côté.
  3. Bot hors du cône de la caméra : pas de cible, pas de côté dans le vide.
  4. Le bot pouvait frapper pendant le contournement (0,07 s d'invincibilité seulement).
- **Règles** (`CombatConfig.WEAPONS.Rapier.suiteE`) : contourné d'au moins 45°, l'adversaire ne peut ni bloquer ni parer le premier estoc
  (`flanc`) ; le second profite de l'étourdissement (0,4 s). La pointe suit la cible (`visee`). Coups évités pendant les premières
  0,25 s (`invincible`). Sans vrai contournement, la garde marche normalement. **Concerne aussi les joueurs entre eux : à équilibrer.**
- **Mesure** contre le même bot : 9 E lancés, 8 avec les deux touches ; le 9e interrompu par un coup reçu 0,32 s après l'appui.
- Sauvegarde : `ServerStorage.Sauvegardes.avant_E_flanc_20261225`.

### Estocs gauche / droite / haut ralentis (25/12/2026)

- `CombatConfig.WEAPONS.Rapier.light` : 0,34 / 0,155 / 0,39 s, `chainAt` 0,75 (avant 0,266 / 0,124 / 0,317, `chainAt` 0,4).
- Coups enchaînés dans le vide : un toutes les 0,79 s (avant 0,52) ; la dague 0,76, l'épée d'armes 0,92, l'épée 1,16.
  Coups qui touchent : un toutes les 0,65 s (avant 0,43). Dégâts et portée inchangés. La riposte suit le même ralenti.
- La technique E garde son rythme : `suiteE.premier` 0,79 et `suiteE.duree` 0,51 compensent le ralenti.
- Raccord entre deux coups (`RapiereRaccords`) : il suit le vrai point d'enchaînement, avancé quand un coup touche (sinon la main sautait).
- Sauvegarde : `ServerStorage.Sauvegardes.avant_ralenti_rapiere_20261225`.

### Attaques légères sans étourdissement (25/12/2026) — toutes les armes

- `CombatConfig.SANS_STUN = { light = true }` : une attaque légère (riposte comprise) n'étourdit plus, n'annule plus le coup en
  préparation et n'efface plus le coup en attente. Vaut pour les joueurs et les PNJ : on peut se toucher en même temps.
- Aucune animation de coup reçu sur une attaque légère (retirée à la demande de l'utilisateur) : le perso continue de marcher, frapper ou
  esquiver. Restent l'éclat rouge, le sang, le son, la caméra et le chiffre de dégâts. Vitesse mesurée : 5,79 studs/s avant et pendant 8 coups reçus.
  Sauvegarde : `ServerStorage.Sauvegardes.CombatClient_avant_retrait_anim_touche_20261225`.
- **Inchangés** : coup de pied, estoc (molette), imparables, coup sauté, coup dans le dos, parades, garde brisée.
- Technique E : le second estoc profitait de l'étourdissement ; il ignore maintenant la garde comme le premier, si le flanc a été pris.
- Mesures : coups enchaînés toujours espacés de 0,80 s en recevant un coup léger toutes les 0,23 s ; 6 E sur 6 avec les deux touches.
- Extraits : `sources/leger_sans_stun.lua`. Sauvegarde : `ServerStorage.Sauvegardes.avant_leger_sans_stun_20261225`.
