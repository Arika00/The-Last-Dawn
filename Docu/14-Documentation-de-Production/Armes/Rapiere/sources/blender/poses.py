
# IDLE : profil (buste a ~42 deg, epaule droite vers l'adversaire), pointe en avant legerement haute, main gauche dans le dos
IDLE = dict(root=(-3, 30, 0, 0.0, -0.26, 0.0), waist=(-6, 12, 0), neck=(4, -38, 0),
    p=(0.85, -0.2, -1.15), d=(0.4, 0.4, -1.1), e=(0.374, 0.819, 0.434), polR=(1.3, -0.6, 0.7),
    hL=(0.468, -0.1, 0.52), dL=(-0.74, 0.15, 0.67), eL=(0.389, -0.708, 0.589), polL=(-1.4, -0.2, 0.9),
    pR=(0.42, -0.68, -8), pL=(-0.50, 0.55, 72))

# C : posture basse (pointe stable, lame basse a l'horizontale), main gauche toujours dans le dos
BAS = dict(IDLE, root=(-3, 30, 0, 0.0, -1.0, 0.05), waist=(-2, 12, 0), neck=(2, -38, 0),   # 21/12 : buste plus droit (l'accroupi du jeu penche déjà)
    p=(0.75, -0.95, -1.25), d=(0.35, 0.2, -1.1), e=(0.573, 0.755, 0.32),
    hL=(0.47, -0.85, 0.55), pR=(0.52, -0.8, -8), pL=(-0.58, 0.62, 72))

# 24/12 : GARDE DROITE (clic droit, axe droit) : bassin plus bas, main a droite a hauteur de poitrine, bras a demi tendu,
# lame qui revient vers l'axe, pointe a hauteur de visage de l'adversaire ; main gauche dans le dos
GARDE_D = dict(IDLE, root=(-4, 32, 0, 0.0, -0.38, 0.0), waist=(-8, 10, 0), neck=(5, -38, 0),
    p=(1.07, -0.15, -1.47), d=(-0.108, 0.543, -0.833), e=(0.174, 0.835, 0.522))

# 24/12 : GARDE GAUCHE (clic droit, axe gauche) : main passee devant la poitrine, a gauche de l'axe, a hauteur de poitrine,
# lame qui revient vers l'axe depuis la gauche, pointe a hauteur du visage ; main gauche dans le dos
GARDE_G = dict(GARDE_D, p=(-0.5, 0.15, -1.5), d=(0.3, 0.45, -1.0), e=(0.958, 0.0, 0.287))

# 24/12 : GARDE HAUTE (clic droit, axe haut) : main au centre devant la poitrine, bras a demi tendu, lame qui vise
# legerement vers le haut (pointe au-dessus de la tete adverse) ; main gauche dans le dos
GARDE_H = dict(GARDE_D, p=(0.56, 0.03, -1.63), d=(0.063, 0.633, -0.772), e=(0.594, 0.597, 0.539))
