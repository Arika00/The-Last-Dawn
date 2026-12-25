# V13 : fin des phases 4, 5 et 6

> **Complété par la [V14](V14-rapiere-escaliers-marche-lente.md)** : rapière, escaliers et marche lente. Les notes 84 et 85 de ces trois points, et les lignes J01 et A11, sont remplacées par celles de la V14.

Statut au 25 décembre 2026. Mesures faites en jeu avec le banc `scripts/BancDeMesure.lua`, sur le personnage du joueur sauf mention contraire. Unités : studs et degrés. « Par image » = à 60 images/s.

## Ce qui change

- **Genoux en garde (J03)** : la posture en déplacement était devenue trop basse (65 à 79° de flexion moyenne ; l'ancienne version, mesurée avec le même outil aux haches, était à 52°). Elle est réglée arme par arme : 43 à 64° en avant et en arrière, 54 à 62° de côté. Exception : rapière de côté, 85 à 87°.
- **Garde immobile (T09)** : la grande épée était totalement figée et le bassin des doubles haches ne bougeait pas. Le poids passe maintenant d'une jambe à l'autre (0,06 stud), pieds immobiles.
- **Garde levée ou baissée (T05, T06)** : les bras et l'arme ne sautent plus. Avant : 70° à la lance, 59° à la grande épée, 161° à la main gauche du marteau. Maintenant : 32° au plus pour une articulation, 45° au plus pour l'arme (sortie de garde à la grande épée).
- **Armes longues et sol (A06, A07, A10)** : au départ de la course, le bâton passait à 0,45 sous le sol ; il reste au-dessus (0,01 à 0,03). Lance : de -0,14 à +0,13. Le marteau traîné frotte le sol exprès.
- **Pieds et image affichée** : la pose est calculée pour l'endroit où le corps sera après la physique. Les pieds posés ne tremblent plus.
- **Poids des armes (F02, F05)** : arc, épée, bâton et lance suivent la main avec leur propre retard. Fourreau de hanche avec sa propre inertie, 4° au plus.
- **Vie (D01, D03, J04)** : respiration irrégulière, pas jamais identiques.
- **Marche lente (D04)** : sous 4,4 studs/s, la foulée raccourcit au lieu de passer au ralenti. À 2 studs/s : 1,4 pas/s contre 0,9. La marche normale garde sa vitesse et ses gestes ; seule la longueur des pas varie de 3 %.
- **PNJ et autres joueurs** : cheville sans claquement au premier pas (48° avant, 29° au plus maintenant).
- **`PoidsConfig`** : `Axe = 2,2` (kg) ajouté. C'est un réglage de jeu : deux haches donnent environ 6,6 % de vitesse de course en moins et 4 % de marche en moins.

## Bug trouvé et corrigé pendant le contrôle

Si la rapière était la première arme mise en garde de la partie, toutes les autres armes gardaient ensuite sa posture basse (0,36 stud trop bas). Une moyenne était rangée par nom d'animation, or la rapière remplace ces animations par les siennes. Elle est rangée par capture.

## Les six mesures de l'audit, doubles haches

| Mesure | V7 selon l'audit | V7 remesurée | V13 | Cible | Atteint |
|---|---|---|---|---|---|
| Écartement en recul | 1,07 à 1,12 | 0,84 à 1,54 | 1,08 à 1,17 | 1,0 à 1,2 | oui |
| Écartement en latéral gauche | 0,71 à 1,91 | 0,79 à 1,85 | 0,71 à 2,70 | 0,80 à 1,85 | **non** (pas larges demandés par Fafa) |
| Genoux, marche avant en garde | 60° | 52° (36 à 74) | 62° (39 à 84) | environ 57°, amplitude de 20° | à 5° près |
| Genoux, recul | 56° | 52° (40 à 73) | 56° (37 à 73) | environ 57°, amplitude de 20° | oui |
| Genoux, garde immobile | 57° | 58° | 58°, bassin 0,06 | environ 57°, transfert lent | oui |
| Glisse d'un pied en appui | jusqu'à 0,53 (pied proche du sol) | 0,028 | 0,015 | 0,05 au plus | oui |

La V7 a été remesurée en coupant l'attribut `V8` ; quelques ajouts récents restent actifs dans ce mode. Pour l'écartement, la V7 inclut le premier pas.

## Notes

Ces notes sont celles de Claude, d'après les mesures. Elles ne remplacent pas l'avis du créateur.

| Point | Note | Preuve |
|---|---|---|
| A01 sans arme | 90 | 17° au plus par image, bras jamais en miroir exact |
| A02 épée d'armes | 91 | genoux 56 et 51°, glisse 0,02, buste droit |
| A03 grande épée | 90 | l'arme suit le bassin, garde immobile vivante |
| A04 doubles haches | 92 | tableau ci-dessus ; épaules décalées de 40 à 50 ms |
| A05 doubles dagues | 90 | tête : 0,03 à 0,04 ; 0,056 en recul pour un seuil de 0,05 |
| A06 lance | 91 | pointe au-dessus du sol au départ, 33° au plus à l'entrée en garde |
| A07 lance et bouclier | 89 | centre du bouclier stable au buste ; -0,08 au sol en demi-tour |
| A08 épée et bouclier | 88 | bouclier 0,077 au plus par rapport au buste (seuil 0,15) |
| A09 marteau | 88 | genoux 54 et 49°, 2,5 à 2,7 pas/s ; le volume de collision touche la cuisse sur 1 à 5 images sur 66, invisible à l'image |
| A10 bâton | 90 | plus sous le sol, un pas sur deux |
| A11 rapière | **84** | glisse jusqu'à 0,06 et 0,10 en inversion de côté ; genoux à 85° de côté |
| A12 arc | 90 | aucune collision, port relâché |
| F01 masse | 89 | tassement, poussière et son suivent la force de l'appui |
| F02 poids des armes | 89 | retard et tassement propres à chaque arme |
| F03 équipement | 88 | 4,3° à l'arrêt, 0,4° en marche régulière |
| F04 impulsions | 87 | précharge visible, une poussée par pas |
| F05 corps entier | 87 | ordre bassin, buste, arme sur la plupart des inversions, pas toutes |
| F06 lourd et léger | 91 | jambes seules : 8 armes reconnues sur 8 par la mesure |
| D01 respiration | 90 | cycles de 5,6 à 8,1 s, tous différents |
| D03, J04 variation | 88 | chaque pas différent, sans glisse |
| D04 marche lente | **85** | cadence corrigée ; glisse 0,04 à 0,10 |
| J03 genoux | 91 | voir plus haut |
| T05, T06 garde | 88 | voir plus haut |
| T09 arrêt en garde | 91 | poids qui bouge sur toutes les armes |
| Pentes | 88 | 20 et 30° : 21° au plus en garde, 29° en marche |
| Escaliers | **84** | jusqu'à 30° par image en descente ; un pied peut mordre une marche |
| 30 images/s | 90 | 25° au plus, glisse 0,028 au plus |

## Les 63 points

| État | Points |
|---|---|
| Fait, critère mesuré cette fois-ci ou en V10.8 à V12 | D01, D03, D15, D16, J03, J04, J10, P05, P06, T05, T06, T07, T08, T09, A01 à A10, A12, F01 à F06 |
| Fait dans les phases 1 à 3, comportement contrôlé, critère exact non remesuré | D02, D05 à D10, D13, J05, J06, J08, J09, P01 à P04, P07 à P09, T01 à T04, T10 |
| Partiel | D04, D11, D12, D14, J01, J02, J07, A11 |
| Non fait | aucun |

Pourquoi partiel :

- D11, D12, D14, J07 : écart minimum de 0,69 à 0,79 (cible 0,80) et maximum de 2,7 (cible 1,85). Les pas larges sont une demande de Fafa.
- J01, J02 : en garde, les seuils sont tenus. En marche libre, la glisse est de 0,03 à 0,06 et il n'y a pas de double appui, parce que Fafa a demandé de garder cette marche.
- D04, A11 : voir les notes.

## Non testé ou hors sujet

- Pas d'essai avec deux vrais joueurs. Un PNJ déplacé par le serveur passe par le même calcul.
- Le test « deviner l'arme avec les jambes seules » a été fait par la mesure, pas par une personne.
- Goupillon reporté. Attaques non modifiées : la main du marteau y tourne de plus de 130° en une image, dans l'ancienne version aussi.
- Coût : environ 1,2 ms par image pour deux personnages, contre 1,07 (mesuré avant les derniers ajouts).
- `PeauMobileClient`, ligne 78 : erreur « attempt to call a nil value » vue deux fois au lancement. Script extérieur à ce travail, non touché.

## Retour arrière

`ServerStorage.Sauvegardes.avant_nuit_V13`.
