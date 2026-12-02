# Devblog — 2 décembre 2026

> **Auteur de la contribution : Arika**

Cette entrée regroupe les différents échanges transmis par Arika. Ils couvrent la végétation, le HUD, les cartes, le cheval, les animations, les vêtements, la météo, les effets visuels et les sons. Les dates individuelles des échanges n'étant pas précisées dans le texte transmis, ils sont regroupés ici sous la date de réception du rapport.

## 1. Végétation — bouleaux d'Aldenord

### Objectif et périmètre

- Refaire la végétation de la zone celtique/viking autour d'Aldenord.
- Produire uniquement des **assets** ; aucun terrain ni autre élément de décor.
- Travail exclusivement dans Blender pour le moment. **Aucune modification de Roblox** avant validation des assets par Arika.
- Utiliser les textures et pièces de Conquest Reforged comme références de travail ; les éléments seront refaits avant un éventuel import dans Roblox pour éviter les problèmes juridiques.
- Repartir de zéro et commencer par les bouleaux. L'arbre de la Place du Serment est hors périmètre pour cette étape.

### Travail et décisions

- Les ressources de végétation du mod Conquest Reforged ont été examinées et une liste d'assets à produire a été préparée : arbres, buissons, plantes basses, mousses, lierre et champignons.
- Les autres éléments de végétation (fougères, buissons, fleurs, etc.) sont conservés dans la liste de travail pour des étapes ultérieures ; ils ne doivent pas être mélangés à la livraison actuelle des bouleaux.
- Arika a demandé un dégradé de couleurs allant du vert au ton automnal.
- La première proposition de bouleaux a été rejetée : formes peu naturelles, rendu trop faible par rapport à la référence CR, feuillage en masses rondes et tronc/branches peu crédibles.
- La méthode a été reprise étape par étape : d'abord le tronc, puis les branches, sans feuillage afin de pouvoir juger clairement les volumes.
- Arika a précisé que le rendu recherché doit rester **cubique, en gradins, mais réaliste** : pas de tronc cylindrique ou trop rond. Les branches doivent également conserver une construction cubique cohérente.
- Une nouvelle version cubique du tronc et des branches a été présentée. Les planches de rendu annoncées sont dans le dossier local `Claude_Vegetation/06_planches`, et le fichier de travail Blender annoncé est `02_arbres/Bouleaux_CR.blend`.

### État

- **En cours — non validé par Arika.**
- Le dernier retour critique identifie encore un tronc trop massif, des paliers trop réguliers, une écorce trop uniforme, un pied qui ressemble encore à un socle, des branches trop peu nombreuses/fines et des variantes insuffisamment différenciées.
- Aucun feuillage ne doit être commencé avant validation du tronc et des branches.
- Les fichiers Blender et les rendus sont annoncés comme présents sur le PC dans `C:\Users\Utilisateur\Downloads\LastDawn\Claude_Vegetation\` ; ils ne sont pas ajoutés à ce dépôt par cette entrée.

### Prochaines étapes

1. Affiner le tronc cubique : proportions moins massives et paliers plus irréguliers.
2. Corriger le pied pour qu'il prolonge naturellement le tronc, sans effet de socle.
3. Améliorer l'écorce et les détails de surface.
4. Renforcer et mieux répartir les branches maîtresses.
5. Présenter les rendus sans feuillage pour validation d'Arika.
6. Passer au feuillage seulement après validation.

## 2. HUD — conception du menu pause

### Décisions retenues

- L'inventaire reste sur **Tab** ; cette touche n'affiche déjà plus la liste des joueurs.
- Le menu Roblox Échap ne peut pas être remplacé par un menu personnalisé depuis un script de jeu.
- L'ordre de menu discuté est :
  1. Carte
  2. Personnage
  3. Journal
  4. Paramètres
  5. Paramètres Roblox
  6. Aide
  7. Quitter le jeu
- L'entrée « Personnage » est conservée provisoirement pour la page de statistiques/progression.
- Les onglets ne doivent pas encore ouvrir de pages ; le travail porte d'abord sur leur apparence et leur sélection au survol.

### Tests et ajustements rapportés

- Le test d'interception d'Échap a échoué : Roblox garde le contrôle de son menu et les scripts du jeu ne peuvent ni le bloquer ni le rouvrir à la demande via la méthode envisagée.
- Le script de test temporaire a été supprimé après l'essai.
- Une proposition de menu pause sur une autre touche a été évoquée, mais la touche finale reste à définir.
- Le panneau du menu a été ajusté à une largeur annoncée de 38 % de l'écran, avec un fond dégradé et une colonne de navigation resserrée.
- Arika n'est toujours pas satisfait du sélecteur. Une référence de Kingdom Come: Deliverance 2 doit être fournie pour guider la prochaine correction.

### État

- **Conception en cours.**
- Le remplacement du menu Échap Roblox est considéré comme impossible avec la méthode testée.
- Le sélecteur visuel n'est pas validé.
- La touche d'ouverture du menu personnalisé reste à décider.
- Le comportement des onglets reste volontairement inactif pour le moment.

### Prochaines étapes

1. Recevoir et analyser les références KCD2 du sélecteur.
2. Reprendre le design du survol et de la sélection à partir de ces références.
3. Définir la touche du menu pause personnalisé.
4. Confirmer le contenu final, notamment le rôle de l'entrée « Paramètres Roblox » compte tenu de la limite technique constatée.
5. Ne commencer les pages et leurs fonctionnalités qu'après validation du design.

## Répartition des tâches

| Auteur | Sujet | Tâches / décisions |
| --- | --- | --- |
| **Arika** | Végétation | Définit la direction artistique, fournit les références CR, valide ou refuse les étapes des bouleaux. |
| **Arika** | HUD | Définit les entrées et l'ordre du menu, donne les retours visuels et fournit les références KCD2 à venir. |
| **À confirmer** | Végétation | Réalisation des corrections Blender et préparation des prochains rendus ; la conversation décrit le travail de l'assistant, mais ne confirme pas une validation finale. |

## Points en attente

- Validation par Arika du tronc et des branches cubiques du bouleau.
- Référence KCD2 pour reprendre le sélecteur du HUD.
- Choix de la touche du menu pause personnalisé.
- Clarification de l'entrée « Paramètres Roblox » après le test technique.

---

*Rapport rédigé à partir des conversations transmises par Arika. Les éléments non validés sont conservés comme tels ; aucune heure ni tâche non confirmée n'est ajoutée.*


## 3. Cartes — couleurs, qualité et chargement

### Corrections réalisées

- La mini-carte affichait les bâtiments en blanc parce que les maisons utilisent des `MeshParts` habillés par des `SurfaceAppearance`, tandis que leur propriété `Color` reste gris clair.
- Les textures ne pouvant pas être lues directement par un script de jeu, les 47 textures du village ont été relevées pendant un test. Des couleurs moyennes par type de pièce (tuile, ardoise, bardeau, enduit, pierre, brique, pavés, bois, volets, etc.) ont été préparées dans `ReplicatedStorage.HUD.MapColors`.
- Les couleurs ont été éclaircies pour rester lisibles sur la carte. Pour les pièces inconnues, une couleur de secours est estimée à partir du nom.
- La carte plein écran (`WorldMap`) a ensuite reçu la même correction que la mini-carte. Les éléments existants — relief, tracé rouge et marqueurs — ont été conservés.
- Les anciennes versions ont été sauvegardées dans `ServerStorage.Sauvegardes.avant_hud_rdr2`, dont `WorldMap_avant_couleurs`.
- Arika a confirmé que la correction des bâtiments était réussie.

### Améliorations demandées

- Conserver une qualité constante tout en restant pixelisé, avec le même style visuel qu'au zoom maximal.
- Charger la carte une seule fois en arrière-plan au lancement, puis l'afficher instantanément, au lieu de générer de nombreux petits carrés au fur et à mesure.
- Au dézoom, conserver un rendu doux : la moyenne actuelle doit fondre les détails.
- Limiter la carte à la zone réellement jouée, détectée automatiquement.

### État

- **Couleurs des bâtiments : correction réalisée et confirmée par Arika.**
- **Qualité constante et chargement unique : décisions prises, implémentation non confirmée dans les échanges.**
- Le périmètre souhaité est la zone jouée uniquement.

## 4. Cheval — sons et contrôles

### Sons

- Cinq sons ont été uploadés sur le compte Roblox d'Arika :
  - Sabots sur terre : `138018853951140`.
  - Sabots sur herbe : `89944196807851`.
  - Sabots sur pierre : `89179776228541`.
  - Sabots sur bois : `79548920482195`.
  - Souffle du cheval : `74980082505548`.
- Les quatre planches de sabots contiennent chacune huit coups. Les sons de bois et de pierre ont été retouchés à partir de la version terre.
- Les sons de sabots ont ensuite été branchés et testés en Play sans erreur de chargement. Chaque pas choisit un coup de la planche correspondant au matériau, avec une légère variation de hauteur ; trois sons simultanés au maximum.
- Le sol principal de la map étant classé comme plastique, il a été associé à la famille « pierre ». L'herbe, le terrain et la boue utilisent leurs familles respectives.
- Le souffle a été uploadé mais son utilisation en jeu n'était pas encore branchée dans le dernier état décrit.
- Arika doit encore juger à l'écoute si les sons sont trop forts, trop secs ou trop répétitifs. L'assistant ne pouvait pas écouter le résultat.

### Déplacements et animations demandés

- Supprimer l'effet visuel blanc utilisé pour représenter la vitesse.
- Revoir la progression des allures à la manière de Red Dead : le cheval ne doit pas trotter spontanément au démarrage ; les appuis successifs sur Shift doivent faire monter progressivement l'allure.
- Ajouter une véritable animation de freinage et une animation de pivot/rotation sur place.
- Les animations de guidage doivent tenir compte du fait qu'un cheval se dirige avec un licol.
- L'arrivée au sifflet, le galop, le freinage dérapé, le souffle et la mise en selle animée ont également été évoqués comme prochaines étapes.

### État

- **Sons de sabots : branchés et testés en Play ; rendu sonore à valider par Arika.**
- **Souffle : uploadé, utilisation en attente.**
- **Contrôles et animations du cheval : demandes formulées ; réalisation finale non confirmée.**

## 5. Météo, environnement et effets de terrain

### Effets visuels et systèmes réalisés/testés

- Effets de caméra en style voxel :
  - Pluie : gouttes sur la lentille qui coulent puis disparaissent, plus visibles quand la caméra regarde vers le haut.
  - Blizzard : givre qui s'accumule sur les bords et fond à l'abri.
  - Sable : grains qui filent dans le sens du vent avec un voile ocre.
- Les effets d'écran sont prévus pour ne pas apparaître sous un toit ni sous l'eau.
- Le menu admin comporte 11 météos : Dégagé, Nuageux, Brouillard, Pluie légère, Pluie, Pluie forte, Orage, Neige légère, Neige, Blizzard et Sable.
- Les nuages naturels du ciel suivent la météo. Les nuages en sprites (`CloudDeck`) ont été laissés désactivés, conformément au choix d'Arika.
- Les éclairs ont été retravaillés en dessin 2D par-dessus l'image pour éviter l'assombrissement causé par le brouillard Roblox. Les premiers traits lumineux ont été observés pendant un orage ; leur taille devait encore être ajustée.
- Des sons synthétiques de pluie, vent et tonnerre ont été créés et uploadés. Le volume de pluie et de vent suit l'intensité ; la pluie est étouffée sous un toit. Le tonnerre arrive avec un délai de 0,6 à 6 secondes après l'éclair, avec une tonalité adaptée à la distance.
- Le vent a été corrigé après le retour d'Arika : il ne doit être audible que pendant un blizzard, un orage (Storm) ou une tempête de sable. Les tests rapportés indiquent silence par ciel clair et sous la neige simple, et vent audible pendant le blizzard.
- Des nuages de pas et éclaboussures ont été ajoutés pour la neige, le sable, la boue, la terre et l'eau.
- Les réglages des systèmes météo/terrain sont regroupés dans `MeteoCorps.Reglages`.

### Émotes

- Un système de sept émotes a été préparé : salut, oui, non, rire, colère, surprise et tristesse.
- Ouverture avec B ou le bouton mobile « Émotes », sélection par les touches 1 à 7 ou par clic.
- Les émotes sont visibles par tous ; le corps ne joue pas le geste si une arme est tenue, mais le visage peut tout de même réagir. Le geste s'annule lorsque le joueur bouge et la demande est vérifiée côté serveur.

### PNJ

- Cinq PNJ avaient été créés (Aldric, Maëlys, Gunther, Isaure et Bastien), avec un auvent en bois et des comportements de déplacement, salut, abri météo et réaction aux éclairs.
- Arika a décidé de les retirer temporairement parce que la ville n'est pas terminée et que leurs maisons devront être conçues plus tard.
- Les PNJ et l'auvent ont été rangés dans `ServerStorage.Sauvegardes.PNJ_Vivants_ranges`. Leurs tags ont été retirés afin que les systèmes ne s'exécutent plus sur eux.
- Le script `PnjVivants` est conservé inactif tant qu'aucun PNJ n'est tagué.
- Deux attributs météo (`PhotonWeather`, `PhotonEclairT`) ont été ajoutés dans `PhotonServer` pour la communication avec le système PNJ.

### État

- **PNJ : retirés du monde et sauvegardés pour une réutilisation lorsque la ville sera prête.**
- **Vent constant : correction effectuée selon les conditions demandées et testée.**
- **Émotes et effets météo : implémentation rapportée comme réalisée ; certains rendus (lune, neige, particules claires) n'étaient pas encore vérifiés visuellement.**
- Les sons météo sont synthétiques ; leur qualité reste à évaluer.

## 6. Direction artistique des textures de pluie et de neige

### Retour d'Arika

- La pluie était trop claire et trop carrée, aussi bien à l'écran que dans les précipitations.
- La neige avait un aspect féerique/cristallin qui ne correspond pas à la direction artistique dark fantasy.
- La référence visuelle demandée est une DA pixelisée/128×128, sombre et cohérente avec le jeu.

### Pack préparé

- Un nouveau pack `textures_dark.zip` a été préparé en 128×128 :
  - Trois variantes de pluie : traits fins gris-bleu sombres, irréguliers, sans lueur ni dégradé lisse.
  - Quatre formes de neige : petits flocons irréguliers, ternes, avec quelques pixels plus sombres ; pas de cristaux féeriques.
  - Textures d'ondulation et d'éclaboussure assorties.
- Le pack comprend neuf textures à importer comme **Decal** dans Creator Hub, puis à transmettre sous forme de neuf IDs dans l'ordre indiqué par `LISEZ_MOI.txt`.
- Le but est de remplacer le contournement qui ajoutait un fond carré aux particules.

### État

- **Pack créé et remis ; intégration dans le jeu en attente des neuf IDs Roblox fournis par Arika.**
- Après réception : brancher les nouvelles textures, retirer le contournement, ajuster la taille des flocons et affiner la pluie, puis vérifier visuellement l'absence de carrés.

## 7. Animations idle sans arme

### Problème et décisions

- Arika trouve les animations idle actuelles trop rapides et trop répétitives.
- La base existante combine l'idle Roblox, une respiration d'environ 3,8 secondes et six gestes récurrents.
- Arika a validé les améliorations proposées, **à l'exception de la variation de personnalité par personnage** (idée n°7, explicitement écartée).
- Les pistes retenues :
  - Ralentir la respiration vers 5 à 6 secondes, avec un rythme et une amplitude moins réguliers.
  - Détendre la pose de repos, avec les bras légèrement pliés.
  - Ajouter une quinzaine de gestes plus longs et plus lents : bras croisés, mains dans le dos, mains sur les hanches, étirement, bâillement, frottement du visage, observation du ciel ou des mains, ajustement de la ceinture, etc.
  - Espacer les gestes d'environ 12 à 25 secondes, avec des pauses irrégulières et sans répétition immédiate.
  - Adoucir les courbes et réduire les amplitudes.
  - Faire réagir le visage aux gestes, notamment fermer les yeux pendant un bâillement.
  - Ajouter plus tard des réactions contextuelles (fatigue, effort récent, météo, passage d'un personnage).
- L'utilisateur a demandé si Blender pouvait être utilisé pour faciliter la création des animations.

### État

- **Direction et principes validés par Arika.**
- La variation de personnalité individuelle est exclue.
- La conversation ne confirme pas que le nouveau pack d'idles a été finalisé et intégré.

## 8. Corps et vêtements — masquage des parties du corps

### Diagnostic et travail préparatoire

- Le corps a été téléchargé depuis Roblox et ses vrais poids d'os ont été examinés.
- Le maillage comporte 792 sommets et 592 faces. Il utilise 16 des 21 os disponibles.
- Les zones d'épaule présentent une ouverture liée aux poids du corps lui-même : le haut du bras suit entièrement un os et le flanc du torse un autre.
- Une version de travail de la tunique `shortsleeve_v8.fbx` a été générée avec les poids du corps copiés. Les mesures rapportées montrent un clipping fortement réduit au torse et aux épaules ; le principal reste concerne le haut des cuisses.
- Cette version n'a pas été envoyée à Roblox ni branchée dans le jeu.
- La mise à jour de Studio a ensuite été vérifiée : la place répond, le module `Vetements` charge, les coiffes et la chemise `shortsleeve_v7` se posent, et la caméra suit le personnage en Play.

### Règle de masquage validée

- Arika a demandé une logique similaire à GTA : cacher les parties du corps couvertes par le vêtement, plutôt que d'essayer de corriger les intersections avec un ourlet.
- **T-shirt** : cacher le torse et les épaules/hauts de bras.
- **Pull à manches longues** : cacher les mêmes parties, ainsi que les bras couverts (avant-bras).
- Aucun ourlet ne doit être ajouté comme solution, car les t-shirts concernés n'en ont pas.
- La logique doit être définie par vêtement, afin que chaque vêtement indique quelles parties du corps il masque.
- L'ancien corps doit rester disponible en secours pendant la transition.

### État

- **Règle de conception validée par Arika.**
- Le découpage du corps en pièces et son branchement dans `CorpsSquelette` restent à réaliser/valider dans les échanges transmis.
- Aucun changement final du système de corps en pièces n'est confirmé.

## 9. Répartition générale et points de suivi

| Sujet | État rapporté | Suite |
| --- | --- | --- |
| Couleurs de mini-carte et WorldMap | Corrigées ; résultat confirmé | Rien à reprendre sauf nouveaux types de pièces |
| Qualité et chargement de la carte | Besoin défini | Qualité pixelisée constante, chargement unique en arrière-plan, zone jouée |
| Sons de sabots | Branchés et testés | Écoute et réglages selon retour d'Arika |
| Contrôles/animations du cheval | Demandes formulées | Allures par paliers, freinage, pivot, guidage au licol |
| Vent météo | Correction testée | Rester limité au blizzard, à l'orage et à la tempête de sable |
| Effets météo et émotes | Implémentation rapportée | Vérifier les rendus encore non vus |
| PNJ | Retirés et sauvegardés | Les reprendre quand la ville et leurs maisons seront prêtes |
| Textures pluie/neige dark fantasy | Pack préparé | Importer les neuf Decals et transmettre les IDs |
| Idle sans arme | Direction validée, hors idée n°7 | Produire et tester les nouvelles animations |
| Corps/vêtements | Logique GTA validée | Découper le corps en pièces et brancher le masquage |
| Bouleaux d'Aldenord | En cours, non validés | Corriger tronc et branches avant le feuillage |
| HUD pause | Conception en cours | Référence KCD2, sélecteur et touche à définir |

## Attribution

Les demandes, retours et décisions de conception ci-dessus sont issus des conversations transmises par **Arika**. Les tâches techniques décrites comme effectuées dans ces conversations sont rapportées comme travail de l'assistant ; elles ne sont pas attribuées à Arika comme réalisations techniques. Les tâches futures ou non confirmées restent en attente, sans responsable inventé.
