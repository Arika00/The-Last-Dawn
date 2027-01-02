# Contrôle de toutes les armes (02/01/2027)

Chaque arme jouée en garde : trois coups, estoc, deux clics, E, coup de pied, puis 18 coups au hasard. Chaque image est enregistrée et vérifiée (`sources/outils_controle.lua`) : genoux, chevilles, coudes, poignets, pieds sous le sol, arme et avant-bras dans le corps, sauts d'une image à l'autre.

## Ce qui n'allait pas

| Arme | Défauts relevés |
| --- | --- |
| Haches | jambes qui sautent de 17 à 29° au départ de chaque coup, genoux tordus de 26°, coup de pied avec une hache dans la tête |
| Lance | jambes qui sautent de 24 à 35°, pieds jusqu'à 0,38 sous le sol, hampe dans le bassin |
| Dagues | pieds 0,29 sous le sol, genoux tordus, avant-bras dans le buste à l'estoc |
| Goupillon | bras gauche dans le buste, pieds 0,22 sous le sol |
| Grande épée | pommeau 0,19 dans le buste à l'estoc, jambes étirées si le personnage est déplacé d'un coup |
| Rapière | jambes étirées si le personnage est déplacé d'un coup |
| Marteau | pieds 0,55 sous le sol, avant-bras et manche à travers le buste |
| Épée d'armes | coude gauche replié à 171° en enchaînant après l'estoc |
| Toutes sauf rapière | en pas de côté, le buste suit le bassin et se détourne de l'adversaire jusqu'à 30° |

## Ce qui a changé

- `CombatClient.CorpsPropre` (`sources/CorpsPropre.lua`) : dernière passe sur la pose, pour tous les personnages à moins de 90 studs de la caméra. 0,07 ms par personnage et par image.
- Coup de pied commun (haches, lance, dagues, goupillon, marteau) : la garde tient les bras et l'arme, le coup garde le bassin, le buste et les jambes (`piedSeul` dans `CombatClient`).
- `Locomotion.jambesArquees` : les pieds plantés sont relâchés si le personnage est déplacé d'un coup.
- Dégâts, durées et portées non modifiés.

## Après

- Pieds sous le sol : plus aucun pendant les coups, sauf 0,11 sur une image ou deux en s'accroupissant.
- Genoux tordus ou à l'envers pendant les coups : plus aucun. En marche libre, 14 à 15° sur une ou deux images.
- Jambes au départ des coups : 11 à 22° au plus (35 avant) ; 29 dans les enchaînements très rapides des dagues.

## Restes

- Marteau : ses coups viennent de vieilles captures ; l'estoc et le coup du haut passent les bras et le manche dans le buste. À redessiner.
- Dagues : l'estoc plie le poignet à 120° et l'avant-bras touche le buste. À redessiner.
- Lance à deux mains : hampe 0,15 dans le bassin pendant 3 ou 4 images au coup de droite.
- Goupillon, arc, bâton : pas de coups propres, seuls leurs déplacements comptent.
- Roulade : non modifiée (l'épée y frôle la tête).

Retour en arrière : `ServerStorage.Sauvegardes.avant_controle_armes_20270102`.
