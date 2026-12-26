# règle l'inclinaison de l'épée dans le poing (pr), et le roulis pour l'estoc, pour que la main reste dans l'axe de l'avant-bras
from cc import *
def pli_v(v,ro,pr):
    w=dict(v); w['ro']=ro; w['pr']=pr; o=pose(w); return deg(o['RW'].col[1].xyz.normalized().angle(Vector((0,1,0))))
def regle(c,TK,prmax=62,ro=False,cible=16,prK=.004,garde0=True):
    out=[]; r0=c.v(0)['ro']; prev=None
    for t in TK:
        v=c.v(t); best=None
        for pr in range(0,prmax+1,4):
            for d in (range(-60,61,6) if ro else (0,)):
                a=max(0,pli_v(v,v['ro']+d,pr)-cible); s=a+.10*pr*.5+(.10*abs(d) if ro else 0)+(0 if prev is None else .12*abs(pr-prev[0])+.10*abs(v['ro']+d-prev[1]))
                if best is None or s<best[0]: best=(s,pr,v['ro']+d,a+cible)
        prev=(best[1],best[2]); out.append((t,best[1],round(best[2],1),round(best[3])))
    return out
