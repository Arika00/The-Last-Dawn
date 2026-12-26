# Ajouts à EpeeCourteCourbes / EpeeCourteRelatifs : tenue de repos, attaque en course, coup vers l'arrière, feinte, estoc.
import course, gestes
from gestes import *
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
import course
from course import G,TN,R
orig=Clip.__init__; rec={}
def init(s,nom,dur,g0,g1=None,r0=.16,r1=.30,fps=60,**p): rec[nom]=(dur,g0,r0,r1,p); orig(s,nom,dur,g0,g1,r0,r1,fps,**p)
Clip.__init__=init
print('REPOS={'+','.join('%s=%s'%(a,n(b)) for a,b in lire_garde(TN['repos']).items() if n(b)!='0')+'},')
for f in(course.saut,course.dos,gestes.estoc): f()
for nom,(dur,g0,r0,r1,p) in rec.items():
    L=[]
    for k,c in p.items():
        c=list(c)
        if c[0]==(0,None): c=c[1:]
        if c[-1]==(dur,None): c=c[:-1]
        L.append('%s={%s}'%(k,','.join(n(t)+','+('g' if v is None else n(v)) for t,v in c)))
    print('%s={dur=%s,g0="%s",r0=%s,r1=%s,%s},'%(nom,n(dur),g0,n(r0),n(r1),','.join(L)))
r=R['Feinte']; print('Feinte={dur=%s,%s},'%(n(r.dur),','.join('%s={%s}'%(a,','.join(n(t)+','+n(v) for t,v in c)) for a,c in r.p.items())))
from ea_poses import JN
def q(o): return ';'.join(','.join('%.2f'%x for x in e) for e in o)
import math
def eu(m):
    x=math.asin(max(-1,min(1,-m[1][2]))); return [deg(x),deg(math.atan2(m[0][2],m[2][2])),deg(math.atan2(m[1][0],m[1][1]))]
o=TN['repos']; print('poses.REPOS={'+','.join('%s={%s}'%(j,','.join(n(v) for v in eu(o[j])+([100*o[j].translation[i] for i in range(3)] if o[j].translation.length>1e-4 else []))) for j in JN)+'}')
print('passage={'+','.join('%s={%s}'%(k,','.join('%s={%s}'%(j,','.join(n(v) for v in eu(TN[k][j]))) for j in('RS','RE','RW'))) for k in('marche','prete'))+'}')
