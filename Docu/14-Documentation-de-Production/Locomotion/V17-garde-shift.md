# V17 : garde + Shift, moins de petits pas

Statut au 25 décembre 2026. Mesuré en jeu avec `scripts/BancDeMesure.lua` (`B.gs`). Seul `AppuisV8` a changé. Sauvegarde : `ServerStorage.Sauvegardes.avant_garde_shift_V17`.

Shift n'accélère la garde qu'à **mains nues** (`GUARD_RUN` dans `CombatClient`) : 3,5 studs/s sans Shift, 6,8 à 7,4 avec. La vitesse n'a pas changé.

Pas par seconde sur 6 directions : **4,1 à 7,8 avant** (le sens par rapport au corps n'était pas enregistré), **3,2 à 3,9 maintenant**.

| Direction du corps | Maintenant |
|---|---|
| Avant | 3,2 à 3,3 |
| Côtés et diagonales avant | 3,2 à 3,9 |
| Arrière et diagonales arrière | 3,2 à 3,9 |

## Comment

- Au-dessus de 4,4 studs/s (plein effet à 6), les hanches et les pieds tournent vers la direction du déplacement (67° au plus), le buste reste face à l'adversaire. Les jambes font alors de vraies foulées au lieu d'un pas chassé limité à 1 stud.
- Foulée plus longue, presque plus de temps à deux pieds au sol, bassin 0,09 plus bas (0,20 en reculant).
- Limiteur d'articulation et extension douce du genou actifs à cette allure et un court instant après.
- La rapière est exclue. Garde sans Shift et garde armée : inchangées.

## Contrôles

Pieds au sol : glisse de 0,004 au plus. Articulations : 28° par image au plus, changements de sens compris. Mains nues, épée et marteau sans Shift : revérifiés. Aucune erreur en console.

## Limites

- Clic droit + Shift sur les marches de 0,71 : 4 images sur 145 où le pied touche une marche, dans chaque sens.
- Non vérifié à deux joueurs.
