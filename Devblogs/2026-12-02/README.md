# Devblog — 2 décembre 2026

Rapport des principaux changements, décisions de conception et travaux en cours sur le projet.

## 1. Végétation d’Aldenord

- **Objectif :** créer une végétation voxel cubique, détaillée et cohérente avec la direction artistique du jeu.
- **Périmètre actuel :** bouleaux ; travail sur les troncs et les branches avant le feuillage.
- **Méthode :** création et validation des assets dans Blender avant toute intégration dans Roblox.
- **Direction visuelle :** volumes cubiques en gradins, formes naturelles, variantes distinctes et dégradé du vert vers les tons automnaux.
- **État :** en cours. Les proportions du tronc, l’irrégularité des paliers, l’écorce, le pied et la structure des branches nécessitent encore des ajustements.
- **Suite :** finaliser et valider le tronc et les branches, puis commencer le feuillage.

## 2. HUD — menu pause

- L’inventaire est associé à **Tab**.
- Le menu Roblox ouvert avec Échap ne peut pas être remplacé par un menu personnalisé via un script de jeu.
- Ordre de navigation envisagé : Carte, Personnage, Journal, Paramètres, Paramètres Roblox, Aide, Quitter le jeu.
- Le panneau a été ajusté avec une largeur d’environ 38 % de l’écran, un fond dégradé et une colonne de navigation resserrée.
- Les onglets sont encore au stade visuel ; leurs pages ne sont pas encore fonctionnelles.
- **État :** conception en cours. Le sélecteur visuel et la touche d’ouverture du menu personnalisé restent à définir.
- **Suite :** finaliser le sélecteur, confirmer la touche d’ouverture et valider la navigation avant de développer les pages.

## 3. Cartes — couleurs et chargement

### Réalisé
- Correction de l’affichage blanc des bâtiments sur la mini-carte : les maisons utilisent des MeshParts avec SurfaceAppearance, ce qui rendait leur propriété Color insuffisante.
- Préparation de couleurs moyennes par type de matériau dans ReplicatedStorage.HUD.MapColors, avec éclaircissement pour la lisibilité et couleur de secours selon le nom des pièces.
- Application de la même correction à WorldMap.
- Sauvegarde de l’ancienne version dans ServerStorage.Sauvegardes.avant_hud_rdr2.
- **Résultat :** les bâtiments sont désormais colorés correctement sur les cartes.

### À faire
- Maintenir une qualité pixelisée constante quel que soit le zoom.
- Précharger la carte une seule fois en arrière-plan pour permettre un affichage instantané.
- Adoucir le dézoom par une moyenne des détails.
- Limiter automatiquement la carte à la zone jouée.

## 4. Cheval — sons et contrôles

### Sons
- Sons de sabots préparés pour la terre, l’herbe, la pierre et le bois.
- Les sons de sabots sont branchés et ont été testés en jeu, avec variation légère de hauteur et limitation du nombre de sons simultanés.
- Le matériau plastique de la carte est associé à la famille sonore de la pierre.
- Le son de souffle est préparé, mais son intégration en jeu reste à effectuer.
- **État :** sabots intégrés ; équilibre sonore à vérifier.

### Déplacements et animations
Fonctionnalités demandées ou à prévoir :
- supprimer l’effet blanc utilisé pour représenter la vitesse ;
- démarrer sans trot automatique et faire progresser l’allure par appuis successifs sur Shift ;
- ajouter le freinage animé et le pivot sur place ;
- adapter les animations de guidage à l’utilisation d’un licol ;
- prévoir l’arrivée au sifflet, le galop, le freinage dérapé et la mise en selle animée.

**État :** les demandes sont définies ; leur intégration complète n’est pas confirmée.

## 5. Météo, environnement et effets de terrain

### Météo et effets visuels
- Le menu admin propose 11 conditions : dégagé, nuageux, brouillard, trois intensités de pluie, orage, deux intensités de neige, blizzard et tempête de sable.
- Les nuages naturels suivent la météo. Les sprites CloudDeck restent désactivés.
- Effets de caméra prévus : gouttes de pluie, givre en blizzard et grains de sable. Ils doivent être masqués sous un toit ou sous l’eau.
- Les éclairs utilisent un overlay 2D afin d’éviter l’assombrissement lié au brouillard Roblox. Leur taille reste à ajuster.
- Les sons de pluie, de vent et de tonnerre sont préparés. Le volume varie selon l’intensité, la pluie est étouffée sous un toit et le tonnerre est retardé après l’éclair selon la distance.
- Le vent est limité au blizzard, à l’orage et à la tempête de sable.
- Des effets de pas et d’éclaboussures sont prévus pour la neige, le sable, la boue, la terre et l’eau.
- Les réglages sont regroupés dans MeteoCorps.Reglages.

### Émotes
- Sept émotes : salut, oui, non, rire, colère, surprise et tristesse.
- Ouverture avec B ou le bouton mobile ; sélection par les touches 1 à 7 ou par clic.
- Les émotes sont visibles par les autres joueurs. Le mouvement s’annule lorsque le personnage se déplace ; le geste du corps est empêché si une arme est tenue, mais la réaction faciale reste possible.
- La demande est vérifiée côté serveur.

### PNJ
- Cinq PNJ de test et un auvent ont été créés pour tester les déplacements, les salutations, l’abri météo et les réactions aux éclairs.
- Ils ont été retirés du monde et rangés dans ServerStorage.Sauvegardes.PNJ_Vivants_ranges en attendant que la ville et leurs maisons soient prêtes.
- Le script PnjVivants est conservé inactif tant qu’aucun PNJ n’est activé.
- **État :** systèmes météo et émotes implémentés selon les tests rapportés ; certains rendus doivent encore être vérifiés visuellement. Les PNJ sont temporairement désactivés.

## 6. Textures de pluie et de neige

- La direction artistique recherchée est sombre, pixelisée et cohérente avec l’ambiance dark fantasy.
- Un pack de neuf textures 128×128 a été préparé : trois variantes de pluie, quatre formes de neige, ainsi que des textures d’ondulation et d’éclaboussure.
- Les textures doivent remplacer les particules trop claires ou trop cristallines et éviter l’apparition d’un fond carré.
- **État :** pack préparé ; intégration en attente de l’import des textures comme Decal dans Roblox.
- **Suite :** intégrer les textures, retirer le contournement du fond carré et ajuster taille et contraste en jeu.

## 7. Animations idle sans arme

- L’idle actuel doit être ralenti et rendu moins répétitif.
- Pistes retenues : respiration de 5 à 6 secondes, pose de repos plus détendue, gestes plus longs et plus lents, intervalles irréguliers d’environ 12 à 25 secondes et transitions plus douces.
- Exemples de gestes : bras croisés, mains dans le dos ou sur les hanches, étirement, bâillement, frottement du visage, observation du ciel ou des mains et ajustement de la ceinture.
- Les expressions faciales peuvent accompagner les gestes ; des réactions contextuelles à la fatigue, à l’effort ou à la météo pourront être étudiées.
- La variation de personnalité propre à chaque personnage n’est pas retenue.
- **État :** direction d’animation définie ; création et intégration du nouveau pack non confirmées.

## 8. Corps et vêtements

- Le diagnostic du corps a révélé des problèmes de déformation au niveau des épaules liés aux poids des os.
- Une version de travail de la tunique a réduit le clipping au torse et aux épaules ; des intersections subsistent au haut des cuisses. Cette version n’est pas intégrée dans Roblox.
- Le module Vetements a été vérifié en jeu avec des coiffes et un haut.
- **Règle de conception :** masquer les parties du corps couvertes par chaque vêtement, plutôt que d’ajouter un ourlet pour cacher les intersections.
  - T-shirt : masquer le torse, les épaules et le haut des bras.
  - Pull à manches longues : masquer également les parties des bras couvertes, dont les avant-bras.
- Chaque vêtement doit déclarer les parties du corps qu’il masque.
- **État :** règle définie ; découpage du corps en pièces et intégration du masquage dans CorpsSquelette à réaliser ou à valider.

## 9. Suivi synthétique

| Sujet | État | Prochaine étape |
| --- | --- | --- |
| Bouleaux | En cours, non validés | Finaliser tronc et branches avant le feuillage |
| HUD pause | Conception en cours | Finaliser le sélecteur et la touche d’ouverture |
| Couleurs des cartes | Corrigées | Vérifier les nouveaux types de pièces si nécessaire |
| Qualité et chargement des cartes | À réaliser | Préchargement et qualité constante au zoom |
| Sons de sabots | Intégrés et testés | Vérifier l’équilibre sonore |
| Contrôles du cheval | À réaliser | Allures, freinage, pivot et guidage |
| Météo et effets | Partiellement implémentés | Vérifier les rendus encore non validés |
| Émotes | Implémentées selon les tests | Vérification en jeu |
| PNJ | Désactivés et sauvegardés | Réactiver lorsque la ville sera prête |
| Textures pluie/neige | Pack préparé | Importer et intégrer les textures |
| Idle sans arme | Direction définie | Créer et tester les animations |
| Corps et vêtements | Règle définie | Implémenter le masquage par vêtement |

---

*Les états indiqués distinguent les éléments testés, les choix de conception et les travaux dont l’intégration reste à confirmer.*
