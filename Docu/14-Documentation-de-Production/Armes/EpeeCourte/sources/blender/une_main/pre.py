from trans8 import *
from multiprocessing import Pool
if __name__=='__main__':
    for k in list(BOSSE):
        if 'HAUT' in k[0] or 'DROITE' in k[0]: BOSSE[k]={}
    J=[k for k in PAIRES if k[1]=='REPOS' or k[0]=='REPOS' or k[1][:6]=='GARDE_']
    with Pool(2) as P: R=P.map(go,J,chunksize=1)
    for k,deux,c0,d0,c,d,x in R: BOSSE[k]={q:v for q,v in zip(V9,x[:9]) if abs(v)>.004}; print('_'.join(k),c0,'->',c,d,flush=True)
    json.dump([[list(k),v] for k,v in BOSSE.items() if v],open('bosses.json','w'))
