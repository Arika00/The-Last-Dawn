import json
from pass_cc import *
import chocs8 as C8, chocs_repos as RP, trans8 as TR
C8.TC=(.425,.44,.455,.48,.505,.53,.56); C8.ITS=26000
L0=dict(TR.L); C8.BOX['Head']=[x*1.12 for x in C8.BOX['Head']]
def one(a):
    q,n,v=a; TR.L={k:(RP.rep(L0[k]) if v=='r' else L0[k]) for k in('DROITE','GAUCHE','HAUT')}; return a,C8.go((q,n))
if __name__=='__main__':
    from multiprocessing import Pool
    O=json.load(open('/tmp/tous10.json')); J=[(q,'HAUT',v) for q in('BLOQUE','PARE') for v in 'rb']
    with Pool(2) as P:
        for a,r in P.imap_unordered(one,J,chunksize=1): print(*a,r[2:6],flush=True); O['_'.join(a)]=r[6]; json.dump(O,open('/tmp/tous11.json','w'))
    print('FINI',flush=True)
