import chocs8 as C, copy, json, trans8 as TR
from pass_cc import G
import numpy as np, sys
class X: pass
def rep(c):
    d=X(); d.nom=c.nom; d.v=c.v; d.g0=dict(G['REPOS']); return d
if __name__=='__main__':
    L0=dict(TR.L)
    def go(a): TR.L={k:rep(L0[k]) for k in('DROITE','GAUCHE','HAUT')}; return C.go(a)
    from multiprocessing import Pool
    with Pool(2) as P: R=P.map(go,[(q,n) for q in('BLOQUE','PARE') for n in('DROITE','GAUCHE','HAUT')],chunksize=1)
    B={}
    for r in R: print(r[:6]); B['%s_%s'%r[:2]]=r[6]
    json.dump(B,open('chocs8_repos.json','w'))
