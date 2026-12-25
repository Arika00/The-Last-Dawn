# V15 : finitions, rues de la ville, deux joueurs

Statut au 25 décembre 2026. Mesuré en jeu avec `scripts/BancDeMesure.lua` (gardé aussi dans la place : `ServerStorage.Sauvegardes.Banc`). Unités : studs et degrés par image à 60 images/s.

## Corrigé

| Point | Avant | Maintenant |
|---|---|---|
| Pied dans une marche, montée (escalier de 0,5) | 0 à 10 images par passage | 0 à 2 |
| Premier pas à l'épée : glisse d'un pied | 0,39 à 0,64 | 0,02 le plus souvent, 0,21 au pire sur 4 départs |
| Saut : articulation la plus rapide | 40 à 57° | 30° |
| `PeauMobileClient`, ligne 78 | erreur au lancement, script arrêté | aucune erreur |

- **Marches** : quand le talon se lève, le haut de la chaussure se penche en avant et coupait le coin de la marche suivante. Le pied recule juste ce qu'il faut.
- **Premier pas (T01)** : le pied avant reste planté pendant que le corps passe au-dessus, l'autre se lève vraiment. Si le pied droit est devant (rapière), la capture de départ est jouée en miroir (`startM`). Un pied en l'air ne se raccroche plus au sol en le frôlant : c'était la cause de sauts du genou jusqu'à 52° pendant la mise au point.
- **Saut** : rotation limitée à 21 à 24° par image du décollage à 0,35 s après la réception. Hauteur inchangée (3,7).
- **Bassin devant une marche** : l'amorti de la V14 et l'ancien calcul de hauteur s'additionnaient ; le bassin plongeait de 0,5 au départ. Corrigé.
- **`PeauMobileClient`** : `humProche` était appelée avant d'être définie. Le script s'arrêtait dès qu'un `CorpsSquelette` existait au lancement ; les blessures sur la peau et la peau allégée sur mobile ne marchaient alors plus. La fonction est remontée, rien d'autre ne change.

## Rues de la ville

`ALDENORD_V9` est vide dans cette place, et l'archive `_ARCHIVE_ALDENORD_V9e` ne garde de solide que les maisons. Les rues ont donc été reconstruites pour l'essai avec les mêmes blocs de 0,356 : profondeurs de 0,71, 1,07 et 1,78, plus des marches doubles de 0,71.

Épée d'armes, montée et descente : 24° au plus, 0 à 5 images par passage où un pied touche une marche. Marteau en garde : 11 à 35°.

**La vraie ville reste à essayer.**

## Deux vrais joueurs

Test à deux clients (`StudioTestService:ExecuteMultiplayerTestAsync`), un joueur observé depuis l'écran de l'autre :

| Situation | Articulation la plus rapide | Glisse moyenne |
|---|---|---|
| Marche, épée d'armes | 26° | 0,026 à 0,036 |
| Garde, grande épée | 17° | 0,010 à 0,018 |
| Escalier, montée et descente | 23° | 0,020 à 0,040 |
| Saut | 26° | sans objet |

La garde est bien transmise à l'autre joueur, aucune erreur. Test fait sur un seul ordinateur, donc sans vraie latence internet.

## Ce qui reste

- Départ juste devant une marche : la pointe peut s'enfoncer de 0,07 à 0,18 pendant trois images.
- Marches doubles de 0,71 : la pointe touche encore 1 à 5 images par passage.
- Garde au marteau sur les marches doubles : 33 à 35° ponctuellement.
- Départ aux doubles haches : bras gauche à 30°.

Retour arrière : `ServerStorage.Sauvegardes.avant_finitions_V15`.
