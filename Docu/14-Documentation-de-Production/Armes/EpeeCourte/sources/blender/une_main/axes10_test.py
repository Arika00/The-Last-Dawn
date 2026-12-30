# changements au hasard, repris en plein mouvement : poignet, vitesse, accélération, contacts
from axes10 import *
B0={tuple(a):b for a,b in json.load(open('axes10.json'))}
def d3(f,k,t,h=.002):
    a,b,c=f(max(t-h,0))[k],f(t)[k],f(t+h)[k]; return b,(c-a)/(t+h-max(t-h,0)),(c-2*b+a)/h**2 if t>h else 0.
class Etat:
    def __init__(s,g): s.W={g:1.}; s.E=(dict(G[g]),dict(Z0),dict(Z0)); s.c=g; s.t=9; s.f=lambda t:s.E[0]
    def vise(s,c):
        t=s.t
        if t<TT+.01:
            f=s.f; f0,f1,f2=f(max(t-.002,0)),f(t),f(t+.002); h=min(t,.002)
            s.E=(f1,{k:(f2[k]-f0[k])/(.002+h) for k in PISTES},{k:((f2[k]-2*f1[k]+f0[k])/.002**2 if t>.002 else 0.) for k in PISTES})
            u=min(t/TB,1); p=u**3*(10-15*u+6*u*u); W={a:x*(1-p) for a,x in s.W.items()}; W[s.c]=W.get(s.c,0)+p; s.W=W
        else: s.E=(dict(G[s.c]),dict(Z0),dict(Z0)); s.W={s.c:1.}
        bo={}
        for a,x in s.W.items():
            if a!=c:
                for k,z in B0[(a,c)].items(): bo[k]=bo.get(k,0)+x*z
        s.c=c; s.t=0; s.f=seg_(s.E,c,bo)
if __name__=='__main__':
    rn=np.random.default_rng(4); pire=(0,)
    for dt_ in (.08,.12,.16,.2,.26,.32):
        R=[]
        for n in range(14):
            g=list(G)[rn.integers(3)]; e=Etat(g); P=[]; seq=[g]; nx=0
            for i in range(90):
                if i/60>=nx and i<60:
                    c=[x for x in('GAUCHE','DROITE','HAUT') if x!=e.c][rn.integers(2)]; e.vise(c); seq.append(c[0]); nx=i/60+dt_*rn.uniform(.8,1.3)
                P.append(pose(e.f(e.t))); e.t+=1/60
            R.append(mesure(P)[1:])
        print(dt_,'max poignet %.0f vitesse %.0f accel %.1f contact %.2f'%tuple(np.max(R,0)),flush=True)
