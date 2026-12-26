from pass_cc import *
import json,tard3,liens4
for k,v in json.load(open('bosses.json')): BOSSE[tuple(k)]=v
L=dict(tard3.L)
def pli(V):
    r=[]
    for v in V:
        p=fkea(pose(v)); r.append(ang(p['RH'],p['RLA']))
    return r
def bos(a,b,p):
    if a in('DROITE','GAUCHE','HAUT'):
        k=max(0,min(1,(.72-p)/.1)); x,y=BOSSE.get((a,b),{}),BOSSE.get(('TARD_'+a,b),{}); return {q:x.get(q,0)*k+y.get(q,0)*(1-k) for q in{*x,*y}}
    return BOSSE.get((a,b),{})
FC=dict(ESTOC=.815,E=1.24,IMPARABLE=1.49)
if __name__=='__main__':
    for b in('DROITE','GAUCHE','HAUT','ESTOC'):
        d=pli(depart(L[b])); print('REPOS',b,round(max(d)))
        for a in('DROITE','GAUCHE','HAUT','ESTOC','E','IMPARABLE'):
            if b=='ESTOC' and a in FC: continue
            ps=(.56,.64,.70,.76) if a not in FC else dict(ESTOC=(.6,.76),E=(.95,1.1),IMPARABLE=(1.15,1.3))[a]
            o=[]
            for p in ps:
                T=max(FC.get(a,CH)-p,0)+IN[b]; f=passage(etat(L[a],p),etat(L[b],IN[b]),T,bos(a,b,p)); n=int(T*60); w=pli([f(j*T/n) for j in range(n+1)]); o.append((p,round(max(w)),round(w.index(max(w))/n,2)))
            print(a,b,o)
