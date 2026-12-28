from p3 import *
def monde(v,x,y,z,**d):
    root=T(v['bx'],v['by'],v['bz'])@rot(v['ba'],v['bb'],v['bc']); B=T(*root.translation)@rot(v['ca'],v['cb'],v['cc']); g=B.inverted()@Vector((x,y,z)); return var(v,gx=g.x,gy=g.y,gz=g.z,**d)
V4={'M':monde(b,-.62,.62,-1.45,cl=-.1),
 'N':monde(b,-.50,.80,-1.38,cl=0),
 'O':monde(b,-.66,.42,-1.36,cl=.1),
 'P':monde(b,-.40,.66,-1.50,cl=.15),
 'Q':monde(b,-.56,.98,-1.18,cl=0)}
if __name__=='__main__':
    P=[]
    for n,v in V4.items():
        o=fin(v); p=fkea(o); P.append(p); bilan(n,[o]); print('   LS',E3(o['LS']),'LE',E3(o['LE']))
    planche(P,'v5.png',list(V4),vues=('dos','trois','profil','face'),px=230)
