# Devblog — 2 décembre 2026

> **Auteur de la contribution : Arika**

Cette entrée regroupe les deux conversations transmises par Arika : le travail sur les assets de végétation pour Aldenord et les décisions de conception du HUD.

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
