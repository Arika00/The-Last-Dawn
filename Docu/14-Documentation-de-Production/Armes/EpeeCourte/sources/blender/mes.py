# mesures d'un geste : arc et vitesse de la pointe, buste, poignet, portée, lame visible dans les deux caméras du jeu
from gestes_cc import *
CAM=dict(expl=Vector((1.90,3.98,8.42)),comb=Vector((4.50,3.73,7.36)))
FR=dict(DROITE=(.375,.545),GAUCHE=(.375,.545),HAUT=(.375,.545),ESTOC=(.41,.555),E=(.66,.86),IMPARABLE=(.77,.95),SAUT=(.52,.642),DOS=(.42,.66))
def vis(p,cam):
    n=0
    for y in np.linspace(.55,2.5,8):
        q=p['epee']@Vector((0,float(y),0)); ok=1
        for s in np.linspace(.55,.985,34):
            x=cam.lerp(q,float(s))
            if any(dedans(p[k],BOX[k],x)>0 for k in BOX): ok=0; break
        n+=ok
    return n/8
def mes(c,dt=1/120):
    N=int(round(c.dur/dt)); P=[fkea(c.pose(i*dt)) for i in range(N+1)]; tip=[p['epee']@Vector((0,2.55,0)) for p in P]; a,b=[int(round(x/dt)) for x in FR[c.nom]]
    d=[0]+[(tip[i]-tip[i-1]).length for i in range(1,N+1)]; yaw=[deg(math.atan2(-p['UT'].col[2].x,p['UT'].col[2].z)) for p in P]; w=[ang(p['RH'],p['RLA']) for p in P]
    A,B=[int(round((x)/dt)) for x in (FR[c.nom][0]-.06,FR[c.nom][1]+.10)]
    pt=min((min((p['epee']@Vector((0,y,0))).z for y in(1.5,2.0,2.48) if abs((p['epee']@Vector((0,y,0))).x)<1.3) if any(abs((p['epee']@Vector((0,y,0))).x)<1.3 for y in(1.5,2.0,2.48)) else 0) for p in P[a:b+1])
    V={k:[vis(P[i],cv) for i in range(a,b+1,3)] for k,cv in CAM.items()}
    print('%-9s arc actif %.1f, arc coup %.1f, vmax %.0f@%.2f, buste %.0f, poignet %.0f (coup %.0f), portée z %.2f, visible %s'%(c.nom,sum(d[a:b+1]),sum(d[A:B+1]),max(d)/dt,d.index(max(d))*dt,max(yaw)-min(yaw),max(w),max(w[A:B]),-pt,{k:round(sum(v)/len(v),2) for k,v in V.items()}))
if __name__=='__main__':
    import sys
    for f in [x for x in (droite,gauche,haut,milieu,technique,imparable,saut,dos) if len(sys.argv)<2 or x.__name__ in sys.argv[1:]]: mes(f())
