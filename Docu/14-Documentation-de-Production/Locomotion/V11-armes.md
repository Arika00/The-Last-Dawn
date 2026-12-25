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
- Rapière : au départ en garde, le pied droit tourne de 38 à 47° en une image. Non corrigé (autre session).
- Marteau : réglages posés, non testé (absent du dossier d'armes).
- Retour arrière : `Sauvegardes.avant_haches_V11`.
