import bcl
from bcl_coups import *
import axes_cc
OUT={}
for (a,b),bo in axes_cc.AX_B.items():
    us=np.arange(31)/30; S=scene([axes_cc.melange(a,b,u,bo) for u in us]); s=us*us*(3-2*us); w=np.sin(np.pi*us)**2; A_,B_=np.array(GB[a],float),np.array(GB[b],float)
    f=lambda x,det=False: (lambda q:(cout(S,q,None,True),q))(A_+(B_-A_)*s[:,None]+x*w[:,None])
    def tot(x): (c,D,B,_),q=f(x); return float(c.sum()*.4)+acc(B,q)+.03*np.abs(x/np.array([.2,.2,.2,20,20,8])).sum()
    rng=np.random.default_rng(1); x=np.zeros(6); best=b0=tot(x)
    for i in range(2500):
        y=x+rng.normal(size=6)*np.array([.2,.2,.2,18,18,6])*(rng.random(6)<.5)*(1 if i<1200 else .25); y=np.clip(y,-np.array([.9,.9,.9,80,70,22]),np.array([.9,.9,.9,80,70,22])); z=tot(y)
        if z<best: best,x=z,y
    (c,D,B,_),q=f(x); print(a,b,round(b0,1),round(best,1),np.round(x,2),{k:(round(float(v.max()),2),round(float(us[int(v.argmax())]),2)) for k,v in D.items() if v.max()>.03}); OUT[a+'_'+b]=np.round(x,2).tolist()
json.dump(OUT,open('bcl_axes.json','w'))
RE={}
for g in('DROITE','GAUCHE','HAUT'):
    p=np.array(CG[g]); 
    for nom,t in dict(ENCAISSE=(p[0]-.02,p[1]-.03,p[2]+.26,p[3],p[4]-2),DEVIE=(-1.0,max(p[1],.7)+.08,-1.22,38,6),BAISSE=(-1.25,-.10,-.40,68,-8)).items():
        S1=scene([G[g]]); q,b=statique(S1,cible([t]),GB[g],N=2500,lien=.10 if nom=='ENCAISSE' else .02,tours=9); d=cout(S1,q[None],cible([t]),True)[1]; RE[nom+'_'+g]=np.round(q,2).tolist(); print(nom,g,round(b,2),np.round(q,2),{k:round(float(v[0]),2) for k,v in d.items() if v[0]>0})
json.dump(RE,open('bcl_react.json','w'))
