import bcl
from bcl_coups import *
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
L=lambda v:'{'+','.join(n(x) for x in v)+'}'
J=lambda f:json.load(open(f))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): 
    pass
CO=dict(course=[[-1.176,0.567,-0.406,22.37,20.152,0.111],[0.024,0.065,-0.129,-3.48,3.97,0.206],[0.004,-0.01,-0.006,-2.827,-0.78,0.058]],sprint=[[-1.153,0.563,-0.411,9.201,11.552,0.5],[0.019,0.068,-0.129,-1.283,8.321,0.317],[0.003,0.014,-0.012,1.51,2.227,-0.36]])
GB=J('bcl_gardes.json'); A=J('bcl_coups.json'); O=["-- Épée + bouclier : bras gauche qui porte le bouclier (bcl.py, bcl_coups.py, bcl_liens.py, bcl_axes.py). Valeurs : poignet x, y, z par rapport au bassin, bascule du coude, pronation, inclinaison du poignet.","-- Exporté par bcl_export.py, ne pas modifier à la main.","local g = 1e9","return { gardes = {"]
for k in('DROITE','GAUCHE','HAUT','REPOS'): O.append('%s=%s,'%(k,L(GB[k])))
O.append('}, tenues = {'); O+=['%s=%s,'%(k,L(GB[k])) for k in('marche','prete')]
O.append('}, course = {'+','.join(L(x) for x in CO['course'])+'}, sprint = {'+','.join(L(x) for x in CO['sprint'])+'}, clips = {')
for k,(T,K) in A.items(): O.append('%s={%s},'%(k,','.join(L([t]+list(q)) for t,q in zip(T,K))))
O.append('}, bosses = {'); O+=['%s=%s,'%(k,L(v)) for k,v in J('bcl_bosses.json').items()]
O.append('}, bossesAxes = {'); O+=['%s=%s,'%(k,L(v)) for k,v in J('bcl_axes.json').items()]
O.append('}, reactions = {'); O+=['%s=%s,'%(k,L(v)) for k,v in J('bcl_react.json').items()]
O.append('}, gestes = {')   # coup de bouclier : le corps
from export_cc_fn import geste
for g in('DROITE','GAUCHE','HAUT'): O.append(geste('BASH_'+g,bash(g),g))
O.append('} }'); s='\n'.join(O)+'\n'; open(sys.argv[1],'w').write(s); print(len(s.encode()))
