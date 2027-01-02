import json, sys
from pass_cc import *
import chocs8 as C8, chocs_repos as RP, trans8 as TR
C8.TC=(.37,.40,.43,.455,.48,.505,.53,.56); C8.ITS=22000
L0=dict(TR.L); TC0=C8.TC; TCD=(.42,.435,.45,.47,.49,.51,.535,.56); C8.BOX['Head']=[x*1.12 for x in C8.BOX['Head']]
def one(a):
    q,n,v=a; C8.TC=TCD if n=='DROITE' else TC0; TR.L={k:(RP.rep(L0[k]) if v=='r' else L0[k]) for k in('DROITE','GAUCHE','HAUT')}; return a,C8.go((q,n))
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(q,n,v) for v in 'rb' for q in('BLOQUE','PARE') for n in('DROITE','GAUCHE','HAUT')]
    O={}
    with Pool(2) as P:
        for a,r in P.imap_unordered(one,J,chunksize=1): print(*a,r[2:6],flush=True); O['_'.join(a)]=r[6]; json.dump(O,open('/tmp/tous10.json','w'))
