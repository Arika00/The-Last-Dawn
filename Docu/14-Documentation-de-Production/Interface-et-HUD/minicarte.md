---
title: "Mini-carte"
category: "Production"
status: "mixte"
source: "Travail de production de l'interface (Roblox Studio)"
---

# Mini-carte

La mini-carte est ronde, placée en bas à droite, avec le nord fixe en haut et une flèche rouge pour le joueur. Elle n'affiche aucune icône de monstre ni de joueur.

## Rendu « maquette »

L'intérieur est dessiné en vue inclinée, comme une maquette, à partir d'un relevé du terrain en cases de 2 studs. L'approche s'inspire de celle du mod Minecraft Diorama (carte voxel inclinée avec ombres) ; le code est une implémentation propre en Luau.

- **Vue :** inclinée à 50 degrés, relief exagéré d'environ 25 %.
- **Soleil :** au nord-ouest. Ombres portées sur une portée de 9 cases ; les faces tournées vers le sud sont plus sombres.
- **Coins :** légèrement assombris quand des voisins sont plus hauts.
- **Falaises :** un trait sombre souligne l'arête quand la chute dépasse 6 studs.
- **Finesse :** deux sous-pixels par case, affichage lissé (pas de pixel art).
- **Relevé :** lancers de rayons verticaux, avec un budget par pas pour ne pas peser sur le jeu ; chaque case est revérifiée au bout de 20 secondes.

## Contour et repères

Le contour est un anneau noir fin (environ 2 % du diamètre), dessiné net. Quatre repères sont alignés sur les lettres N, E, S, W, qui se trouvent juste à l'intérieur du bord.

## Couleurs des bâtiments

Les bâtiments sont des pièces dont la couleur vient d'une texture (`SurfaceAppearance`). La propriété `Color` de ces pièces reste un gris clair, d'où des bâtiments blancs sur la carte, et la texture n'est pas lisible depuis un script du jeu.

Les couleurs moyennes par type de pièce (tuile, ardoise, bardeau, enduit, pierre, brique, pavés, bois, volets) ont donc été relevées une fois dans les textures et rangées dans le module `ReplicatedStorage.HUD.MapColors`. La carte les éclaircit légèrement pour rester lisible. Pour une pièce absente du module, la couleur est devinée d'après son nom. Le module est partagé avec la [carte plein écran](carte-plein-ecran.md).

Si de nouveaux types de bâtiments ou de nouvelles textures sont ajoutés, il faut relever de nouveau leurs couleurs.

## Marqueurs

`MiniMapPings` affiche les marqueurs de la carte plein écran. Il a été adapté à la vue inclinée : il tient compte du recul de la vue et de la hauteur du sol sous chaque marqueur. Cette adaptation n'a pas été testée avec un vrai marqueur.

## Réglages

Inclinaison, relief, hauteur et direction du soleil, lumière, portée des ombres et seuil de falaise sont des constantes en tête du script `MiniMap`. La taille se règle dans le menu Paramètres.

## À vérifier

- Une tache sombre (cases sans relevé) a été vue autour du joueur sur un toit ; sa cause n'est pas confirmée.
- Le coût en images par seconde n'a pas été mesuré.
- Sur les toits en pente, de fines rayures sombres restent visibles (effet d'escalier des cases).

---

## Pages de la même catégorie

- [HUD en jeu](hud-en-jeu.md)
- [Carte plein écran](carte-plein-ecran.md)
- [Roue rapide](roue-rapide.md)
- [Menu et inventaire](menu-et-inventaire.md)
- [Direction artistique de l'interface](direction-artistique-interface.md)
- [Grimoire en jeu](grimoire-en-jeu.md)
- [Suivi et à faire](suivi-et-a-faire.md)
