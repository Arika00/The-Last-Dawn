from cc import *
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
def geste(nom,c,g0):
    L=[]
    for k in PISTES:
        q=c.p[k]; g=c.g0[k]
        if k!='ro' and all(abs(v-g)<1e-9 for _,v in q): continue
        L.append('%s={%s}'%(k,','.join(n(t)+','+('g' if k!='ro' and abs(v-g)<1e-9 else n(v)) for t,v in q if not(k!='ro' and (t==0 or t==c.dur) and abs(v-g)<1e-9))))
    return '%s={dur=%s,g0="%s",%s},'%(nom,n(c.dur),g0,','.join(L))
