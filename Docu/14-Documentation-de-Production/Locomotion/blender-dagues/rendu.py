import bpy,sys,math,numpy as np
sys.path.insert(0,'.'); import dag
from mathutils import Matrix
CV=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
def scene(poses):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    def mat(n,c): m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.8; return m
    peau,noir,fer,rouge=mat('peau',(.62,.42,.25)),mat('noir',(.05,.05,.06)),mat('fer',(.25,.28,.32)),mat('rouge',(.5,.05,.04))
    obs={}
    def box(n,s,m,par=None,loc=(0,0,0)):
        bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=n; o.data.transform(CV@Matrix.Translation(loc)@Matrix.Diagonal((*s,1))); o.data.materials.append(m); 
        if par: o.parent=par
        return o
    for n,s in dag.SZ.items(): obs[n]=box(n,s,noir if n=='LowerTorso' else peau)
    for S in('Right','Left'):
        box(S+'Lame',(.05,.15,.86) if 0 else (.15,.05,.86),fer,obs[S+'Hand'],(0,0,.665)); box(S+'Garde',(.3,.1,.47),rouge,obs[S+'Hand'],(0,0,.02))
    box('Yeux',(.5,.08,.02),noir,obs['Head'],(0,.05,-.42))
    def key(f,po):
        P=dag.fk(po)
        for n,o in obs.items():
            o.matrix_world=CV@Matrix(P[n].tolist())@CV.inverted(); o.rotation_mode='QUATERNION'; o.matrix_world=CV@Matrix(P[n].tolist())@CV.inverted()
            o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f)
    for i,p in enumerate(poses+[poses[0]]): key(i+1,p)
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-3)); bpy.context.object.data.materials.append(mat('sol',(.2,.22,.24)))
    l=bpy.data.lights.new('s','SUN'); l.energy=3; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.8,.2,.6); sc.collection.objects.link(lo)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.52,.6,1)
    c=bpy.data.cameras.new('c'); c.lens=50; co=bpy.data.objects.new('c',c); sc.collection.objects.link(co); sc.camera=co
    sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.cycles.use_denoising=False; sc.render.resolution_x=330; sc.render.resolution_y=400; sc.frame_end=32
    return sc,co
def planche(poses,nom,imgs=(0,5,10,16,21,26),vues=(('face',(0,10,.6)),('3q',(-7,7.5,1.5)),('cote',(10.5,0,.8)),('dos',(4,-9,3)))):
    from PIL import Image
    sc,co=scene(poses); S=Image.new('RGB',(330*len(imgs),400*len(vues)))
    for r,(n,p) in enumerate(vues):
        co.location=(p[0],p[1],p[2]-.2); from mathutils import Vector
        co.rotation_euler=(Vector((0,.5 if 0 else 0,-.5))-co.location).to_track_quat('-Z','Y').to_euler()
        for k,i in enumerate(imgs):
            sc.frame_set(i+1); sc.render.filepath='/tmp/r.png'; bpy.ops.render.render(write_still=True); S.paste(Image.open('/tmp/r.png').convert('RGB'),(330*k,400*r))
    S.save(nom+'.png'); bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blend/'+nom+'.blend')
if __name__=='__main__': planche(dag.construire()[0],sys.argv[1] if len(sys.argv)>1 else 'p1')
