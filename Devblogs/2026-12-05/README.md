# Devblog — 5 décembre 2026

Rapport des principaux changements, décisions de conception et travaux en cours sur l'interface et les cartes.

## 1. Cartes — cache et qualité constante

### Réalisé
- **Cache de la carte plein écran :** le terrain autour du joueur est relevé une fois, en arrière-plan, par blocs de 64 × 64 studs dans un rayon de 720 studs, quelques secondes après l'arrivée du joueur. À l'ouverture, les tuiles déjà relevées s'affichent d'un coup, au lieu d'apparaître une par une.
- **Qualité constante au zoom :** les niveaux de zoom larges sont calculés par moyenne à partir du relevé au pixel près, ce qui donne un dézoom doux tout en gardant le rendu pixelisé et le relief du zoom maximum.
- **Zone jouée :** la carte se remplit autour du joueur et garde ce qu'elle a déjà vu ; les zones jamais relevées passent encore par l'ancien relevé progressif.
- **Mesures de test :** environ 870 blocs relevés en 30 secondes dans l'éditeur ; 24 tuiles visibles affichées en environ une seconde à l'ouverture.

### Limites connues
- Le monde utilise le streaming : une zone éloignée de plus de 1 000 studs n'est pas chargée et ne peut pas être relevée avant que le joueur s'en approche.
- Le cache ne se met pas à jour si le monde change en cours de partie.
- L'effet sur les images par seconde n'a pas été mesuré.

### À faire
- Brouillard d'exploration doux : le terrain parcouru est visible, avec un léger aperçu autour, sans grand bloc noir.
- Zoom de la mini-carte à cheval et marqueur de la monture sur la carte.
- Noms de quartiers sur la carte plein écran.

### Idées gardées de côté
- Zone teintée du front des Terres Oubliées, une fois la carte terminée.
- Marqueurs de quête à zone de recherche floue, selon les quêtes.
- Marqueurs partagés avec le groupe, après la création d'un système de groupe.

### Écarté pour l'instant
- Lieux ajoutés automatiquement et itinéraire jusqu'à un marqueur : le contenu et les routes n'existent pas encore.
- Voyage rapide depuis la carte : des charrettes avec conducteur sont prévues à la place.

## 2. HUD en jeu et mini-carte

- Icônes rondes de vie et de mana au-dessus de la mini-carte, en blanc, avec un anneau qui indique la valeur. Les icônes de vie et d'endurance de la monture apparaissent seulement quand le joueur est monté, avec un fer à cheval dans l'icône.
- Les valeurs de vie et d'endurance de la monture sont des valeurs de test, à remplacer par les vrais systèmes.
- Mini-carte en bas à droite, contour noir fin, repères alignés sur N, E, S, W, intérieur en vue inclinée avec ombres.
- Les anciennes barres de vie et de mana et les losanges de sorts sont désactivés, pas supprimés.
- **État :** réalisé et testé dans l'éditeur ; à vérifier avec la vraie mise en selle.

## 3. Roue rapide et menu — spécifications

- Roue rapide à deux onglets (Principal et Cheval), ouverte avec Tab maintenu en jeu uniquement, avec monde flouté.
- Menu à trois onglets de même taille (Inventaire, Cheval, Journal), équipement en icônes seules avec aperçu du personnage.
- Piste d'un menu diégétique par grimoire, mise en pause ; une première version du modèle 3D du livre existe.
- **État :** proposition. Rien de cela n'est encore implémenté dans le jeu, et l'inventaire actuel n'a pas été modifié.
- **À confirmer :** le devblog du 2 décembre associe l'inventaire à Tab ; la roue rapide prévoit Tab maintenu et le menu les touches I, J, K.

## 4. Documentation

- Ajout du dossier `Docu/14-Documentation-de-Production/Interface-et-HUD/` : HUD, cartes, roue rapide, menu et inventaire, direction artistique, grimoire, suivi.
