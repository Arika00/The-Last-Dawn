import json,sys
import chocs_tous as B, trans8 as T, chocs8 as C_8
from pass_cc import *
O=json.load(open('/tmp/tous10.json'))
def g_(a,b): return min(x:=deg(a.to_quaternion().rotation_difference(b.to_quaternion()).angle),360-x)
for v in 'rb':
  c=(B.RP.rep(B.L0['DROITE']) if v=='r' else B.L0['DROITE'])
  for q in('BLOQUE','PARE'):
    for tc in (.42,.435,.45,.47,.49,.51,.535,.56):
        d,f=C_8.choc(c,tc,q,(float(sys.argv[1]) if len(sys.argv)>1 and q=='PARE' else None),O['%s_DROITE_%s'%(q,v)] if 'z' not in sys.argv else [{},{}]); P=[pose(c.v(tc-3/60+i/60)) for i in range(3)]+[pose(f(i/60)) for i in range(int(d*60)+1)]; w=(0,0,'');j=(0,0,'')
        for J in('RS','RE','RW','LS','LE'):
            e=[g_(a[J],b[J]) for a,b in zip(P,P[1:])]
            for i,x in enumerate(e): w=max(w,(round(x),i,J))
            for i in range(1,len(e)): j=max(j,(round(abs(e[i]-e[i-1])),i,J))
        W=max((round(ang(fkea(p)['RH'],fkea(p)['RLA'])),i) for i,p in enumerate(P)); print(v,q,tc,'vit',w,'acc',j,'poignet',W)
