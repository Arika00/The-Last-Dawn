# réglage fin : main dans l'axe de l'avant-bras (poignet), sans toucher à l'allure du geste ; variables : coude (cr, ce), prise (pr), roulis (ro, estoc seulement), petits écarts de la main
import sys, json, random
import coups_cc, gestes_cc as GE
from cc import *
K=coups_cc; K.BRUT[0]=True
def orient_ok(c,n=2):
    dur=c.dur; m=int(round(dur*60)); P=[]; V=[]
    for i in range(m+1): v=c.v(i/60); V.append(v); P.append(pose(v))
    return V,P
g_=lambda A,B:min(x:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-x)
def cout(c,contact):
    V,P=orient_ok(c); s=0; mx=0; F=[fkea(o) for o in P]
    for i,(v,o,p) in enumerate(zip(V,P,F)):
        t=i/60; b=deg(o['RW'].col[1].xyz.normalized().angle(Vector((0,1,0)))); bord=min(1,min(t,c.dur-t)/.10); lim=20+28*(1-bord); w=2.2 if abs(t-contact)<.10 else 1
        s+=w*max(0,b-lim)**1.5*.02; mx=max(mx,b*bord)
        q=[p['RLA']@Vector((x*.17,y*.5,z*.17)) for x in(-1,1) for y in(-1,0,1) for z in(-1,1)]+[p['RUA']@Vector((0,-.45,0)),p['RH'].translation]
        for k in('UT','Head','LT'): s+=12*max(0,max(dedans(p[k],BOX[k],x) for x in q)-.02)
        sh=(p['UT']@Vector((.8125,.5625,0))); eb=p['RLA']@Vector((0,.5,0)); s+=1.2*w*max(0,eb.y-sh.y+.05)*(1 if p['RH'].translation.y<sh.y else 0)   # coude haut alors que la main est basse
        pts=[p['epee']@Vector((0,y,0)) for y in(.45,.8,1.2,1.6,2.0,2.5)]
        for k in('Head','UT','LT','RUL','LUL','LUA','LLA','LH','LLL','RUA'): s+=12*max(0,max(dedans(p[k],BOX[k],x) for x in pts))
    for j in('RS','RE','RW'):
        e=[g_(P[i-1][j],P[i][j]) for i in range(1,len(P))]; s+=.02*sum(max(0,x-(26 if j!='RW' else 20)) for x in e)+.03*sum(max(0,abs(b-a)-9) for a,b in zip(e,e[1:]))
    r=[v['ro'] for v in V]; s+=.004*sum(max(0,abs(b-a)-6) for a,b in zip(r,r[1:])); a=[p['pr'] for p in V]; s+=.02*sum(max(0,abs(y-x)-4) for x,y in zip(a,a[1:]))
    return s,mx
CAS=dict(DROITE=(K.droite,.46),GAUCHE=(K.gauche,.46),ESTOC=(K.milieu,.48),HAUT=(K.haut,.47),E=(GE.technique,.76),IMPARABLE=(GE.imparable,.87),SAUT=(GE.saut,.60),DOS=(GE.dos,.57))
def fab(nom,X):
    f,_=CAS[nom]; orig=Clip.__init__
    def init(s,n,d,g0,g1=None,coupe=None,lam=2.0e-6,**p):
        q=dict(p)
        for k,c in X.items():
            if k in('dx','dy','dz'): kk='p'+k[1]; h=piste([tuple(x) for x in c]); q[kk]=[(t,x if x is None else x+float(h(t))) for t,x in p[kk]]
            else: q[k]=[(0,None)]+[tuple(x) for x in c]
        orig(s,n,d,g0,g1,coupe,lam,**q)
    Clip.__init__=init
    try: return f()
    finally: Clip.__init__=orig
def travail(a):
    nom,seed,it=a; rnd=random.Random(seed); f,ct=CAS[nom]; c0=f(); T=dict(ESTOC=[.10,.20,.31,.40,.47,.56,.68,.82],E=[.12,.24,.36,.48,.60,.68,.73,.78,.84,.92,1.02,1.12],IMPARABLE=[.12,.26,.42,.58,.70,.78,.84,.90,.97,1.07,1.18,1.30,1.40],SAUT=[.10,.20,.30,.40,.48,.54,.60,.67,.77,.90],DOS=[.12,.24,.36,.44,.50,.56,.62,.70,.82,.96,1.08]).get(nom,[.10,.20,.30,.38,.44,.50,.57,.65,.77])
    X={k:[[t,float(c0.v(t)[k])] for t in T] for k in('cr','ce','pr')}
    if nom=='ESTOC': X['ro']=[[t,float(c0.v(t)['ro'])] for t in T]
    for k in('dx','dy','dz'): X[k]=[[0,0.]]+[[t,0.] for t in T]+[[c0.dur,0.]]
    if seed%2: X['pr']=[[t,55. if nom=='ESTOC' else 30.] for t in T]
    e=dict(cr=.7,ce=.7,pr=18,ro=30,dx=.10,dy=.10,dz=.12); lim=dict(cr=(-2.5,2.5),ce=(-2.5,2.5),pr=(0,66),ro=(-400,300),dx=(-.28,.28),dy=(-.28,.28),dz=(-.30,.30))
    pen=lambda X:.6*sum(abs(x[1]) for k in('dx','dy','dz') for x in X[k])+.02*sum(abs(x[1]) for x in X['cr'])+.02*sum(abs(x[1]) for x in X['ce'])
    best=cout(fab(nom,X),ct)[0]+pen(X)
    for i in range(it):
        s=1 if i<it*.45 else .45 if i<it*.75 else .18; Y=json.loads(json.dumps(X))
        for _ in range(rnd.choice((1,1,2,3))):
            k=rnd.choice(list(X)); L=Y[k]; j=rnd.randrange(1,len(L)-1) if k[0]=='d' else rnd.randrange(len(L)); d=rnd.gauss(0,e[k]*s)
            for jj in ([j] if rnd.random()<.6 else [j,min(j+1,len(L)-(2 if k[0]=='d' else 1))]): L[jj][1]=max(lim[k][0],min(lim[k][1],L[jj][1]+d))
        y=cout(fab(nom,Y),ct)[0]+pen(Y)
        if y<best: best,X=y,Y
    c,mx=cout(fab(nom,X),ct); return nom,seed,round(best,2),round(mx),{k:[[t,round(x,2)] for t,x in v] for k,v in X.items()}
if __name__=='__main__':
    from multiprocessing import Pool; import time
    t=time.time(); noms=sys.argv[2:]; it=int(sys.argv[1]); 
    for n in noms: print(n,'départ',[round(x,1) for x in cout(CAS[n][0](),CAS[n][1])],time.time()-t)
    with Pool(2) as p: R=p.map(travail,[(n,s,it) for n in noms for s in(0,1)],chunksize=1)
    try: A=json.load(open('prises.json'))
    except Exception: A={}
    for n in noms:
        r=min((x for x in R if x[0]==n),key=lambda x:x[2]); print([x[1:4] for x in R if x[0]==n]); A[n]=r[4]
    json.dump(A,open('prises.json','w')); print(round(time.time()-t))
