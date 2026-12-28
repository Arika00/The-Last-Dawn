from p5 import *
V6={}
for n,(x,y,z,cl,ci) in {'1':(-.20,.42,-1.62,-1.1,.3),'2':(-.10,.50,-1.58,-1.0,.2),'3':(-.22,.28,-1.60,-1.0,.3),'4':(-.05,.36,-1.62,-1.1,.2)}.items(): V6[n]=monde(b,x,y,z,cl=cl,ci=ci)
if __name__=='__main__':
    P=[]
    for n,v in V6.items():
        o=fin(v,(-6,0,4)); p=fkea(o); P.append(p); bilan(n,[o])
        lame=[p['epee']@Vector((0,y,0)) for y in np.linspace(.45,2.55,30)]; m=[p[k]@Vector((0,q,0)) for k,q in(('LH',0),('LLA',-.4),('LLA',0))]; print('  main-lame',round(min((a-b_).length for a in lame for b_ in m),2),E3(o['LS']),E3(o['LE']))
    planche(P,'v8.png',list(V6),vues=('dos','trois','profil','face'),px=230)
