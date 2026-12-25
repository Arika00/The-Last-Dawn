# V16 : départ collé à une marche, marches hautes, marteau en garde

Statut au 25 décembre 2026. Mesuré en jeu avec `scripts/BancDeMesure.lua` (`B.colle` et `B.hautes`, ajoutés pour l'occasion). Unités : studs et degrés par image à 60 images/s. Seul `AppuisV8` a changé. Sauvegarde : `ServerStorage.Sauvegardes.avant_marches_V16`.

| Point | Avant | Maintenant |
|---|---|---|
| Départ collé à une marche : images où un pied est sous le sol (28 départs) | 82, jusqu'à 0,33 | 0 ou 1 selon la série |
| Marches de 0,71, marche libre à l'épée, montée | 15 images sur 794 | 1 sur 594 |
| Marches de 0,71, marche libre à l'épée, descente | 3 sur 793 | 0 sur 594 |
| Marches de 0,71, marteau en garde, montée | 12 sur 1271 | 0 sur 956 |
| Marches de 0,71, marteau en garde, descente | 8 sur 1276 | 0 sur 955 |
| À-coup du marteau en garde | 27° en montée, 36° en descente | 26° et 20° |

## Causes et corrections

- **Pieds qui s'enfoncent au départ** : la pose « arrêté sur deux marches » gardait la main sur les jambes même une fois effacée. Les autres calculs ne tournaient plus et l'ancienne hauteur du bassin (0,8 trop bas) revenait au départ suivant. Elle rend maintenant la main, et la mémoire du bassin est vidée quand rien n'est affiché ou après un déplacement brusque (téléportation, réapparition).
- **Marches hautes, marche libre** : le pied demandait toute la hauteur de la marche en deux images ; le genou, limité, restait en retard et la chaussure passait dans le coin. La montée du pied est limitée à 10 studs/s, et le calcul dégage le pied réellement affiché.
- **Garde** : le recul de la chaussure quand le talon se lève s'applique aussi aux pas de garde.
- **À-coup du marteau** : le genou se tendait d'un coup, car le pied descendait avant le bassin. Le bassin anticipe, l'extension est adoucie, et un pas entre deux hauteurs dure jusqu'à 0,16 s de plus.
- **Arrêt en descente** : la chaussure passe le bord avant de descendre, et le pied déjà en place se remet à plat.
- **Pentes** : le recul ne réagit qu'au dessus plat d'une marche. Une première version le déclenchait aussi sur les pentes (glisse de 0,57) ; corrigée avant livraison.

## Contrôles

Escaliers de 0,36 à 0,71 : 25° au plus, 0 ou 1 image par passage. Pentes : 22° (une descente sur 7 a eu 5 images à 0,11 à l'arrêt, tout en bas). Garde sur sol plat, 12 armes : 8 à 20°, dagues 27° au premier pas. PNJ : 17°. 30 images/s : 23°. Aucune erreur en console.

## Limites

- En **course** sur les marches de 0,71 : encore 4 images sur 240 en montée où le pied touche, dont une à 0,6 de profondeur.
- La vraie ville n'est pas dans cette place : non testée.
- Pas de nouvel essai à deux joueurs pour cette version.
