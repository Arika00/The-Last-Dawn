# Dash selon le poids : même trajet, plus de temps

Statut au 27 décembre 2026. Réglages : `ReplicatedStorage.Combat.DashPoids`. Sauvegarde dans la place : `ServerStorage.Sauvegardes.avant_dash_meme_distance`.

Avant, un perso lourd allait moins loin. Maintenant les trois niveaux parcourent la même distance ; seul le temps change, et le geste est ralenti d'autant.

| Niveau | Armes | Pas de côté (4 studs) | Pas en arrière (5 studs) | Roulade (12 studs) |
|---|---|---|---|---|
| Léger | rapière, dagues, arc, mains nues | 0,34 s | 0,34 s | 0,67 s |
| Moyen | épée d'armes, haches, lance, fléau, bâton | 0,44 s (avant : 3,2 studs en 0,38 s) | 0,44 s (avant : 4 studs) | 0,77 s |
| Lourd | grande épée, marteau | 0,56 s (avant : 2,4 studs en 0,44 s) | 0,56 s (avant : 3 studs) | 0,92 s |

- 12 kg d'armure ou plus : un niveau de plus, comme avant.
- Le poids total ne raccourcit plus la roulade. À 75 kg ou plus (corps compris), un perso de niveau moyen garde la roulade lente (0,83 s), sur 12 studs.
- Une roulade enchaînée juste après une autre reste plus courte (8 studs), pour tout le monde.
- Inchangés : délais entre deux pas de côté (0,80 / 0,95 / 1,15 s), endurance, invincibilité, dégâts.
- Le délai entre deux roulades ou pas en arrière suit la lenteur : 0,60 / 0,78 / 0,99 s (avant 0,60 / 0,67 / 0,78).
- PNJ : même durée que les joueurs selon l'arme tenue (non mesuré en jeu).

Mesuré en jeu à la rapière, à l'épée d'armes et au marteau : 4,1 à 4,2 studs de côté, 5,0 à 5,3 en arrière, 12,0 à 12,2 en roulade. La grande épée utilise le même niveau que le marteau, non mesurée à part.
