import bcl
from bcl_coups import *
def n(x): s=('%.3f'%x).rstrip('0').rstrip('.'); s=s.replace('-0.','-.'); s=s[1:] if s.startswith('0.') else s; return '0' if s in('','-0','-') else s
L=lambda v:'{'+','.join(n(x) for x in v)+'}'
J=lambda f:json.load(open(f))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): 
    pass
CO=dict(course=[[-1.173,0.553,-0.381,21.434,20.875,0.047],[0.019,0.069,-0.128,-5.959,3.885,0.26],[-0.005,-0.003,-0.018,4.62,3.825,0.037]],sprint=[[-1.171,0.551,-0.399,19.804,15.531,0.15],[0.027,0.066,-0.126,-7.845,3.753,-0.192],[0.006,0.018,-0.01,-0.136,0.033,0.006]])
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
