import coups_cc as K
from cc import *
import itertools
def essai(a,b,c_,d):
    c=K.gauche(); L=[list(x) for x in c.p['ro']]
    for x in L:
        for t,v in((.35,a),(.40,b),(.45,c_),(.50,d)):
            if abs(x[0]-t)<.004: x[1]=v
    c.p['ro']=[tuple(x) for x in L]; c.f['ro']=piste(c.p['ro']); return c
def note(c):
    P=[c.pose(i/120) for i in range(30,72)]; F=[fkea(p) for p in P]; w=max(ang(p['RH'],p['RLA']) for p in F); e=[g(P[i-2]['RW'],P[i]['RW']) for i in range(2,len(P))]; return w,max(e),[round(K.tranchant(c,t)) for t in(.42,.44,.46,.48,.50)]
g=lambda A,B:min(x:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-x)
print(note(K.gauche())); R=[]
for v in itertools.product((-130,-120,-108),(-100,-85,-70,-55),(-25,-12,0),(5,11)):
    w,e,t=note(essai(*v)); R.append((max(0,w-24)*1.5+max(0,e-34)*.8+t[2]*.6+t[1]*.25+t[3]*.6,v,round(w),round(e),t))
R.sort(); [print(x) for x in R[:6]]
