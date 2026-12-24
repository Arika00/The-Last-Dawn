import bpy,json,sys,os
from mathutils import Quaternion,Vector
src,dem,dst=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.open_mainfile(filepath=src); d=json.load(open(dem))
ref=bpy.data.scenes["Locomotion_Phase3"]; sc=bpy.data.scenes.new("Course_Video")
sc.render.engine=ref.render.engine; sc.world=ref.world; a,b=sc.display.shading,ref.display.shading
a.light=b.light; a.color_type=b.color_type; a.show_shadows=True; a.show_cavity=True
sc.render.fps=60; sc.frame_end=len(d["k"])-1; sc.frame_start=0; sc.render.resolution_x=1280; sc.render.resolution_y=720
eyes=list(bpy.data.objects["Head"].children)
for k,part in enumerate(d["parts"]):
    s=bpy.data.objects[part]; o=bpy.data.objects.new("Course_"+part,s.data); sc.collection.objects.link(o)
    for m in s.modifiers:
        if m.type=="BEVEL": q=o.modifiers.new(m.name,"BEVEL"); q.width=m.width; q.segments=m.segments
    o.rotation_mode="QUATERNION"; prev=None
    if part=="Head":
        for e in eyes: c=e.copy(); c.animation_data_clear(); sc.collection.objects.link(c); c.parent=o; c.matrix_parent_inverse=e.matrix_parent_inverse.copy()
    for f,row in enumerate(d["k"]):
        v=row[k*7:k*7+7]; q=Quaternion(v[3:])
        if prev and prev.dot(q)<0: q.negate()
        prev=q; o.location=v[:3]; o.rotation_quaternion=q; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_quaternion",frame=f)
sc.collection.objects.link(bpy.data.objects["Loco_Sol"])
def cam(n,off,look,lens):
    c=bpy.data.cameras.new(n); c.lens=lens; o=bpy.data.objects.new(n,c); sc.collection.objects.link(o)
    o.rotation_mode="QUATERNION"; o.rotation_quaternion=(Vector(look)-Vector(off)).to_track_quat("-Z","Y")
    for f,z in enumerate(d["z"]): o.location=(off[0],off[1]+z,off[2]); o.keyframe_insert("location",frame=f)
    return o
sc.camera=cam("Course_Cam_Dos",(1.4,-10,2.2),(0,0,-.7),48); cam("Course_Cam_Cote",(13,0,-.6),(0,0,-.9),50)
for n,f in d["marks"]: sc.timeline_markers.new(n,frame=f)
for w in bpy.context.window_manager.windows:
    w.scene=sc
    for ar in w.screen.areas:
        if ar.type=="VIEW_3D": ar.spaces.active.region_3d.view_perspective="CAMERA"
bpy.ops.wm.save_as_mainfile(filepath=dst); print("OK_FICHIER",len(sc.objects),sc.frame_end)
