# export compact : on retire les courbes constantes égales à la garde haute (GrandeEpeeCle.defaut les remet)
import sys; sys.argv=['x']
import passages, charge, demi_epee, math
from ge_clip import defaut
d0=defaut(0); eg=dict(psi=15.945,th=29.288,ro=113.175,px=.244,py=.393,pz=-1.356)
def f(x,n): 
    s=('%.*f'%(n,x)).rstrip('0').rstrip('.') if n else '%d'%round(x)
    s=s.replace('0.','.',1) if s.startswith('0.') else s.replace('-0.','-.',1) if s.startswith('-0.') else s
    return '0' if s in('-0','','-') else s
def lua(c):
    L=[]
    for k,p in c.p.items():
        n=2 if k in('bx','by','bz','px','py','pz','rx','ry','rz','lx','ly','lz','gy','gd','er','el') else 0
        if all(abs(v-p[0][1])<1e-6 for _,v in p):
            if abs(p[0][1]-d0.get(k,0))<6e-3 and k not in eg: continue
            L.append('%s={0,%s}'%(k,f(p[0][1],n))); continue
        q=[p[0]]+[b for a,b,e in zip(p,p[1:],p[2:]) if not (abs(a[1]-b[1])<1e-6 and abs(b[1]-e[1])<1e-6)]+[p[-1]]
        L.append('%s={%s}'%(k,','.join(f(t,2)+','+f(v,n) for t,v in q)))
    return '{dur=%s,n=%d,%s}'%(f(c.dur,2),c.N,','.join(L))
open('L_passages.lua','w').write('-- Passages directs entre deux coups (passages.py, Blender) : t = 0..1. D droite, G gauche, H haut. Ne pas modifier à la main.\nreturn {\n'+',\n'.join(n+'='+lua(passages.clip(n)) for n in passages.CL)+'\n}\n')
open('L_charge.lua','w').write('-- Deux clics : charge d\'épaule, lame traînée, puis grande taille horizontale (charge.py, Blender). Ne pas modifier à la main.\nreturn '+lua(charge.clip())+'\n')
open('L_demi.lua','w').write('-- E : demi-épée, poussée en barre puis grande taille (demi_epee.py, Blender). Ne pas modifier à la main.\nreturn '+lua(demi_epee.clip())+'\n')
