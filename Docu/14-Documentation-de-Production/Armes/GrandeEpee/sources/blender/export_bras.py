import sys; sys.argv=['x']
from bras import *; from compact import f, d0
eg=('psi','th','ro','px','py','pz'); out=[]
for n in CL:
    d=resous(n,w=.04 if n in ('DG','HG','HH','HD') else .012); c=d['c']; L=[]
    for k,p in c.p.items():
        if k in('da','db','ga','gb','gy','gd','er','el'): continue
        nd_=2 if k in('bx','by','bz','px','py','pz','rx','ry','rz','lx','ly','lz') else 0
        if all(abs(v-p[0][1])<1e-6 for _,v in p):
            if abs(p[0][1]-d0.get(k,0))<6e-3 and k not in eg: continue
            L.append('%s={0,%s}'%(k,f(p[0][1],nd_))); continue
        L.append('%s={%s}'%(k,','.join(f(t,2)+','+f(v,nd_) for t,v in p)))
    for s,a,b in (('R','da','db'),('L','ga','gb')):
        for j,k in enumerate((a,b)):
            v=[(i/10,d['off'][s][i*5][j]) for i in range(11)]
            if max(abs(x) for _,x in v)<.6: continue
            L.append('%s={%s}'%(k,','.join(f(t,2)+','+f(x,0) for t,x in v)))
    out.append('%s={dur=1,%s%s}'%(n,'demi=true,' if d['demi'] else '',','.join(L)))
open('L_passages.lua','w').write('-- Passages directs entre deux coups (passages.py + bras.py, Blender) : t = 0..1. D droite, G gauche, H haut. Ne pas modifier à la main.\n-- demi : l\'épée arrive retournée d\'un demi-tour (symétrique, invisible) pour que les mains ne tournent pas sur la fusée.\nreturn {\n'+',\n'.join(out)+'\n}\n')
