# V18 : buste en garde + Shift, clic droit en pleine course

Statut au 25 décembre 2026. Sauvegarde : `ServerStorage.Sauvegardes.avant_buste_V18`. Scripts changés : `AppuisV8` (publié ici) et `Locomotion` (non publié, dépôt public).

## Clic droit en pleine course : le perso glissait sans faire de pas

- Cause : en garde, toute vitesse au-dessus de 8 studs/s passait pour une esquive, qui fige les jambes. Elle ne se terminait que sous 6 ; or Shift garde le perso à 7,4. La glisse durait donc tant que Shift restait appuyé.
- Correction : seule une **hausse brusque** de vitesse compte comme une esquive, et elle se termine dès que la vitesse redevient stable.
- Mesuré après le clic : mains nues 3,9 pas/s tout droit et 3,4 vers la droite, épée d'armes 2,9, marteau 3,2. L'esquive (Ctrl) en garde marche toujours et la course reprend après.

## Buste

- Cause : la pose de garde recouvrait le buste. Il restait raide et tournait d'un bloc avec les hanches.
- `Locomotion`, fonction `busteShift`, jouée en dernier : le buste ne garde qu'un tiers de la rotation des hanches, penche vers la marche (11° en avant, 8° de côté), les épaules bougent de 5° à chaque pas, la tête reste face à l'adversaire. La main basse remonte devant le ventre au lieu de pendre.
- Ne joue qu'en garde rapide (au-dessus de 4,2 studs/s) : la garde normale et les armes ne changent pas.

Articulations des jambes : 27° par image au plus, 28° en changement de sens. Aucune erreur en console.

## Non vérifié

Deux joueurs ; lance et autres armes pour le clic droit en course.
