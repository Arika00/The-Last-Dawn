import sys; sys.argv=['x']
from film8 import *
for a in(('DROITE','GAUCHE','HAUT'),('GAUCHE','DROITE','HAUT'),('HAUT','GAUCHE','DROITE'),('HAUT','DROITE'),('GAUCHE','HAUT'),('HAUT','HAUT'),('DROITE','DROITE'),('GAUCHE','GAUCHE'),('DROITE','ESTOC'),('DROITE','E'),('GAUCHE','IMPARABLE'),('E','DROITE'),('ESTOC','HAUT')):
    d,f=enchaine(a); bilan('>'.join(a)+' %.2f'%d,[pose(f(i/60)) for i in range(int(d*60)+1)])
