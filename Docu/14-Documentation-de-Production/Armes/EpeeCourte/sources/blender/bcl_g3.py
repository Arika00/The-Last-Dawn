import subprocess,json,os
best=None
for g in(5,11,23,42):
    subprocess.run(['python3','bcl_coups.py','2600','GAUCHE'],env={**os.environ,'GRAINE':str(g),'MARGE':'.10'},capture_output=True)
    o=subprocess.run(['python3','-c','from bcl_liens import *\nt=0\nfor p in(("DROITE","GAUCHE"),("GAUCHE","GAUCHE"),("HAUT","GAUCHE"),("REPOS","GAUCHE"),("GAUCHE","ESTOC")):\n    r=travail(p); t+=r[3]; print(p,r[3],r[5])\nprint("T",t)'],capture_output=True,text=True).stdout
    t=float(o.strip().split()[-1]); print(g,o,flush=True)
    if best is None or t<best: best=t; os.system('cp bcl_coups.json bbest.json')
os.system('cp bbest.json bcl_coups.json')
