
import sys,importlib,bpy,math
sys.path.insert(0,r"D:\1- ROBLOX PROJECT\HUD\Symboles_Classes")
import symboles_lib as L; importlib.reload(L)
def tout():
    for o in [x for x in bpy.data.objects if x.type=='MESH']: bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes):
        if m.users==0: bpy.data.meshes.remove(m)
    from mathutils import Matrix,Vector
    for i,(nom,f) in enumerate(L.LISTE):
        r=f(); g=[L.joindre(k,v) for k,v in r.items()] if isinstance(r,dict) else [L.joindre(nom,r)]
        ref=g[:2] if len(g)>1 else g
        co=[v.co for o in ref for v in o.data.vertices]
        mn=[min(c[a] for c in co) for a in range(3)]; mx=[max(c[a] for c in co) for a in range(3)]
        k=2/max(mx[0]-mn[0],mx[2]-mn[2]); ce=Vector([(mn[a]+mx[a])/2 for a in range(3)])
        if len(g)>1: ce=Vector((0,0,0))
        for o in g:
            o.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-ce)); o.location=((i%6)*2.6-6.5+(1.3 if i>5 else 0),0,1.4 if i<6 else -1.4)
            o["symbole"]=nom
            print(o.name,len(o.data.polygons),sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in o.dimensions])
