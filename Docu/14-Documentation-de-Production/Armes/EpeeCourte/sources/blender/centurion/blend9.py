# fichier Blender à ouvrir : les trois coups et la course, images clés sur chaque pièce, trois caméras, repères sur la ligne de temps (60 images/s)
from film8 import *
sc,obs,co=scene(); fps=60; sc.render.fps=fps; m0=1; reps=[]
for o in obs.values(): o.rotation_mode='QUATERNION'
def cle(P,f,A=None,sol=0):
    for w,(X,M) in enumerate(((P,Matrix.Identity(4)),(A,T(0,0,-5.9)@Ry(math.pi)))):
        for k in list(BOX)+['lame','garde','pom']:
            o=obs[w,k]
            if X is None:
                if o.location.z>-50 or f==1: o.location=(0,0,-100); o.keyframe_insert('location',frame=f)
                continue
            Mw=CB@M@(X['epee'] if k in('lame','garde','pom') else X[k]); l,q,s=Mw.decompose(); p=o.get('q'); q=-q if p and sum(a*b for a,b in zip(p,q))<0 else q; o['q']=list(q); o.location=l; o.rotation_quaternion=q; o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    obs['sol'].matrix_world=CB@T(0,-3.02,sol); obs['sol'].keyframe_insert('location',frame=f)
f=1; A=fkea(pose(G['HAUT'])); NOMS=dict(DROITE='Droite',GAUCHE='Gauche (revers)',HAUT='Haut (abattage)')
for n in CLES:
    c=coup(n); sc.timeline_markers.new(NOMS[n],frame=f)
    for i in range(55): cle(fkea(c.pose(i/60)),f+i,A)
    f+=75
sc.timeline_markers.new('Enchainement',frame=f); d_,f_=enchaine(('DROITE','GAUCHE','HAUT'))
for i in range(int(d_*60)+1): cle(fkea(pose(f_(i/60))),f+i,A)
f+=int(d_*60)+22
for n in('DROITE','GAUCHE','HAUT'):
    sc.timeline_markers.new('Garde '+n.lower(),frame=f)
    for i in(0,39): cle(fkea(pose(G[n])),f+i,A)
    f+=40
sc.timeline_markers.new('Course',frame=f)
for i in range(160): cle(fkea(pose(course(i/40%1))),f+i,None,(i/40*12))
sc.frame_end=f+160; sc.frame_start=1; f=1; cle(fkea(coup('DROITE').pose(0)),1,A)
bpy.data.objects.remove(co)
for n,(e,c,fv) in dict(Face=VUES['face'],Profil=VUES['profil'],Joueur=VUES['joueur'],Derriere=VUES['derriere']).items():
    d=bpy.data.cameras.new(n); d.sensor_fit='VERTICAL'; o=bpy.data.objects.new('Camera_'+n,d); sc.collection.objects.link(o)
    if c is None: o.matrix_world=CB@T(*e)@Rx(math.radians(-11)); d.angle=math.radians(fv)
    else: regarde(o,e,c,fv)
    if n=='Joueur': sc.camera=o
sc.render.resolution_x,sc.render.resolution_y=1280,720
for sr in [x for x in bpy.data.screens]: pass
bpy.ops.wm.save_as_mainfile(filepath='/tmp/f9/epee_centurion.blend',compress=True); print('ok',sc.frame_end)
