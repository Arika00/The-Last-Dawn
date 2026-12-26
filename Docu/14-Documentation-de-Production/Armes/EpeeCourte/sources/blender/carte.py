from coups_cc import *; from prise import pli_v
c=milieu()
for t in(.08,.14,.2,.3,.37,.41,.44,.47,.56,.65,.75,.85):
    v=c.v(t); print(t,'ro',round(v['ro']))
    for pr in(20,40,60,75): print('   pr',pr,' '.join('%d:%d'%(r,pli_v(v,r,pr)) for r in range(-180,180,30)))
