# V11 : phase 4, une arme à la fois

## Fin des contrôles de la V10.8
Garde levée en marchant, rotation la plus rapide d'une articulation des jambes par image : épée + bouclier 23°, lance + bouclier 23°, arc 23°, bâton 23°, escalier (hache) 24° à l'entrée et 27° à la sortie.

## Commun à toutes les armes, sauf la rapière
- `AppuisV8` : tassement du corps propre à chaque arme (`creux`), à chaque pose du pied et au départ (dagues 0,04 ; marteau 0,11).
- Départ en garde (T10) : les genoux se chargent pendant que le corps avance déjà (délai inchangé, 50 à 70 ms). Avant, le bassin sautait de 0,06 à 0,09 vers le haut en trois images ; reste 0,01 à 0,05 à la hache.
- `GardesAxesR15` (`suitLesPas`) : les bras avancent au rythme des pas réels, environ 50 ms après (avant : horloge séparée). Vaut en avant, en arrière et en diagonale ; en pas chassé pur, les bras gardent le rythme des pas.

## A04 : haches
- Hache seule : épaule gauche 40 à 50 ms après la droite ; amplitudes 11° à droite, 9° à gauche.
- Doubles haches (`HachesX`) : le balancement était trois fois plus lent que les pas ; il les suit maintenant. Épaule gauche 40 à 60 ms après la droite, amplitudes 17 à 18° et 13 à 16°. Le poids du corps (CorpsV9) agit de nouveau sur le buste et les bras.
- Entrée en garde des doubles haches : le poignet droit sautait de 29 à 53° en une image ; 23° au plus maintenant, toutes articulations comprises.
- Aucune hache dans le corps sur les images contrôlées (446 en déplacement, plus les entrées et sorties de garde).

## À savoir
- `PoidsConfig.WEAPON_WEIGHT` ne contient pas `Axe` : signalé, équilibrage non modifié.
- Retour arrière : `Sauvegardes.avant_haches_V11`.

# V12 : rapière, marteau, doubles dagues

- Rapière, départ en garde : une image de la marche libre s'intercalait entre la garde immobile et le premier pas ; la jambe droite tournait de 39 à 47° puis revenait. `Locomotion.footLock` garde les jambes affichées pendant cette image, et `AppuisV8` part de l'orientation réelle des pieds. 11 à 14° maintenant. Aucun fichier d'animation de la rapière modifié.
- Marteau (`ServerStorage.ArmesAncienDepart`, « Marteau de recrue ») : départs, déplacements et arrêts en garde contrôlés dans cinq directions, 16° au plus par image, aucune entrée dans le corps. 2,4 à 2,9 pas par seconde contre 3,5 à 4,7 aux dagues.
- Doubles dagues (A05), en garde :
  - la tête varie de 0,03 à 0,04 stud en déplacement (0,09 à 0,22 en début de travail ; seuil 0,05). Le rebond de la capture tournait sur une autre horloge que les pas ;
  - le pied se pose par l'avant et non par le talon ;
  - les bras suivent les pas (50 ms après), épaule gauche 50 à 60 ms après la droite, 10,6° et 9,1° ;
  - 25° au plus par image au départ, 23° à l'entrée en garde en marchant ; aucune dague dans le corps.
- Des mesures « dagues » plus anciennes ont pu être faites avec une seule dague ; celles-ci le sont avec les deux.
- Retour arrière : `Sauvegardes.avant_dagues_V12`.
