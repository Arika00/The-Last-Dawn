from relatifs import *
def n(x):
    s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
for k,r in R.items():
    if k in ('EsqAvantDroite','EsqAvantGauche','ReculDroite','ReculGauche'): continue
    print('%s={dur=%s,%s},'%(k,n(r.dur),','.join('%s={%s}'%(a,','.join(n(t)+','+n(v) for t,v in c)) for a,c in r.p.items())))
