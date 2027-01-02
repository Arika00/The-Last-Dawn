# après une retouche du coup droit seul : raccords, retours, bouclier et chocs qui le concernent ; le reste n'est pas recalculé
import json,sys,numpy as np; e=sys.argv[1]; sys.argv=['x']; D='DROITE'
from multiprocessing import Pool
if e=='liens':
    import trans8 as T; T.PAIRES=[k for k in T.PAIRES if D in k]; T.boucle(2)
if e=='rendu':
    src=open('rendu10.py').read().replace('for a in D3 for b in D3],chunksize','for a in D3[:1] for b in D3],chunksize').replace("    json.dump([[list(k),v[1]] for k,v in O.items()],open('rendu10.json','w'))","    AV={tuple(k):v for k,v in json.load(open('rendu10.json'))}; AV.update({k:v[1] for k,v in O.items()}); json.dump([[list(k),v] for k,v in AV.items()],open('rendu10.json','w'))")
    open('_rendu_d.py','w').write(src); import subprocess; subprocess.run([sys.executable,'_rendu_d.py'],check=True)
if e=='bcl_liens':
    import bcl_liens as B; C6=('DROITE','GAUCHE','HAUT'); X=(*C6,'IMPARABLE','ESTOC'); P2=[(a,b) for a in C6 for b in X if D in(a,b)]
    with Pool(2) as p: R=p.map(B.tard,P2)
    for r in R: print(r)
    t=json.load(open('bcl_tard.json'))
    for r in R:
        t.pop(r[0]+'>'+r[1],None)
        if r[4]: t[r[0]+'>'+r[1]]=r[4]
    json.dump(t,open('bcl_tard.json','w')); B.TU.clear(); B.TU.update({tuple(k.split('>')):np.array(v) for k,v in t.items()})
    with Pool(2) as p: R=p.map(B.travail,P2+[('REPOS',D),(D,'REPOS')],chunksize=1)
    o=json.load(open('bcl_bosses.json')); o={k:v for k,v in o.items() if not k.startswith('TARD_')}; o.update({'TARD_%s_%s'%k:np.round(v,2).tolist() for k,v in B.TU.items()})
    for r in R:
        print(r); k=r[0]+'_'+r[1]; o.pop(k,None)
        if any(r[4]): o[k]=r[4]
    json.dump(o,open('bcl_bosses.json','w'))
if e=='bcl_rendu':
    import bcl_rendu10 as B; o=json.load(open('bcl_rendu10.json'))
    with Pool(2) as P:
        for ab,b0,b,x,d in P.imap_unordered(B.un,[k for k in B.R if k[0]==D],chunksize=1): print(ab,b0,b,x,d); o['RENDU_'+'_'.join(ab)]=x
    json.dump(o,open('bcl_rendu10.json','w'))
if e=='chocs':
    import chocs_tous as B; o=json.load(open('/tmp/tous10.json'))
    with Pool(2) as P:
        for a,r in P.imap_unordered(B.one,[(q,D,v) for v in 'rb' for q in('BLOQUE','PARE')],chunksize=1): print(*a,r[2:6],flush=True); o['_'.join(a)]=r[6]
    json.dump(o,open('/tmp/tous10.json','w')); json.dump(o,open('chocs10.json','w'))
