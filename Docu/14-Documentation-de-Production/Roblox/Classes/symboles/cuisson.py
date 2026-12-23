
import bpy,os,math,time
D=r"D:\1- ROBLOX PROJECT\HUD\Symboles_Classes"; T=os.path.join(D,"Textures"); os.makedirs(T,exist_ok=True)
def uv(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    if not o.data.uv_layers: o.data.uv_layers.new(name="UVMap")
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.004,area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT')
def cuire(o,taille=1024,ech=12):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=ech
    sc.render.bake.margin=6
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    # les autres objets ne doivent pas faire d'ombre (AO)
    r={}
    for suf,em,cs in (("BC","E_COL","sRGB"),("ORM","E_ORM","Non-Color")):
        n=o.name+"_"+suf; im=bpy.data.images.get(n) or bpy.data.images.new(n,taille,taille,alpha=False)
        im.colorspace_settings.name=cs
        for m in {x.material for x in o.material_slots}:
            t=m.node_tree; q=t.nodes.get("CIBLE") or t.nodes.new("ShaderNodeTexImage"); q.name="CIBLE"; q.image=im
            t.nodes.active=q; q.select=True; t.links.new(t.nodes[em].outputs[0],t.nodes["SORTIE"].inputs[0])
        bpy.ops.object.bake(type='EMIT')
        for m in {x.material for x in o.material_slots}:
            t=m.node_tree; t.links.new(t.nodes["PBR"].outputs[0],t.nodes["SORTIE"].inputs[0])
        im.filepath_raw=os.path.join(T,n+".png"); im.file_format='PNG'; im.save(); r[suf]=im
    return r
