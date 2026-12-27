import re
src=open('revue_cent.py').read().split("for n in('DROITE','GAUCHE','HAUT'): c=coup(n)")[0]; exec(src)
import trans8 as TR
for n in('ESTOC','E','IMPARABLE'):
    c=TR.L[n]; st(n,c.v,c.dur)
import course7
cy=course7.cycle(12,-12.5,-.12)
f=cy if callable(cy) else cy[0]
P=[fkea(pose(f(i/24))) for i in range(24)]
import numpy as np
r=[math.degrees(math.atan2(p['UT'].col[1].x,p['UT'].col[1].y)) for p in P]; l=[math.degrees(math.atan2(-p['UT'].col[1].z,p['UT'].col[1].y)) for p in P]; y=[yaw(p['UT']) for p in P]; ax=[p['epee'].col[1].xyz for p in P]
print('course: roulis %.0f..%.0f penche %.0f..%.0f torsion %.0f..%.0f tete %.2f lame elevation %.0f..%.0f'%(min(r),max(r),min(l),max(l),min(y),max(y),np.ptp([p['Head'].translation.y for p in P]),min(math.degrees(math.asin(a.y)) for a in ax),max(math.degrees(math.asin(a.y)) for a in ax)))
sc,obs,co=scene(); sc.cycles.samples=8; sc.render.resolution_x=sc.render.resolution_y=300
S=Image.new('RGB',(2400,300)); 
for i in range(8): img(sc,obs,co,P[i*3],'derriere','/tmp/rd.jpg'); S.paste(Image.open('/tmp/rd.jpg').convert('RGB'),(i*300,0))
S.save('/tmp/revue_course.jpg',quality=88)
