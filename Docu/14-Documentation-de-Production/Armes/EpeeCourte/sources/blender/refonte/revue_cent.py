from film7 import *
import film7
from coups7 import coup
import numpy as np
def yaw(M): z=M.col[2].xyz; return math.degrees(math.atan2(z.x,z.z))
def pitch(M): y=M.col[1].xyz; return math.degrees(math.acos(max(-1,min(1,y.y))))
def st(n,V,dur):
    L=[]
    for i in range(int(dur*60)+1):
        P=fkea(pose(V(i/60))); L.append((i/60,yaw(P['UT']),yaw(P['LT']),pitch(P['UT']),P['Head'].translation.y,P['LT'].translation.y,P['Head'].translation.z,P['RH'].translation.copy(),(P['epee']@Vector((0,2.56,0))).copy(),P['LH'].translation.copy()))
    y=np.unwrap(np.radians([l[1] for l in L]))*57.2958; b=np.unwrap(np.radians([l[2] for l in L]))*57.2958; h=[l[4] for l in L]; z=[l[6] for l in L]; r=[l[5] for l in L]
    vt=[(L[i+1][8]-L[i-1][8]).length*30 for i in range(1,len(L)-1)]; lh=[l[9] for l in L]
    print(f"{n}: buste {y.min():.0f}..{y.max():.0f} (amplitude {np.ptp(y):.0f}) bassin {np.ptp(b):.0f} | tete hauteur {h[0]:.2f} min {min(h):.2f} @ {np.argmin(h)/60:.2f} descente {h[0]-min(h):.2f} | bassin descente {r[0]-min(r):.2f} | tete avance {z[0]-min(z):.2f} | incl max {max(l[3] for l in L):.0f} | pointe max {max(vt):.0f} studs/s @ {(np.argmax(vt)+1)/60:.2f} | main gauche {max((a-lh[0]).length for a in lh):.2f}")
    print('   tete/temps', ' '.join(f"{x:.2f}" for x in h[::5])); print('   buste/temps',' '.join(f"{x:.0f}" for x in y[::5])); print('   pointe v',' '.join(f"{x:.0f}" for x in vt[::4]))
for n in('DROITE','GAUCHE','HAUT'): c=coup(n); st(n,c.v,c.dur)
print('taille perso: tete', fkea(pose(G['HAUT']))['Head'].translation.y+3)
for d in('DROITE','GAUCHE','HAUT'):
    P=fkea(pose(G[d])); q=P['epee']; ax=q.col[1].xyz; print('garde',d,'main',[round(x,2) for x in P['RH'].translation],'lame elevation %.0f lacet %.0f'%(math.degrees(math.asin(ax.y)),math.degrees(math.atan2(ax.x,-ax.z))))
sc,obs,co=scene(); sc.cycles.samples=8; sc.render.resolution_x=sc.render.resolution_y=300
A=fkea(pose(G['HAUT'])); ts=[.0,.13,.23,.30,.36,.42,.48,.55,.65,.78]
W0=300; S=Image.new('RGB',(W0*10,W0*3+0),(20,20,20)); d=ImageDraw.Draw(S)
for r,n in enumerate(('DROITE','GAUCHE','HAUT')):
    c=coup(n)
    for i,t in enumerate(ts):
        img(sc,obs,co,fkea(pose(c.v(t))),'joueur','/tmp/rc.jpg',A); S.paste(Image.open('/tmp/rc.jpg').convert('RGB'),(i*W0,r*W0)); d.text((i*W0+6,r*W0+4),f'{n[:3]} {t:.2f}',font=F2,fill=(255,230,60))
S.save('/tmp/revue_coups.jpg',quality=88)
