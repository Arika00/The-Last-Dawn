import bpy, numpy as np, math, os
from mathutils import Matrix, Vector
from ge_lib import BOX, fk
C = Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # Roblox (y haut, -z avant) -> Blender (z haut, y avant)
def init():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 6; sc.cycles.use_denoising = False; sc.cycles.device='CPU'; sc.render.threads_mode='AUTO'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.34,.36,.4,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
    l = bpy.data.lights.new('s','SUN'); l.energy=3; ob=bpy.data.objects.new('s',l); ob.rotation_euler=(math.radians(50),0,math.radians(35)); sc.collection.objects.link(ob)
    return sc
def mat(n, c):
    m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(*c,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.8; return m
def boite(sc, n, dim, M, m, dec=(0,0,0)):
    v=[(x*dim[0]/2+dec[0],y*dim[1]/2+dec[1],z*dim[2]/2+dec[2]) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m)
    o=bpy.data.objects.new(n,me); o.matrix_world=M; sc.collection.objects.link(o)
def planche(poses, out, vues=('dos','profil','face'), pas=5.2, px=150, rac=None):
    sc=init(); peau=mat('p',(.62,.47,.34)); g=mat('g',(.45,.3,.22)); noir=mat('n',(.03,.03,.04)); fer=mat('f',(.75,.78,.82)); cuir=mat('c',(.12,.06,.03)); sol=mat('s',(.2,.2,.22))
    lac=dict(dos=0,profil=90,face=180); H=7.6
    for r,v in enumerate(vues):
        for i,o in enumerate(poses):
            B=C@Matrix.Translation(((i)*pas,(len(vues)-1-r)*H,0))@Matrix.Rotation(math.radians(lac[v]),4,'Y')
            P=fk(o)
            for k,d in BOX.items(): boite(sc,k,d,B@P[k],noir if k=='LT' else (g if k in('LUA','LLA','LH','LUL','LLL','LF') else peau))
            E=B@P['epee']; boite(sc,'lame',(.07,3.66,.28),E,fer,(0,2.52,0)); boite(sc,'garde',(.15,.16,1.38),E,noir,(0,.6,0)); boite(sc,'fusee',(.13,1.5,.11),E,cuir,(0,-.2,0)); boite(sc,'pom',(.28,.25,.14),E,noir,(0,-1.05,0))
            boite(sc,'sol',(3.4,.04,3.4),B@Matrix.Translation((0,-3.03,0)),sol)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; W=pas*len(poses); HH=H*len(vues); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
    cam.ortho_scale=max(W,HH); co.location=((len(poses)-1)*pas/2,-60,(len(vues)-1)*H/2+.35); co.rotation_euler=(math.radians(90),0,0)
    k=px*len(poses)/W; sc.render.resolution_x=int(W*k); sc.render.resolution_y=int(HH*k); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
