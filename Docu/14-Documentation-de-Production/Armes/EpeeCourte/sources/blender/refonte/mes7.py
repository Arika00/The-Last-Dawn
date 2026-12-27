# mesures : portée, vitesse, visibilité caméra, ordre de la chaîne (instant où chaque étage va le plus vite pendant la frappe), équilibre
from coups7 import *
sys.argv=[sys.argv[0]]+sys.argv[1:]
CAM=dict(expl=Vector((1.90,3.98,8.42)),comb=Vector((4.50,3.73,7.36)))
def vis(p,cam):
    n=0
    for y in np.linspace(.55,2.5,8):
        q=p['epee']@Vector((0,float(y),0)); n+=not any(dedans(p[k],BOX[k],cam.lerp(q,float(s)))>0 for s in np.linspace(.55,.985,34) for k in BOX)
    return n/8
def mes(c):
    dt=1/240; N=int(c.dur/dt); P=[fkea(c.pose(i*dt)) for i in range(N+1)]; tip=[p['epee']@Vector((0,2.55,0)) for p in P]; h=[p['RH'].translation for p in P]; a,b=int(.26/dt),int(.62/dt)
    yaw=lambda k:[deg(math.atan2(-p[k].col[2].x,p[k].col[2].z)) for p in P]; r=lambda k:np.unwrap(np.radians(yaw(k)))
    pi=[deg(math.atan2(-p['UT'].col[1].z,p['UT'].col[1].y)) for p in P]
    pk=lambda d:(int(np.argmax(np.abs(np.array(d))[a:b]))+a)*dt
    co=[(-p['RUA'].col[1].xyz).angle(-p['RLA'].col[1].xyz) for p in P]
    ch=dict(pied_avant=.39,poids=pk(np.diff([p['LT'].translation.z for p in P])),bassin=pk(np.diff(r('LT'))),buste=pk(np.diff(r('UT'))) if c.nom!='HAUT' else pk(np.diff(pi)),coude=pk(np.minimum(np.diff(co),0)),main=pk([(h[i+1]-h[i]).length for i in range(N)]),pointe=pk([(tip[i+1]-tip[i]).length for i in range(N)]))
    fa,fb=int(.36/dt),int(.51/dt); pt=min(min((p['epee']@Vector((0,y,0))).z for y in(1.5,2.0,2.48) if abs((p['epee']@Vector((0,y,0))).x)<1.3) if any(abs((p['epee']@Vector((0,y,0))).x)<1.3 for y in(1.5,2,2.48)) else 0 for p in P[fa:fb]); tc=next((i*dt for i in range(fa,N) if c.nom!='HAUT' and tip[i].x*tip[i-1].x<=0),None)
    print(c.nom,'chaîne',{k:round(v,3) for k,v in ch.items()},'| portée z %.2f, vmax %.0f, centre à %s, arc actif %.1f, buste %.0f°, bassin %.0f°, visible'%(-pt,max((tip[i+1]-tip[i]).length for i in range(N))/dt,tc and round(tc,3),sum((tip[i+1]-tip[i]).length for i in range(fa,fb)),max(yaw('UT'))-min(yaw('UT')),max(yaw('LT'))-min(yaw('LT'))),{k:round(sum(vis(P[i],cv) for i in range(fa,fb,4))/len(range(fa,fb,4)),2) for k,cv in CAM.items()})
if __name__=='__main__':
    for n in CLES: mes(coup(n))
