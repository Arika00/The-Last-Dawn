import json,numpy as np
from rig import *
import depart3
from depart3 import *
from foulee3 import make3
A="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
def vals(fr):
    v=[]
    for i,j in enumerate(ORDER): v+=list(euler(np.array(fr[i]).reshape(3,3)))
    return v+[p*100 for p in fr[15]]
S,da,_=course3(34)
C={"course":pack(make3("course",24)[0]),"sprint":pack(make3("sprint",24)[0]),"depart":pack(S)}
json.dump(dict(C,dist=da),open("jeu.json","w"))
AB=(16,17,25,26); t="local TXT = {\n"
for n,F in C.items():
    t+=n+" = [[\n"
    for f in F:
        r=vals(f); s="";c=0
        for i in range(48):
            if i in AB: assert abs(r[i])<.1; continue
            q=int(round(r[i]*2048/180)) if i<45 else int(round(r[i]*10.24)); q=max(-2048,min(2047,q))+2048; s+=A[q>>6]+A[q&63]; c=(c*31+q)%997
        t+=s+":%d\n"%c
    t+="]],\n"
t+="}\n"
src=open("/tmp/c.lua").read().split("\n")
H='''-- Last Dawn | Phase 3 (V10.4) : départ, course et sprint refaits sur la foulée mesurée dans la vidéo de référence.
-- Fait dans Blender : Perso/Anim_Locomotion/Course_Video_V4.blend. Le freinage reste celui de CourseV1.
-- Une ligne = une image : 44 canaux sur 12 bits (deux caractères), puis une somme de contrôle.
-- Course et sprint : cycle entier (0 = pose du pied droit), gauche et droite légèrement différentes.
'''
s="\n".join(src[3:6])+"\n"
fin="\n".join(src[79:124]); fin=fin.replace("[CourseV1]","[CourseV2]")
i=fin.index('	if nom == "course"'); fin=fin[:i]+'	C[nom] = { f = a, n = #a, c = {} }\n	if nom == "depart" then C.departM = { f = b, n = #b, c = {} } end\nend\n'
fin+='''C.course.c.stride, C.sprint.c.stride = 9.6, 10.0
-- départ : distance parcourue (studs) à chaque image ; le pied droit se pose à 10,6 studs (phase 0 de la course)
C.depart.c.dist = { %s }
C.depart.c.contact = 10.6
return C
'''%", ".join("%g"%round(x,3) for x in da)
open("CourseV2.lua","w").write(H+s+t+fin); print(len(H+s+t+fin))
