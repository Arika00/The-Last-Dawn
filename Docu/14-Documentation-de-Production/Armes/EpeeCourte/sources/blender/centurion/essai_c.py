import sys; sys.argv=['x']
import course9 as Q
from course9 import *
import itertools
def ev(X):
    Q.PRISE.update(cr=X[0],ce=X[1],ro=X[2],pr=X[3]); Q.PSI[:]=[X[4],X[5]]; s=0; W=0
    for i in range(0,12):
        o=course(i/12); p=fkea(pose(o)); w=ang(p['RH'],p['RLA']); W=max(W,w); s+=max(0,w-14)**1.3*.1
        pts=[p['epee']@Vector((0,y,0)) for y in(.6,1.2,1.8,2.5)]
        for k in('RUL','RLL','RF','LT','UT','LUL','LLL'): s+=12*max(0,max(dedans(p[k],BOX[k],x) for x in pts)+.10)
        s+=4*max(0,.35-(min(x.y for x in pts)+3)); el=p['UT'].inverted()@(p['RLA']@Vector((0,.5,0))); s+=1.5*max(0,el.x-1.25)
    return s+.01*abs(X[4]+8)+.006*X[3],W
import random; B=None
for sd in range(4):
    r=random.Random(sd); x=[-1,-.5,r.uniform(-180,180),20,-8,0]; c,w=ev(x)
    for i in range(500):
        f=1-i/500; y=[a+r.gauss(0,q)*(.1+f)*(r.random()<.5) for a,q in zip(x,(.4,.4,40,10,8,5))]; y[3]=min(60,max(0,y[3])); y[0]=max(-2,min(2,y[0])); y[1]=max(-2,min(2,y[1])); d,v=ev(y)
        if d<c: x,c,w=y,d,v
    print(sd,round(c,2),round(w),[round(a,2) for a in x],flush=True)
    if B is None or c<B[0]: B=(c,x)
json.dump(B[1],open('prise_course9.json','w'))
