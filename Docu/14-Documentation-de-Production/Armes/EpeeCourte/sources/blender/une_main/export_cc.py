import cc, sys, json
from cc import *
orig=Clip.__init__; rec={}
def init(s,nom,dur,g0,g1=None,coupe=None,lam=2.0e-6,**p): orig(s,nom,dur,g0,g1,coupe,lam,**p); rec[nom]=(s,p)
Clip.__init__=init
import gestes_cc as ge, rel_cc as rl, axes_cc as ax
for f in(ge.droite,ge.gauche,ge.haut,ge.milieu,ge.technique,ge.imparable,ge.saut,ge.dos): f()
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
def tab(v): return '{'+','.join('%s=%s'%(k,n(x)) for k,x in v.items() if n(x)!='0')+'}'
O=["-- Épée courte façon Centurion : courbes des gestes dessinés dans Blender (coups_cc.py, gestes_cc.py, pass_cc.py). Temps en s, valeur ; g = valeur de la garde. Exporté par export_cc.py, ne pas modifier à la main.","local g = 1e9","return { gardes = {"]
for k in('DROITE','GAUCHE','HAUT','REPOS','VD','VH'): O.append(k+'='+tab(G[k])+',')
M=dict(rx=.32,lx=-.32)
O.append('}, tenues = {'); O.append('marche='+tab(garde(**M,px=1.14,py=-.56,pz=-.38,th=20,psi=-4,cr=0,gx=-.88,gy=-.22,gz=-.42,cl=-.6,ci=.5))+','); O.append('prete='+tab(garde(**M,px=1.12,py=-.34,pz=-.62,th=38,psi=-2,cr=.1,gx=-.72,gy=.74,gz=-.98,cl=-.9,ci=.4))+',')
O.append('}, clips = {')
for nom,(c,p) in rec.items():
    g0=[k for k,v in G.items() if v is c.g0][0]; L=[]
    for k in PISTES:
        if k=='ro' and 'ro' not in p: q=c.p['ro']; L.append('ro={%s}'%','.join(n(t)+','+n(v) for t,v in q)); continue
        if k in p: L.append('%s={%s}'%(k,','.join(n(t)+','+('g' if v is None else n(v)) for t,v in p[k] if not(t==0 and v is None) and not(t==c.dur and v is None))))
    O.append('%s={dur=%s,g0="%s",%s},'%(nom,n(c.dur),g0,','.join(L)))
O.append('}, bosses = {')
for (a,b),v in json.load(open('bosses.json')):
    if v: O.append('%s_%s=%s,'%(a,b,tab(v)))
O.append('}, bossesAxes = {')
for (a,b),v in json.load(open('axes10.json')): O.append('%s_%s=%s,'%(a,b,tab(v)))
for (a,b),v in json.load(open('rendu10.json')): O.append('RENDU_%s_%s=%s,'%(a,b,tab({k:x for k,x in v.items() if abs(x)>=.002})))
O.append('}, '+open('/home/claude/ep2/degaine.txt').read()+' }')
D=sys.argv[1]; open(D+'/EpeeCourteCourbes.lua','w').write('\n'.join(O)+'\n')
R=["-- Épée courte façon Centurion : gestes relatifs à la garde tenue (esquives, F, défense), écarts ajoutés à la garde. Exporté par export_cc.py (rel_cc.py).","return {"]
for k,r in rl.R.items(): R.append('%s={dur=%s,%s},'%(k,n(r.dur),','.join('%s={%s}'%(a,','.join(n(t)+','+n(v) for t,v in c)) for a,c in r.p.items())))
open(D+'/EpeeCourteRelatifs.lua','w').write('\n'.join(R+['}'])+'\n')
# valeurs de contrôle pour comparer le calcul du jeu à celui de Blender
def q(o): return ' '.join('%.3f'%o[j][i][k] for j in('RS','RE','RW','LE','RK','LA','Root') for i,k in((0,1),(1,2),(2,0)))
for nom,t in(('DROITE',.44),('ESTOC',.48),('SAUT',.6),('DOS',.3)): print(nom,t,q(rec[nom][0].pose(t)))
print('Pied',.385,q(rl.R['Pied'].pose(.385,'GAUCHE')))

