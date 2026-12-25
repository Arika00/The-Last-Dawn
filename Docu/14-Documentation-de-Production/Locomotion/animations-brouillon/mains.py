# distance entre la main et le torse (surface à surface, studs) : devant, sur un cycle
import json,numpy as np
from rig import *
def dist(P,s):
    p,R=P["UT"]; h=np.array(SIZE["UT"])/2; q=corners(s+"H",P).mean(0); l=R.T@(q-p); return max(0,-l[2]-h[2]-.19), abs(l[0])
for nom in("clips4_v3.json","clips4.json"):
    d=json.load(open(nom))
    for c in("course","sprint","departCourse"):
        r=[]
        for f in d[c]["f"]:
            P=fk({j:(np.array(f[k]).reshape(3,3),V(*f[-1]) if j=="Root" else V(0,0,0)) for k,j in enumerate(ORDER)}); r+=[dist(P,s) for s in "RL"]
        r=np.array(r); k=r[:,0].argmax(); print(nom,c,"avance max main %.2f, écart latéral à ce moment %.2f, avance moyenne %.2f"%(r[k,0],r[k,1],r[:,0].mean()))
