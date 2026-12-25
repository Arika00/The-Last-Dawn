# V14 : rapière, escaliers, marche lente

Statut au 25 décembre 2026. Mesuré en jeu avec `scripts/BancDeMesure.lua`. Unités : studs et degrés. Escalier d'essai : 14 marches de 0,5 de haut et 1,3 de profondeur.

## Rapière (A11)

- Genoux de côté : 85 à 87° avant, 60 à 62° maintenant. En avant et en arrière : 63 à 65°.
- Glisse : 0,022 au plus, inversions comprises. **Correction de la V13** : la glisse annoncée (0,06 à 0,10) venait surtout de l'outil, qui comptait les images où la semelle rase le sol en décollant. Le pied posé ne bouge pas.
- Aucun fichier d'animation de la rapière modifié.

## Escaliers

| Mesure (épée d'armes, sans garde) | V13 | V14 |
|---|---|---|
| À-coup moyen de la tête, descente | 0,074 | 0,017 |
| À-coup moyen de la tête, montée | 0,028 | 0,014 |
| À-coup le plus fort, descente | 0,30 | 0,11 |
| Articulation la plus rapide, par image | 30° | 26° |
| Images où un pied mord une marche, montée | 12 sur 644 | 1 sur 642 |

Causes et corrections :

- **Le corps s'enfonçait pendant une image à chaque marche.** La physique fait tomber le personnage d'un cran juste après le calcul de la pose. La hauteur prévue est rendue au moment de l'affichage (`hauteurPrevue`, par le `C0` de l'articulation `Root`, rétabli à l'image suivante). Actif au sol seulement.
- **Le bassin réagissait trop sèchement.** Sa hauteur suit maintenant un ressort amorti qui connaît la vitesse moyenne de montée ou de descente.
- **Le pied se levait trop tard.** Il regarde la marche 0,10 s à l'avance (0,04 avant), garde 0,10 de place devant la pointe, et reste au-dessus du bord quand il se range à l'arrêt.

Pentes de 20 et 30° : 25° au plus par image. À-coup moyen de la tête divisé par 2 à 3.

## Marche lente (D04) et marche normale (J01)

- Le talon se lève maintenant en pivotant sur la pointe, qui reste au même endroit. Avant, la pointe reculait à la fin de chaque appui.
- Glisse moyenne sur un PNJ : 0,032 à 0,039 entre 2 et 4 studs/s (jusqu'à 0,10 avant). Seuil de l'audit : 0,03.
- Marche normale : 0,017 à 0,029 en moyenne (0,03 à 0,06 avant). **Seuil atteint.** La vitesse et les gestes ne changent pas.
- Un PNJ réglé sous 4,4 studs/s part directement en petite foulée : son premier pas patinait de 0,6.

## Contrôles après modification

- Garde, 6 armes, 4 directions : 20° au plus par image, glisse de 0,024 au plus, rien sous le sol.
- Escalier en garde (épée, marteau, rapière) : 30° au plus.
- Course, course dans l'escalier, 30 images/s : rien de cassé.

## Notes de Claude

Rapière 91, escaliers 90, marche lente 88.

## Ce qui reste

> Repris dans la [V15](V15-finitions-et-deux-joueurs.md).

- Montée d'escalier : la pointe peut encore effleurer la contremarche quand le talon se lève (0 à 10 images sur 640 selon les passages).
- Premier pas à l'épée d'armes : un pied peut traîner de 0,2 à 0,4 en quittant la pose de repos. Laissé tel quel, Fafa a demandé de garder ce départ.
- Décollage du saut : jusqu'à 56° en une image, déjà présent avant.
- Pas d'essai dans les escaliers de la ville ni avec deux vrais joueurs.

Retour arrière : `ServerStorage.Sauvegardes.avant_trois_points_V14`.
