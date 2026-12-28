from ea_rendu import *
from ge_lib import fk, cf
GRIP=cf(0,-.06,.0864, 0,0,-1, 1,0,0, 0,-1,0)
JN=["Root","Waist","Neck","RS","RE","RW","LS","LE","LW","RH","RK","RA","LH","LK","LA"]
def eul(a,b,c): return Ry(math.radians(b))@Rx(math.radians(a))@Rz(math.radians(c))
def fkea(o):
    q=dict(o); q['SwordOffset']=Matrix.Identity(4); P=fk(q); P['epee']=P['RH']@o.get('GRIP',GRIP); return P
def dec(s):
    o={}
    for j,t in zip(JN,s.split(';')):
        v=[float(x) for x in t.split(',')]; m=eul(*v[:3])
        if len(v)>3: m=T(v[3]/100,v[4]/100,v[5]/100)@m
        o[j]=m
    return o
