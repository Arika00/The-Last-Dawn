-- RAPIERE : gardes (générées dans Blender, poses.py GARDE_D / export_rapiere.py)
-- DROITE : main à droite à hauteur de poitrine, bras à demi tendu, pointe vers le visage de l'adversaire, main gauche dans le dos.
-- HAUT et GAUCHE : provisoires (= la tenue d'attente) jusqu'à leurs propres gardes.
return function(A)
A.dir_Rapier_garde_DROITE = { pose = { Root={-4,31.3,0.4,-0.016,-0.382,0.022},Waist={-8,10.7,-0.4},Neck={5,-38.6,0.2},RS={-14.5,-60.2,37.5},RE={120.5,56.3,52.3},RW={-46.6,-1,-28.5},LS={-22.1,-86.5,42.3},LE={74.8,-30.8,-30},LW={24.3,-2.7,6.7},RH={43.8,12.2,17.4},RK={-58.9,0,0},RA={5.6,-39.3,-21.3},LH={29.8,-6.9,-13.7},LK={-63.6,0,0},LA={20.4,43.9,33.6} } }
local tenue = A.rapier_hold and A.rapier_hold.pose
if tenue then
	A.dir_Rapier_garde_HAUT = { pose = tenue }
	A.dir_Rapier_garde_GAUCHE = { pose = tenue }
end
end
