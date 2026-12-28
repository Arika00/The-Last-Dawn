# Passages directs d'un geste à l'autre dans l'espace des courbes (Hermite), position et vitesse continues.
from gestes_cc import *
FIN,CH=.56,.92   # 28/12 : chainAt 1, le coup suivant part à la fin du coup
IN=dict(DROITE=.28,GAUCHE=.28,HAUT=.28,E=.30,IMPARABLE=.30,ESTOC=.28)
RET=dict(DROITE=.3,GAUCHE=.3,HAUT=.3,IMPARABLE=.36,E=.3,ESTOC=.34)
BOSSE={}
def etat(c,t,h=2e-3):
    a,b=c.v(max(t-h,0)),c.v(min(t+h,c.dur)); return c.v(t),{k:(b[k]-a[k])/(2*h) for k in a}
def passage(E,F,T,bo={}):
    v0,d0=E; v1,d1=dict(F[0]),F[1]; v1['ro']+=360*round((v0['ro']-v1['ro'])/360)
    pas={s+'y':min(.14,.3*d) for s in 'rl' if (d:=math.hypot(v1[s+'x']-v0[s+'x'],v1[s+'z']-v0[s+'z']))>.12}
    def f(t):
        u=max(0,min(1,t/T)); h3=u**3-u**2; h1=u**3-2*u**2+u; h2=3*u*u-2*u**3; h0=1-h2; b=math.sin(math.pi*u)**2
        return {k:h0*v0[k]+h1*T*d0[k]+h2*v1[k]+h3*T*d1[k]+(bo.get(k,0)+pas.get(k,0))*b for k in v0}
    return f
def lien(A,B,p0=FIN,bo=None):
    i=IN[B.nom]; T=CH-p0+i; bo=BOSSE.get((A.nom,B.nom),{}) if bo is None else bo; f=passage(etat(A,p0),etat(B,i),T,bo); V=[A.v(p0-.05+k/60) for k in range(3)]; s=0
    while s<T: V.append(f(s)); s+=1/60
    t=i+s-T
    while t<i+.12: V.append(B.v(t)); t+=1/60
    return V
REPOS0=(G['REPOS'],{k:0. for k in PISTES})
def depart(B): i=IN[B.nom]; f=passage(REPOS0,etat(B,i),i,BOSSE.get(('REPOS',B.nom),{})); return [f(k/60) for k in range(int(i*60))]+[B.v(i+k/60) for k in range(5)]
def retour(A): r=RET[A.nom]; f=passage(etat(A,A.dur-r),REPOS0,r,BOSSE.get((A.nom,'REPOS'),{})); return [A.v(A.dur-r-.05+k/60) for k in range(3)]+[f(k/60) for k in range(int(r*60)+1)]
def cout(V,dt=1/60):   # contacts + à-coups + poignet
    P=[pose(v) for v in V]; F=[fkea(o) for o in P]; c=0
    for p in F:
        pts=[p['epee']@Vector((0,y,0)) for y in np.linspace(.45,2.55,10)]
        for k in('Head','UT','LT','RUL','LUL','RLL','LLL','LUA','LLA','RUA','LH'): d=max(dedans(p[k],BOX[k],q) for q in pts); c+=8*max(0,d+.05) if d>0 else 0
        for S in 'RL':
            q=[p[S+'LA']@Vector((a*.12,b*.5,e*.16)) for a in(-1,1) for b in(-1,0,1) for e in(-1,1)]+[p[S+'H'].translation]
            for k in('Head','UT','LT'): d=max(dedans(p[k],BOX[k],x) for x in q); c+=8*max(0,d)
        c+=.02*max(0,ang(p['RH'],p['RLA'])-75); c+=2*max(0,.25-(min(q.y for q in pts)+3))
    g=lambda A,B:min(x:=deg(A.to_quaternion().rotation_difference(B.to_quaternion()).angle),360-x)
    for j in('RS','RE','RW','LS','LE'):
        e=[g(P[i-1][j],P[i][j]) for i in range(1,len(P))]; c+=.004*sum(max(0,x-14) for x in e)+.02*sum(max(0,abs(b-a)-6) for a,b in zip(e,e[1:]))
    return c
if __name__=='__main__':
    L={c.nom:c for c in(droite(),gauche(),haut(),milieu(),imparable(),technique())}; import random,json,sys
    cas=[(a,b) for a in('DROITE','GAUCHE','HAUT') for b in('DROITE','GAUCHE','HAUT','E','IMPARABLE','ESTOC')]+[('REPOS',b) for b in L]+[(a,'REPOS') for a in L]
    seq=lambda k:depart(L[k[1]]) if k[0]=='REPOS' else retour(L[k[0]]) if k[1]=='REPOS' else lien(L[k[0]],L[k[1]])
    from multiprocessing import Pool
    def opt(k):
        random.seed(3); best={}; BOSSE[k]=best; c=c0=cout(seq(k)); ech=dict(px=.25,py=.25,pz=.3,cr=.6,ce=.5,th=15,psi=18,ro=20,cc=6,pr=6)
        if c>.15:
            for it in range(140 if c<1.6 else 900):
                t=dict(best)
                for q in random.sample(list(ech),2): t[q]=max(-4.5*ech[q],min(4.5*ech[q],t.get(q,0)+random.gauss(0,ech[q]*(.9 if it<70 or 140<=it<500 else .3))))
                BOSSE[k]=t; d=cout(seq(k))+.02*sum(abs(x/ech[a]) for a,x in t.items())
                if d<c: c,best=d,t
        BOSSE[k]={a:round(x,2) for a,x in best.items()}; return k,round(c0,2),round(c,2),BOSSE[k]
    with Pool(2) as p: res=p.map(opt,cas,chunksize=1)
    for r in res: print(r); BOSSE[r[0]]=r[3]
    json.dump([[list(k),v] for k,v in BOSSE.items()],open('bosses.json','w'))
    for k in cas: bilan('%s>%s'%k,[pose(v) for v in seq(k)])
