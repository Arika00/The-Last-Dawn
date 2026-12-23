-- ClassesConfig : TOUS les réglages du système de classes (23/12, bêta sans HUD).
-- Ajouter une classe = ajouter une entrée dans CLASSES. Formules : ClassesRules. Serveur : ServerScriptService.ClassesServer.
local C = {}

-- ===== RÈGLES DE CHOIX =====
C.DELAI_HORS_COMBAT = 8     -- s sans coup donné ni reçu avant de pouvoir changer de classe
C.ACTIVER_PRESENTOIRS = true -- armes exposées autour du spawn (touche E) ; false = commande /classe seulement
C.PRESENTOIRS = { rayon = 18, angle = 14 } -- arc devant le SpawnLocation : distance (studs), écart entre deux armes (degrés)

-- ===== NIVEAUX D'ATTRIBUT (jamais affichés aux joueurs : seuls le symbole et le sceau se voient) =====
C.NIVEAU_MIN = 25
C.NIVEAU_MAX = 99
C.POINTS_DEPART = 100       -- points offerts à chaque classe pour la bêta (aucun gain de points en jeu pour l'instant)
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

-- ===== PLAFONDS ET FENÊTRES =====
C.DEGATS_BONUS_MAX = 0.25   -- les bonus de dégâts s'ADDITIONNENT et ne dépassent jamais +25 % : l'adresse reste décisive
C.SERIE = { max = 3, duree = 6 } -- Élan / Enchaînement : coups réussis comptés, s sans toucher avant de tout perdre
C.EXECUTION_SEUIL = 0.30    -- « gravement blessé » : sous 30 % de vie
C.CONTRE_FENETRE = 1.5      -- s après une esquive réussie pour lancer la contre-attaque

-- ===== CE QUE LES AUTRES VOIENT =====
-- symbole = niveau GÉNÉRAL de la classe : moyenne des 5 catégories, pondérée par le profil de la classe
C.SYMBOLES = {
	{ 25, "Lame brisée" }, { 32, "Épée simple" }, { 39, "Épées croisées" }, { 46, "Bouclier" }, { 53, "Casque" },
	{ 60, "Casque ailé" }, { 67, "Couronne de lauriers" }, { 74, "Couronne de fer" }, { 81, "Couronne ailée" },
	{ 88, "Soleil divin" }, { 95, "Éclipse animée" },
}
-- sceau = RANG du joueur en jeu (commun à toutes ses classes)
C.SCEAUX = { "Pierre fissurée", "Fer gravé", "Acier ornementé", "Argent avec runes", "Or avec particules légères",
	"Obsidienne et or", "Sceau animé avec énergie intérieure", "Éclipse avec fragments en lévitation" }

-- ===== CLASSES =====
-- armes : { nom de l'outil (ServerStorage), main } ; profil : poids des catégories dans le niveau général (somme = 1)
-- sansCoups = l'arme n'a pas encore ses coups dans CombatConfig (elle frappe comme à mains nues)
C.CLASSES = {
	{ id = "Chevalier", nom = "Chevalier", armes = { { "Épée d'armes", "MainDroite" } },
		profil = { Offense = 0.2, Technique = 0.25, Defense = 0.25, Mobilite = 0.1, Condition = 0.2 } },
	{ id = "Mercenaire", nom = "Mercenaire", armes = { { "Grande épée nordique", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.15, Defense = 0.15, Mobilite = 0.1, Condition = 0.25 } },
	{ id = "Berserker", nom = "Berserker", armes = { { "Hache à une main", "MainDroite" }, { "Hache à une main", "MainGauche" } },
		profil = { Offense = 0.4, Technique = 0.15, Defense = 0.05, Mobilite = 0.15, Condition = 0.25 } },
	{ id = "Assassin", nom = "Assassin", armes = { { "Dague d'Aldrenord", "MainDroite" }, { "Dague d'Aldrenord", "MainGauche" } },
		profil = { Offense = 0.2, Technique = 0.35, Defense = 0.05, Mobilite = 0.3, Condition = 0.1 } },
	{ id = "Gardien", nom = "Gardien", armes = { { "Lance nordique", "MainDroite" }, { "Bouclier nordique", "MainGauche" } },
		profil = { Offense = 0.1, Technique = 0.15, Defense = 0.4, Mobilite = 0.05, Condition = 0.3 } },
	{ id = "Briseur", nom = "Briseur", armes = { { "Marteau de recrue", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.05, Defense = 0.25, Mobilite = 0.05, Condition = 0.3 } },
	{ id = "Duelliste", nom = "Duelliste", sansCoups = true, armes = { { "Rapière", "MainDroite" } },
		profil = { Offense = 0.2, Technique = 0.4, Defense = 0.1, Mobilite = 0.2, Condition = 0.1 } },
	{ id = "Flagellant", nom = "Flagellant", sansCoups = true, armes = { { "Goupillon", "MainDroite" } },
		profil = { Offense = 0.35, Technique = 0.1, Defense = 0.2, Mobilite = 0.05, Condition = 0.3 } },
	{ id = "Archer", nom = "Archer", sansCoups = true, armes = { { "Arc nordique", "MainDroite" } },
		profil = { Offense = 0.3, Technique = 0.15, Defense = 0.05, Mobilite = 0.35, Condition = 0.15 } },
	{ id = "Mage", nom = "Mage", sansCoups = true, armes = { { "Bâton de mage", "MainDroite" } },
		profil = { Offense = 0.3, Technique = 0.3, Defense = 0.1, Mobilite = 0.15, Condition = 0.15 } },
}

return C
