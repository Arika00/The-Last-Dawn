from pli_opt import *
def multi(g):
    a=b='GAUCHE'; r=random.Random(g); t0,t1=({},{}) if g%2 else (dict(BOSSE[(a,b)]),dict(BOSSE[('TARD_'+a,b)])); c,m=co(a,b,t0,t1)
    for it in range(900):
        u=[dict(t0),dict(t1)]; w=r.randrange(2)
        for q in r.sample(list(ECH),r.choice((1,2,3))): u[w][q]=max(-5*ECH[q],min(5*ECH[q],u[w].get(q,0)+r.gauss(0,ECH[q]*(1. if it<450 else .25))))
        d,n=co(a,b,*u)
        if d<c: c,m,(t0,t1)=d,n,u
    z=lambda t:{q:round(x,2) for q,x in t.items() if abs(x)>.005}
    return round(c,2),round(m),z(t0),z(t1)
if __name__=='__main__':
    with Pool(2) as P: R=P.map(multi,[1,2,3,4,5,6],chunksize=1)
    R.sort(key=lambda x:x[0]); [print(x[:2]) for x in R]; print(R[0])
    BOSSE[('GAUCHE','GAUCHE')],BOSSE[('TARD_GAUCHE','GAUCHE')]=R[0][2:]
    json.dump([[list(k),v] for k,v in BOSSE.items()],open('bosses.json','w'))
