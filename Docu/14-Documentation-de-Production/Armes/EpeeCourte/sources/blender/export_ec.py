from gestes import *
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
import inspect
def brut(c,src):
    pass
orig=Clip.__init__
rec={}
def init(s,nom,dur,g0,g1=None,r0=.16,r1=.30,fps=60,**p): rec[nom]=(dur,g0,r0,r1,p); orig(s,nom,dur,g0,g1,r0,r1,fps,**p)
Clip.__init__=init
for f in(droite,gauche,haut,imparable,technique,estoc): f()
for k in G: print(k[6:]+'={'+','.join('%s=%s'%(a,n(b)) for a,b in lire_garde(G[k]).items() if n(b)!='0')+'},')
for nom,(dur,g0,r0,r1,p) in rec.items():
    L=[]
    for k,c in p.items():
        c=list(c)
        if c[0]==(0,None): c=c[1:]
        if c[-1]==(dur,None): c=c[:-1]
        L.append('%s={%s}'%(k,','.join(n(t)+','+('g' if v is None else n(v)) for t,v in c)))
    print('%s={dur=%s,g0="%s",r0=%s,r1=%s,%s},'%(nom,n(dur),g0,n(r0),n(r1),','.join(L)))
