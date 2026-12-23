-- ClassesConfig : TOUS les réglages du système de classes (23/12, bêta sans HUD).
-- Ajouter une classe = ajouter une entrée dans CLASSES. Formules : ClassesRules. Serveur : ServerScriptService.ClassesServer.
local C = {}

-- ===== RÈGLES DE CHOIX =====
C.DELAI_HORS_COMBAT = 8     -- s sans coup donné ni reçu avant de pouvoir changer de classe
C.ACTIVER_PRESENTOIRS = true -- armes exposées autour du spawn (touche E) ; false = commande /classe seulement
C.PRESENTOIRS = { rayon = 18, angle = 14 } -- arc devant le SpawnLocation : distance (studs), écart entre deux armes (degrés)

-- ===== NIVEAUX D'ATTRIBUT =====
-- Échelle cachée sur 100 (25 au départ) : les joueurs ne voient que des symboles (SYMBOLES), jamais le chiffre.
C.NIVEAU_MIN = 25
C.NIVEAU_MAX = 99
-- ===== PRIX EN PIÈCES D'ARGENT =====
-- Aucune économie pour l'instant : rien ne rapporte de pièces en jeu, seulement /argent (admin) et PIECES_DEPART.
C.PIECES_DEPART = 2000      -- bourse offerte pour tester la bêta (mettre 0 quand l'économie existera)
C.PRIX_POINT = 10           -- pièces d'argent pour un point de coût (table COUTS)
-- la classe change le prix, comme les spécialités d'un build : ses points forts coûtent moins, ses points faibles plus
C.PRIX_CLASSE = { { 66, 1.3 }, { 94, 1 }, { 99, 0.8 } } -- { plafond de la classe jusqu'à, multiplicateur }

-- ===== PLAFONDS ET ARBRE =====
-- Chaque classe a son plafond par attribut (table « plafonds » des CLASSES). Un plafond est toujours le DERNIER cran d'un
-- symbole, pour que « attribut au maximum » corresponde à un symbole entièrement rempli.
C.PLAFONDS = { S = 99, A = 94, B = 87, C = 80, D = 73, E = 66, F = 59 }
-- Arbre : dans chaque branche (catégorie), les attributs sont rangés du plus fort au plus faible POUR CETTE CLASSE ; le premier
-- est ouvert, chacun des suivants s'ouvre quand le précédent atteint ce niveau (32 = symbole « Épée simple »)
C.SEUIL_DEBLOCAGE = 32

-- coût du point qui fait ATTEINDRE un niveau : { jusqu'à ce niveau, coût }
C.COUTS = { { 50, 1 }, { 70, 2 }, { 80, 3 }, { 90, 5 }, { 95, 8 }, { 99, 12 } }

-- ===== ATTRIBUTS =====
-- max = bonus au niveau 99 (0 au niveau 25, progression régulière entre les deux).
-- enAttente = la mécanique n'existe pas encore dans le jeu : le niveau est gardé, sans effet.
-- PROTÉGÉ (aucun attribut n'y touche) : fenêtre de parade, vitesse des animations d'attaque, vitesse de changement de
-- garde, invincibilité des esquives, durée des étourdissements de parade, indicateurs adverses. Ni critique ni parade auto.
C.CATEGORIES = {
	{ id = "Offense", nom = "Puissance offensive", attributs = {
		{ id = "ForceBrute", nom = "Force brute", max = 0.12 },            -- dégâts : coup imparable, coup en course (et lourdes si elles reviennent)
		{ id = "Dexterite", nom = "Dextérité", max = 0.10 },               -- dégâts : attaques légères, coup dans le dos
		{ id = "Perforation", nom = "Perforation", max = 0.12 },           -- dégâts : estoc
		{ id = "Impact", nom = "Puissance d'impact", max = 0.20 },         -- endurance retirée à l'adversaire qui bloque
		{ id = "Elan", nom = "Élan", max = 0.03 },                         -- dégâts PAR coup réussi d'affilée (SERIE.max coups)
		{ id = "Execution", nom = "Exécution", max = 0.12 },               -- dégâts contre une cible sous EXECUTION_SEUIL (nom provisoire)
	} },
	{ id = "Technique", nom = "Technique martiale", attributs = { -- nom de catégorie provisoire
		{ id = "Enchainement", nom = "Enchaînement", max = 0.06 },         -- coût d'endurance en moins PAR coup réussi d'affilée
		{ id = "Riposte", nom = "Riposte", max = 0.15 },                   -- dégâts après une parade réussie
		{ id = "Feinte", nom = "Feinte", max = 0.50 },                     -- coût des feintes en moins
		{ id = "ContreAttaque", nom = "Contre-attaque", max = 0.15 },      -- dégâts après une esquive réussie
		{ id = "Maitrise", nom = "Maîtrise technique", max = 0.15, enAttente = true }, -- technique d'arme (touche A) : aucune n'existe encore
	} },
	{ id = "Defense", nom = "Défense", attributs = { -- nom de catégorie provisoire
		{ id = "Blocage", nom = "Blocage", max = 0.25 },                   -- coût d'un blocage en moins
		{ id = "Parade", nom = "Parade", max = 15 },                       -- points d'endurance rendus par une parade réussie
		{ id = "Stabilite", nom = "Stabilité", max = 0.12 },               -- recul subi et déséquilibre du brise-garde en moins
		{ id = "Robustesse", nom = "Robustesse", max = 0.08 },             -- dégâts physiques reçus en moins
		{ id = "Tenacite", nom = "Ténacité", max = 0.30 },                 -- durée des ralentissements et entraves en moins
	} },
	{ id = "Mobilite", nom = "Mobilité", attributs = {
		{ id = "Vitesse", nom = "Vitesse", max = 0.08 },                   -- vitesse maximale de sprint
		{ id = "Acceleration", nom = "Accélération", max = 0.25 },
		{ id = "Agilite", nom = "Agilité", max = 0.12 },                   -- déplacement latéral en garde
		{ id = "Esquive", nom = "Esquive", max = 0.25 },                   -- coût des esquives en moins
		{ id = "Furtivite", nom = "Furtivité", max = 0.25 },               -- distance de repérage par les PNJ en moins (pas encore de bruits de pas)
	} },
	{ id = "Condition", nom = "Condition physique", attributs = {
		{ id = "Vitalite", nom = "Vitalité", max = 0.20 },                 -- points de vie maximum
		{ id = "Endurance", nom = "Endurance", max = 0.20 },               -- réserve maximale d'endurance
		{ id = "Souffle", nom = "Souffle", max = 0.20 },                   -- vitesse de régénération
		{ id = "Resilience", nom = "Résilience", max = 0.30 },             -- récupération quand on est épuisé
		{ id = "PortCharge", nom = "Port de charge", max = 0.40 },         -- pénalités de poids en moins
	} },
}

-- ===== TEXTES ET IMAGES DE L'INTERFACE (touche N, script ClassesProgression) =====
C.ATLAS = "rbxassetid://72201195050273" -- icônes rendues dans Blender (HUD/Symboles_Classes) : cases de 256 px, 4 par ligne ; 1 à 11 = symboles, 12 = pièce d'argent
C.COULEURS = { Offense = "9C4636", Technique = "B07A3E", Defense = "5F7F9A", Mobilite = "6F8A55", Condition = "B79A4A" }
C.DESCRIPTIONS = {
	ForceBrute = "Renforce le coup imparable et le coup en course.", Dexterite = "Renforce les attaques légères.",
	Perforation = "Améliore les dégâts des estocs.", Impact = "Retire plus d'endurance à l'adversaire qui bloque.",
	Elan = "Chaque coup réussi d'affilée frappe plus fort. Perdu si l'adversaire bloque ou pare.",
	Execution = "Améliore les dégâts contre les ennemis gravement blessés.",
	Enchainement = "Chaque coup réussi d'affilée réduit le coût du suivant.", Riposte = "Augmente les dégâts après une parade réussie.",
	Feinte = "Réduit l'endurance dépensée pour annuler une attaque.", ContreAttaque = "Renforce l'attaque qui suit une esquive réussie.",
	Maitrise = "Améliore la technique propre à l'arme. Sans effet pour l'instant.",
	Blocage = "Réduit l'endurance perdue en bloquant.", Parade = "Rend de l'endurance après une parade réussie.",
	Stabilite = "Résiste mieux aux déséquilibres et aux projections.", Robustesse = "Réduit légèrement les dégâts physiques reçus.",
	Tenacite = "Réduit la durée des ralentissements et des entraves.",
	Vitesse = "Augmente la vitesse maximale de sprint.", Acceleration = "Atteint plus vite la vitesse maximale.",
	Agilite = "Améliore les déplacements latéraux en garde.", Esquive = "Réduit l'endurance dépensée en esquivant.",
	Furtivite = "Les ennemis te repèrent de moins loin.",
	Vitalite = "Augmente les points de vie.", Endurance = "Augmente la réserve d'endurance.", Souffle = "L'endurance revient plus vite.",
	Resilience = "Récupère mieux après un épuisement.", PortCharge = "Réduit les pénalités dues au poids de l'équipement.",
}

-- ===== PLAFONDS ET FENÊTRES =====
C.DEGATS_BONUS_MAX = 0.25   -- les bonus de dégâts s'ADDITIONNENT et ne dépassent jamais +25 % : l'adresse reste décisive
C.SERIE = { max = 3, duree = 6 } -- Élan / Enchaînement : coups réussis comptés, s sans toucher avant de tout perdre
C.EXECUTION_SEUIL = 0.30    -- « gravement blessé » : sous 30 % de vie
C.CONTRE_FENETRE = 1.5      -- s après une esquive réussie pour lancer la contre-attaque

-- ===== CE QUE LES AUTRES VOIENT =====
-- symbole d'un attribut = son niveau. Symbole au-dessus de la tête = niveau GÉNÉRAL, sur la même échelle de 25 à 100 :
-- part du potentiel de la classe déjà achetée, pondérée par son profil (100 = tous les plafonds de la classe atteints).
-- Toutes les classes peuvent donc atteindre l'éclipse, chacune par son propre chemin.
C.SYMBOLE_TETE = true       -- symbole 3D au-dessus de la tête (temporaire) ; false = coupé
C.SYMBOLES = {
	{ 25, "Lame brisée" }, { 32, "Épée simple" }, { 39, "Épées croisées" }, { 46, "Bouclier" }, { 53, "Casque" },
	{ 60, "Casque ailé" }, { 67, "Couronne de lauriers" }, { 74, "Couronne de fer" }, { 81, "Couronne ailée" },
	{ 88, "Soleil divin" }, { 95, "Éclipse animée" },
}
-- sceau = RANG du joueur en jeu (commun à toutes ses classes)
C.SCEAUX = { "Pierre fissurée", "Fer gravé", "Acier ornementé", "Argent avec runes", "Or avec particules légères",
	"Obsidienne et or", "Sceau animé avec énergie intérieure", "Éclipse avec fragments en lévitation" }

-- ===== CLASSES =====
-- plafonds : lettre (PLAFONDS) par catégorie, puis exceptions par attribut ; « S » = les 3 spécialités de la classe
-- armes : { nom de l'outil (ServerStorage), main } ; profil : poids des catégories dans le niveau général (somme = 1)
-- sansCoups = l'arme n'a pas encore ses coups dans CombatConfig (elle frappe comme à mains nues)
C.CLASSES = {
	{ id = "Chevalier", nom = "Chevalier", armes = { { "Épée d'armes", "MainDroite" } },
		profil = { Offense = 0.2, Technique = 0.25, Defense = 0.25, Mobilite = 0.1, Condition = 0.2 },
		plafonds = { Offense = "C", Technique = "B", Defense = "B", Mobilite = "D", Condition = "B",
			Riposte = "S", Parade = "S", Stabilite = "S", Blocage = "A", ContreAttaque = "A", Endurance = "A", Dexterite = "B", Execution = "D", Furtivite = "F" } },
	{ id = "Mercenaire", nom = "Mercenaire", armes = { { "Grande épée nordique", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.15, Defense = 0.15, Mobilite = 0.1, Condition = 0.25 },
		plafonds = { Offense = "B", Technique = "D", Defense = "C", Mobilite = "D", Condition = "B",
			ForceBrute = "S", Execution = "S", PortCharge = "S", Impact = "A", Vitalite = "A", Tenacite = "B", Feinte = "E", Furtivite = "F" } },
	{ id = "Berserker", nom = "Berserker", armes = { { "Hache à une main", "MainDroite" }, { "Hache à une main", "MainGauche" } },
		profil = { Offense = 0.4, Technique = 0.15, Defense = 0.05, Mobilite = 0.15, Condition = 0.25 },
		plafonds = { Offense = "B", Technique = "C", Defense = "E", Mobilite = "C", Condition = "B",
			Elan = "S", Dexterite = "S", Enchainement = "S", ForceBrute = "A", Vitalite = "A", Souffle = "A", Tenacite = "B", Perforation = "D", Blocage = "F", Parade = "F", Furtivite = "F" } },
	{ id = "Assassin", nom = "Assassin", armes = { { "Dague d'Aldrenord", "MainDroite" }, { "Dague d'Aldrenord", "MainGauche" } },
		profil = { Offense = 0.2, Technique = 0.35, Defense = 0.05, Mobilite = 0.3, Condition = 0.1 },
		plafonds = { Offense = "C", Technique = "A", Defense = "F", Mobilite = "A", Condition = "D",
			ContreAttaque = "S", Furtivite = "S", Esquive = "S", Dexterite = "A", Execution = "A", Souffle = "B", ForceBrute = "F", Impact = "F", PortCharge = "F", Tenacite = "D" } },
	{ id = "Gardien", nom = "Gardien", armes = { { "Lance nordique", "MainDroite" }, { "Bouclier nordique", "MainGauche" } },
		profil = { Offense = 0.1, Technique = 0.15, Defense = 0.4, Mobilite = 0.05, Condition = 0.3 },
		plafonds = { Offense = "D", Technique = "C", Defense = "A", Mobilite = "E", Condition = "A",
			Blocage = "S", Stabilite = "S", Robustesse = "S", Perforation = "B", Impact = "B", Riposte = "B", Elan = "E", Furtivite = "F" } },
	{ id = "Briseur", nom = "Briseur", armes = { { "Marteau de recrue", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.05, Defense = 0.25, Mobilite = 0.05, Condition = 0.3 },
		plafonds = { Offense = "B", Technique = "D", Defense = "B", Mobilite = "E", Condition = "A",
			Impact = "S", ForceBrute = "S", Vitalite = "S", Execution = "A", Robustesse = "A", Stabilite = "A", Dexterite = "E", Perforation = "E", Parade = "D", Feinte = "F", Furtivite = "F" } },
	{ id = "Duelliste", nom = "Duelliste", sansCoups = true, armes = { { "Rapière", "MainDroite" } },
		profil = { Offense = 0.2, Technique = 0.4, Defense = 0.1, Mobilite = 0.2, Condition = 0.1 },
		plafonds = { Offense = "C", Technique = "A", Defense = "D", Mobilite = "B", Condition = "C",
			Perforation = "S", Riposte = "S", Feinte = "S", Parade = "A", Agilite = "A", Dexterite = "B", ForceBrute = "F", Impact = "F", Robustesse = "F", PortCharge = "F" } },
	{ id = "Flagellant", nom = "Flagellant", sansCoups = true, armes = { { "Goupillon", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.1, Defense = 0.2, Mobilite = 0.05, Condition = 0.3 },
		plafonds = { Offense = "B", Technique = "D", Defense = "C", Mobilite = "D", Condition = "B",
			Impact = "S", Tenacite = "S", Resilience = "S", Elan = "A", ForceBrute = "A", Vitalite = "A", Robustesse = "B", Perforation = "F", Feinte = "E", Furtivite = "F" } },
	{ id = "Archer", nom = "Archer", sansCoups = true, armes = { { "Arc nordique", "MainDroite" } },
		profil = { Offense = 0.3, Technique = 0.15, Defense = 0.05, Mobilite = 0.35, Condition = 0.15 },
		plafonds = { Offense = "C", Technique = "C", Defense = "E", Mobilite = "A", Condition = "B",
			Perforation = "S", Vitesse = "S", Esquive = "S", Execution = "A", Souffle = "A", Maitrise = "A", ForceBrute = "F", Impact = "F", Blocage = "F", PortCharge = "E" } },
	{ id = "Mage", nom = "Mage", sansCoups = true, armes = { { "Bâton de mage", "MainDroite" } },
		profil = { Offense = 0.3, Technique = 0.3, Defense = 0.1, Mobilite = 0.15, Condition = 0.15 },
		plafonds = { Offense = "C", Technique = "B", Defense = "D", Mobilite = "C", Condition = "B",
			Maitrise = "S", Souffle = "S", Endurance = "S", Resilience = "A", Feinte = "A", Esquive = "A", Tenacite = "B", ForceBrute = "F", Impact = "E", Blocage = "F", Vitalite = "D" } },
}

return C
