---
title: Manuel opérationnel de construction d'Aldenord
tags: [aldenord, guide, production, construction, workflow]
statut: guide de travail - règles à confirmer selon les décisions validées
date: 2026-11-26
---

# Manuel opérationnel de construction d'Aldenord

Retour : [[00 - Index]]

> [!abstract] À quoi sert ce document ?
> C'est le document qu'on ouvre quand on veut réellement construire quelque chose. Il transforme les recherches du Vault en étapes de production : **si on veut faire X, voilà ce qu'il faut préparer, construire, vérifier et valider.**

## 0. La règle absolue : ne pas confondre idée, proposition et décision

Avant de construire, vérifier le statut de chaque règle :

- **VALIDÉ** : présent dans [[Décisions validées]]. On l'applique.
- **À VALIDER** : présent dans un rapport ou dans ce guide. On ne le considère pas comme obligatoire tant que le créateur ne l'a pas approuvé.
- **À DÉFINIR** : information technique ou artistique encore inconnue. On ne l'invente pas.

Le voxel est notre technique de construction, pas notre limite de réalisme. L'objectif visuel est plus réaliste que Minecraft et Vintage Story, tout en conservant une construction voxel.

---

# 1. Le pipeline général — pour chaque chantier

Aucun bâtiment ou morceau de ville ne part directement en modélisation finale.

1. **Définir le besoin** : qu'est-ce qu'on construit, où, pourquoi et pour qui ?
2. **Lire le contexte** : quartier, fonction, relief, rues, bâtiments voisins, vues et accès.
3. **Rassembler les références** : références historiques, architecturales et visuelles pertinentes.
4. **Écrire une fiche de chantier** : fonction, dimensions à confirmer, matériaux, silhouette, accès, contraintes.
5. **Faire l'implantation** : emprise au sol, niveaux, accès, raccords aux rues et aux bâtiments voisins.
6. **Faire un test de volume** : silhouette et proportions simples, sans détails.
7. **Valider le volume et l'implantation** avant de détailler.
8. **Construire le modèle dans Blender**.
9. **Faire la passe de finition** : matériaux, profondeur, usure, végétation, accessoires et éclairage.
10. **Contrôler le résultat** depuis les parcours réels du joueur et à plusieurs distances.
11. **Valider le rendu Blender**, puis seulement après **importer et tester dans Roblox**.
12. **Mettre à jour la documentation** : décision validée, rejet, question ouverte ou historique selon le résultat.

Référence technique : [[R08 - Rulebook technique]].

## Porte de validation avant Blender

Ne pas passer à la modélisation détaillée tant que ces points ne sont pas clairs :

- [ ] Fonction du lieu connue.
- [ ] Quartier et emplacement définis.
- [ ] Accès et circulation compris.
- [ ] Emprise et niveaux compatibles avec le plan.
- [ ] Silhouette validée.
- [ ] Références et palette identifiées.
- [ ] Contraintes techniques connues ou explicitement notées comme inconnues.

---

# 2. Si on veut construire une rue

## Étapes

1. **Déterminer sa fonction** : relier la porte, une place, le château, un quartier, un service ou un point de vue.
2. **Lui attribuer une catégorie** : principale, secondaire, ruelle L, M, S, escalier ou rampe.
3. **Tracer son parcours sur le plan** avant de poser les maisons.
4. **Vérifier le relief** : pente, paliers, escaliers, murs de soutènement et changements de niveau.
5. **Définir les accès** : portes, arches, entrées de boutiques, passages de service.
6. **Implanter les bâtiments des deux côtés** en gardant la largeur utile.
7. **Traiter les extrémités** : la rue doit aboutir à un lieu, un passage, une porte ou un cul-de-sac assumé.
8. **Ajouter les repères** : place, tour, bannière, enseigne, façade remarquable ou vue sur un monument.
9. **Contrôler toute la longueur** : largeur constante, absence d'obstacle, pas de trou entre les constructions.

## Contrôle obligatoire

- [ ] La rue mène quelque part et sa fonction est compréhensible.
- [ ] Sa catégorie est définie ; pas de largeur improvisée.
- [ ] Aucune maison ne déborde dans la circulation.
- [ ] Les entrées de ruelles reçoivent leur arche selon la règle validée.
- [ ] Aucun trou involontaire entre maisons, arches, murs et remparts.
- [ ] Les rues principales permettent le passage prévu.
- [ ] Le joueur peut lire la direction sans dépendre uniquement d'une carte.

**Attention :** les largeurs exactes en studs restent à recalculer lorsque l'échelle technique sera définitivement fixée. Ne pas traiter les valeurs provisoires de [[R02 - Hiérarchie des rues]] comme des dimensions finales.

Références : [[R01 - Anatomie d'une ville médiévale]], [[R02 - Hiérarchie des rues]], [[R03 - Relief et niveaux]].

---

# 3. Si on veut construire un îlot de maisons

## Étapes

1. Délimiter l'îlot entre les rues et les ruelles.
2. Définir les parcelles : étroites et profondes, adaptées à la densité de la ville.
3. Placer les volumes principaux avant de détailler les façades.
4. Coller les maisons pour former un front urbain continu.
5. Varier les largeurs, hauteurs, étages, encorbellements, toitures et silhouettes.
6. Placer les arches et passages prévus dans le plan.
7. Adapter les matériaux et l'état d'usure au quartier et au statut du bâtiment.
8. Réutiliser les modèles validés sans créer une répétition visible : orientation, assemblage, hauteur et voisins doivent varier.
9. Vérifier les raccords de murs, les limites de parcelle et les vues depuis la rue.

## Règles déjà validées à appliquer

- Maisons collées en îlots serrés.
- Aucune cour arrière.
- Aucune maison identique ; objectif d'environ 80 modèles uniques réutilisés.
- Rez-de-chaussée en pierre, colombages, encorbellements et toits raides dans la direction architecturale validée.
- Maisons non accessibles, sauf boutiques et futures maisons de guilde.
- Dégradé d'usure en bas des murs ; textures pixel art 64×64 minimum selon la décision existante.

## Contrôle obligatoire

- [ ] L'îlot suit le plan validé.
- [ ] Pas de cour arrière.
- [ ] Pas de maison copiée-collée de façon évidente.
- [ ] Les façades forment une rue continue et crédible.
- [ ] Les encorbellements ne bloquent pas les passages.
- [ ] Les raccords entre maisons ne laissent pas de vide.
- [ ] Les ouvertures et les toits restent cohérents avec les accès prévus.

Références : [[R01 - Anatomie d'une ville médiévale]], [[R04 - Îlots et implantation]], [[R08 - Rulebook technique]].

---

# 4. Si on veut construire un bâtiment

## Étapes

1. **Écrire sa fonction** : logement, boutique, atelier, auberge, bâtiment militaire, stockage, administration, etc.
2. **Choisir son emplacement selon sa fonction**, pas uniquement parce qu'il reste un espace vide.
3. **Définir sa classe visuelle** : bâtiment ordinaire, bâtiment remarquable ou monument.
4. **Étudier les bâtiments voisins** : hauteur, matériaux, alignement, accès et style.
5. **Créer une silhouette simple** : corps principal, annexes, tours, porches, toiture.
6. **Tester la silhouette à distance** et depuis la rue.
7. **Construire les grandes masses** avant les ornements.
8. **Ajouter la profondeur** : socle, retraits, avancées, encadrements, épaisseur des murs, supports.
9. **Définir une palette par parties** : soubassement, murs, bois, toiture, métaux, détails.
10. **Ajouter les signes d'usage** : enseigne, outils, stockage, mobilier, traces d'entretien ou d'usure.
11. **Vérifier les côtés et l'arrière** : le bâtiment doit rester crédible depuis tous les angles accessibles.
12. **Aménager l'intérieur uniquement si le bâtiment est accessible ou si son intérieur est visible.**

## Contrôle obligatoire

- [ ] On comprend à quoi sert le bâtiment.
- [ ] Son implantation est logique dans le quartier.
- [ ] Sa silhouette fonctionne de loin.
- [ ] Ses proportions fonctionnent à hauteur du joueur.
- [ ] Les matériaux ne forment pas une grande masse uniforme.
- [ ] Les façades ont de la profondeur, pas seulement une texture.
- [ ] Les côtés et l'arrière ne sont pas des façades oubliées.
- [ ] Les détails renforcent la fonction et l'identité.
- [ ] Le niveau de détail reste compatible avec Roblox et les performances.

## Cas particulier : bâtiment majeur ou monument

Ajouter ces étapes :

- Choisir son rôle de repère dans la skyline.
- Identifier depuis quelles rues et places il doit être visible.
- Prévoir son approche et sa découverte : compression du parcours, seuil, ouverture de la vue si cela sert la scène.
- Travailler la silhouette et les masses avant les détails.
- Vérifier les vues secondaires et les directions accessibles.
- Éviter qu'un futur bâtiment voisin bloque accidentellement sa lecture.

Références : [[R05 - Le wow cinématique]], analyses Synn0 [[R10 - Analyse video Synn0 - City Hall de Middleton]] et [[R12 - Analyse Synn0 - Ghost Dock et Tutor Mansion]].

---

# 5. Si on veut construire une place ou un lieu central

1. Définir la fonction de la place : marché, rassemblement, cérémonie, distribution, carrefour.
2. Identifier les rues qui y entrent et celles qui en sortent.
3. Placer les bâtiments qui justifient son existence : boutiques, hall, fontaine, bâtiment civique ou autre fonction.
4. Définir un élément qui attire naturellement le regard.
5. Donner assez d'espace aux usages prévus sans créer une esplanade vide et disproportionnée.
6. Construire les façades qui bordent la place comme un ensemble cohérent, mais non uniforme.
7. Vérifier les vues depuis chaque entrée et depuis le centre.

Pour Aldenord, les boutiques sont prévues autour de la **Place du Serment**. Leur implantation doit renforcer le rôle de la place plutôt que disperser le commerce dans toute la ville.

Références : [[R01 - Anatomie d'une ville médiévale]], [[R07 - Quartiers et fonctions]], [[R10 - Analyse video Synn0 - City Hall de Middleton]].

---

# 6. Si on veut construire un quartier

1. Définir l'identité du quartier : fonction, population, richesse, niveau de danger, histoire et ambiance.
2. Lister les bâtiments indispensables à son fonctionnement.
3. Définir les bâtiments dominants et les repères visuels.
4. Tracer les rues principales, secondaires et passages.
5. Définir les îlots et les parcelles.
6. Répartir les bâtiments selon leur fonction et leurs nuisances.
7. Prévoir les services : eau, stockage, circulation, ateliers, lieux de rencontre.
8. Définir la palette de matériaux, les hauteurs et l'état d'usure.
9. Ajouter les détails de vie quotidienne : enseignes, outils, mobilier, animaux, déchets, éclairage, livraisons.
10. Vérifier le quartier depuis ses entrées, ses rues, ses hauteurs et ses points de vue.
11. Faire une passe de cohérence : chaque bâtiment doit sembler appartenir au même lieu.

## Questions à résoudre avant le chantier

- Qui habite et travaille ici ?
- Pourquoi ce quartier est-il situé à cet endroit ?
- Comment les habitants y entrent-ils et en sortent-ils ?
- Où sont les services et les ressources ?
- Qu'est-ce qui le distingue du quartier voisin ?
- Est-il prospère, pauvre, militaire, artisanal, religieux ou marqué par le siège ?

Références : [[R01 - Anatomie d'une ville médiévale]], [[R07 - Quartiers et fonctions]], [[R11 - Analyse video Synn0 - World Tour episode 50]].

---

# 7. Si on veut construire des remparts, une porte ou une poterne

1. Reporter le tracé défensif sur le relief réel du massif.
2. Définir les points d'entrée et les passages : Aldenord prévoit une grande porte et une poterne.
3. Placer les tours et les changements de direction.
4. Définir le système constructif : alternance pierre/bois et palissade selon la direction retenue.
5. Vérifier la continuité entre les tours, les murs, les bâtiments et le terrain.
6. Définir les accès de défense et les circulations côté ville et côté extérieur.
7. Ajouter les bannières et signes d'identité tharvène aux endroits lisibles.
8. Vérifier le rempart depuis le pied du massif, les approches et les vues depuis la ville.

## Contrôle obligatoire

- [ ] Une grande porte et une poterne, pas d'ouverture non prévue.
- [ ] Aucun trou involontaire entre murs, tours et terrain.
- [ ] Les raccords suivent le relief.
- [ ] Les matériaux et les formes correspondent à la direction artistique validée.
- [ ] Les défenses sont lisibles et semblent réellement protéger la ville.

Référence : [[R06 - Fortifications]]. Les détails de conception encore non rédigés dans ce rapport doivent être validés avant d'être considérés comme une règle de production.

---

# 8. Si on veut construire un paysage, une falaise ou de la végétation

1. Identifier le milieu : roche, forêt, prairie, berge, marais, terrain cultivé.
2. Comprendre la transition entre les milieux : roche vers terre, terre vers eau, ville vers forêt.
3. Construire d'abord la forme générale du terrain.
4. Définir les grandes zones de matière et leurs transitions.
5. Ajouter les variations de relief et les irrégularités.
6. Construire la végétation en couches : grandes masses, silhouettes secondaires, petits détails.
7. Adapter la densité végétale au milieu et à la visibilité des bâtiments.
8. Ajouter les accessoires qui racontent l'usage du lieu.
9. Reculer régulièrement pour vérifier le résultat ; corriger les contrastes trop forts et les motifs répétitifs.
10. Vérifier depuis les parcours réellement accessibles, pas uniquement depuis un angle de capture.

## Contrôle obligatoire

- [ ] Le terrain a une logique géographique.
- [ ] Les transitions entre matériaux sont progressives et crédibles.
- [ ] La végétation correspond au milieu.
- [ ] Les arbres et plantes ne masquent pas les façades ou repères importants.
- [ ] Le paysage ne paraît pas uniformément vert ou uniformément rocheux.
- [ ] Les vues depuis le parcours du joueur sont convaincantes.

Références : analyses Synn0 [[R13 - Analyse Synn0 - Marshlands et West Plain Inn]] et [[R14 - Analyse Synn0 - Moulin a eau et construction asymetrique]].

---

# 9. Si on veut créer une ambiance ou une découverte cinématique

1. Choisir ce que le joueur doit remarquer en premier.
2. Définir le point de vue réel du joueur et son parcours d'arrivée.
3. Préparer ce qu'il voit avant la découverte.
4. Utiliser un passage plus étroit, un obstacle visuel ou un seuil si cela sert la mise en scène.
5. Ouvrir ensuite la vue sur le bâtiment, la place ou le paysage.
6. Utiliser lumière, ombre, premier plan et contraste pour guider le regard.
7. Vérifier que la scène fonctionne en mouvement et depuis la hauteur du personnage.
8. Préserver la lisibilité et la circulation : l'effet cinématique ne doit pas rendre le parcours pénible.

Référence : [[R05 - Le wow cinématique]] et [[R10 - Analyse video Synn0 - City Hall de Middleton]].

---

# 10. Si on veut ajouter une fonction ou un détail interactif

1. Définir ce que le joueur ou l'habitant est censé faire.
2. Placer l'objet à un endroit logique par rapport à la circulation et au bâtiment.
3. Donner une forme visuelle qui explique son usage.
4. Prévoir l'espace nécessaire pour s'en approcher et l'utiliser.
5. Vérifier que l'interaction est compréhensible sans explication extérieure.
6. Ne pas ajouter un détail interactif uniquement pour remplir une façade.

Exemples de fonctions urbaines à considérer : boutique, atelier, stockage, écurie, auberge, point d'eau, infirmerie, marché, bibliothèque, service militaire. Les interactions exactes et leur implémentation Roblox sont à définir dans la documentation de gameplay.

Référence : [[R07 - Quartiers et fonctions]] et [[R11 - Analyse video Synn0 - World Tour episode 50]].

---

# 11. Contrôle qualité final — avant de dire « chantier terminé »

## Urbanisme
- [ ] Le bâtiment ou l'espace a une raison d'exister.
- [ ] Il est bien placé dans le quartier.
- [ ] Les rues, accès et raccords fonctionnent.
- [ ] Il ne bloque pas une circulation ou une vue importante.

## Architecture
- [ ] Silhouette lisible à distance.
- [ ] Proportions crédibles à hauteur du joueur.
- [ ] Volumes et façades avec profondeur.
- [ ] Matériaux cohérents et non monotones.
- [ ] Usure et détails adaptés à l'histoire du lieu.
- [ ] Arrière et côtés vérifiés.

## Expérience joueur
- [ ] Le parcours est compréhensible.
- [ ] Les passages sont assez larges selon les dimensions validées.
- [ ] Les accès et interactions sont utilisables.
- [ ] Les vues importantes fonctionnent en déplacement.

## Technique
- [ ] Modèle propre et organisé dans Blender.
- [ ] Pas de géométrie ou de détails inutiles.
- [ ] Échelle et unités vérifiées selon les règles techniques confirmées.
- [ ] Test d'import Roblox effectué.
- [ ] Performances vérifiées, notamment sur mobile.

## Documentation
- [ ] Les choix validés sont ajoutés à [[Décisions validées]].
- [ ] Les idées refusées et leur raison sont ajoutées à [[Rejets et leçons]].
- [ ] Les questions non résolues sont ajoutées à [[Questions ouvertes]].
- [ ] La version du chantier est notée dans [[Historique des versions]].

---

# 12. Les informations qu'on ne doit pas inventer

Tant que ces points ne sont pas tranchés, ils restent des paramètres ouverts :

- Taille exacte d'une cellule voxel et unités techniques.
- Échelle définitive du personnage en studs.
- Application ou non de la réduction de 20 % évoquée précédemment.
- Largeurs finales des rues en studs.
- Résolutions de textures autres que les contraintes déjà présentes dans les décisions validées.
- Détails techniques des interactions et performances Roblox.

Voir [[R08 - Rulebook technique]] et [[Questions ouvertes]].

---

# 13. Comment utiliser ce manuel avec les rapports

Le manuel sert à **agir**. Les rapports servent à **comprendre pourquoi**.

Quand une question apparaît pendant un chantier :
1. Consulter la fiche correspondante dans ce manuel.
2. Ouvrir le rapport cité pour comprendre la logique et les références.
3. Si une règle est seulement proposée, la soumettre à validation.
4. Une fois approuvée, la recopier dans [[Décisions validées]].
5. Mettre à jour ce manuel si la règle change la façon de construire.

**Ce manuel ne remplace pas les décisions validées. Il les traduit en méthode de travail.**
