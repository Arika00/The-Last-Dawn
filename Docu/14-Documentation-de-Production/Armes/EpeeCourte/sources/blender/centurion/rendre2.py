# images des deux versions (avant : ea8 ; maintenant : ea9) pour le montage : python3 rendre.py <dossier> <sortie> [image de test]
import sys, os; PART=int(os.environ.get('PART','0')); D=sys.argv[1]; OUTD=sys.argv[2]; TEST=sys.argv[3:]; sys.argv=['x']; os.chdir(D); sys.path[:0]=[D]
from film8 import *
import film8, film7
os.makedirs(OUTD,exist_ok=True); W1,H1=640,480
VUES.update(joueur=((4.50,3.73,7.36),None,70),profil=((-14,.8,-1.2),(0,-.35,-1.2),29),derriere=((2.4,2.6,9.0),(0,-.5,-.6),36),tq=((-8.6,1.8,-9.6),(.1,-.45,-.8),32))
sc,obs,co=scene(); sc.cycles.samples=8; sc.render.resolution_x,sc.render.resolution_y=W1,H1
A=fkea(pose(G['HAUT']))
d,f=enchaine(('DROITE','GAUCHE','HAUT')); N=int(d*60)+1; print('chaine',d,flush=True); crs=course; fl=12.0
if TEST:
    for i in map(int,TEST):
        P=fkea(pose(f(i/60)))
        for v in('joueur','profil'): img(sc,obs,co,P,v,'%s/t_%s_%03d.jpg'%(OUTD,v,i),A if v=='joueur' else None)
    sys.exit()
for i in range(PART,N,2):
    P=fkea(pose(f(i/60)))
    for v in('joueur','profil'): img(sc,obs,co,P,v,'%s/ch_%s_%03d.jpg'%(OUTD,v,i),A if v=='joueur' else None)
for n in('DROITE','GAUCHE','HAUT')[PART::2]: img(sc,obs,co,fkea(pose(G[n])),'tq','%s/g_%s.jpg'%(OUTD,n))
for i in range(PART,40,2):
    P=fkea(pose(crs(i/40)))
    for v in('derriere','profilc'): img(sc,obs,co,P,v,'%s/co_%s_%02d.jpg'%(OUTD,v,i),None,i/40*fl)
print('fini',N)
