# planche de controle : rend des images de face, de profil et de dos et les assemble (une ligne par vue)
import bpy, numpy as np, os
from mathutils import Vector
VUES = {"profil": Vector((9, 0, 0.4)), "face": Vector((0, -9, 0.4)), "dos": Vector((0, 9, 0.4)), "trois_quart": Vector((6.4, -6.4, 1.2))}
def planche(frames, out, vues=("face", "profil", "dos"), W=260, H=300, cible=Vector((0, -0.4, 1.0)), zoom=55):
    sc = bpy.context.scene
    cam = bpy.data.objects.get("CamPlanche") or bpy.data.objects.new("CamPlanche", bpy.data.cameras.new("CamPlanche"))
    if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
    cam.data.lens = zoom; sc.camera = cam
    sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.resolution_x = W; sc.render.resolution_y = H; sc.render.resolution_percentage = 100
    sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'
    tmp = os.path.join(os.path.dirname(out), "_tmp"); os.makedirs(tmp, exist_ok=True)
    rows = []
    for v in vues:
        tiles = []
        for f in frames:
            sc.frame_set(f); cam.location = cible + VUES[v]
            cam.rotation_euler = (cible - cam.location).to_track_quat('-Z', 'Y').to_euler()
            p = os.path.join(tmp, "%s_%04d.png" % (v, f)); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
            im = bpy.data.images.load(p, check_existing=False); a = np.array(im.pixels[:]).reshape(H, W, 4); bpy.data.images.remove(im)
            a[:, :2] = (0.1, 0.1, 0.1, 1); tiles.append(a)
        rows.append(np.concatenate(tiles, axis=1))
    P = np.concatenate(rows[::-1], axis=0)
    img = bpy.data.images.new("pl", P.shape[1], P.shape[0]); img.pixels = P.ravel(); img.filepath_raw = out; img.file_format = 'PNG'; img.save()
    bpy.data.images.remove(img)
