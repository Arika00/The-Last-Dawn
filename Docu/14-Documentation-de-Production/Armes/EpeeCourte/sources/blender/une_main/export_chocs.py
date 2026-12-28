import json,sys
from chocs8 import BLOQUE,PARE
def n(x): s=('%.2f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
t=lambda d:'{'+','.join('%s=%s'%(k,n(v)) for k,v in d.items() if n(v)!='0')+'}'
O=json.load(open('/tmp/tous10.json')); L=["-- Épée courte : l'attaquant quand son coup est arrêté (chocs8.py). Écarts ajoutés à la pose du choc, puis deux détours du bras (b1, b2 ; r1, r2 quand la garde n'est pas tenue). Voir EpeeCourteCle.choc.","return {"]
for q,S in(('BLOQUE',BLOQUE),('PARE',PARE)):
    L.append('%s={dur=%s,rec=%s,t={%s},'%(q,n(S['dur']),'%.3f'%S['rec'],','.join('%.3g'%x for x in S['t'])))
    for d in('DROITE','GAUCHE','HAUT'): b,r=O['%s_%s_b'%(q,d)],O['%s_%s_r'%(q,d)]; L.append(' %s={%s,b1=%s,b2=%s,r1=%s,r2=%s},'%(d,','.join(t(x) for x in S[d]),t(b[0]),t(b[1]),t(r[0]),t(r[1])))
    L.append('},')
open(sys.argv[1],'w').write('\n'.join(L+['}'])+'\n')
