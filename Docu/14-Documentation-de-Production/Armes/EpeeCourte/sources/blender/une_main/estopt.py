from estg import *
import numpy as np, random
base={k:[x for x in v if x[1] is not None] for k,v in L0.items()}
base['gy']=[(.20,1.24),(.31,1.16),(.40,.80),(.48,.40),(.60,.38),(.74,.86)]
def ang_(A,B): a=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle); return min(a,360-a)
def score(d,det=False):
    c=avec({k:[(0,None)]+v for k,v in d.items()}); P=[c.pose(i/60) for i in range(59)]; s=0;m=0;mv=0
    for j in('LS','LE'):
        w=[ang_(P[i-1][j],P[i][j]) for i in range(1,len(P))]; mv=max(mv,max(w)); k=np.abs(np.diff(w)); m=max(m,k.max()); s+=np.sum(np.maximum(0,k-4)**2)+.3*np.sum(np.maximum(0,np.array(w)-18)**2)
    return (s,m,mv) if det else s
E=dict(gx=.06,gy=.06,gz=.06,cl=.15,ci=.1)
r=random.Random(3); d=base; c=score(d); print('départ',score(d,True))
L={'gx':.2,'gy':.2,'gz':.2,'cl':.5,'ci':.3}
def dist(d): return sum(((v-b)/L[k])**2 for k in d for (t,v),(_,b) in zip(d[k],base[k]))*1.5
b=c
for it in range(450):
    u={k:list(v) for k,v in d.items()}
    for _ in range(r.choice((1,2,3))):
        k=r.choice(list(u)); i=r.randrange(len(u[k])); u[k][i]=(u[k][i][0],u[k][i][1]+r.gauss(0,E[k]))
    s=score(u)+dist(u)
    if s<b: b,d=s,u
print('fin',score(d,True),dist(d)); d={k:[(t,round(v,2)) for t,v in x] for k,x in d.items()}; print(d)
import json; json.dump(d,open('estoc_gauche.json','w'))
c=avec({k:[(0,None)]+v for k,v in d.items()}); bilan('opt',poses(c),contact=.48)
TT=[0,.12,.20,.31,.38,.44,.48,.58,.66,.76,.9]; planche([fkea(c.pose(t)) for t in TT],'/tmp/est_opt.png',['%.2f'%t for t in TT],px=190)
