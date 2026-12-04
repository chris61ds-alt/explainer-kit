"""No. 190 hook in real 3D (Blender bpy, Cycles CPU + denoise): a night city seen from a slowly descending camera;
the lights go out block by block in a sweep (the blackout front). Renders PNG frames 540x960 → hook3d/0001.png …
Usage: python3 city3d.py [first last]   (frames at 30 fps; default 1–126)"""
import bpy, random, math, sys, mathutils, os
HERE = os.path.dirname(os.path.abspath(__file__))
F0, F1 = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, 126)
random.seed(3)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.cycles.device = "CPU"
sc.cycles.max_bounces = 2
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.fps = 30; sc.frame_start, sc.frame_end = F0, F1
sc.render.filepath = os.path.join(HERE, "hook3d", "")
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"

def bsdf_mat(name, col, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = .85
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
        b.inputs["Base Color"].default_value = (.03, .03, .04, 1)      # a dark window stays dark when its light is off
    return m, b
M_BLD, _ = bsdf_mat("bld", (.035, .04, .065)); M_GND, _ = bsdf_mat("gnd", (.012, .012, .02))
M_RED, B_RED = bsdf_mat("red", (.91, .26, .16), 10.0)

bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(M_GND)
T_OUT = []                                                   # (frame the building goes dark)
for gx in range(-3, 4):
    for gy in range(-4, 3):
        h = random.choice([2, 3, 4, 5, 7, 9]) * .8
        x, y = gx * 2.7, gy * 2.7
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, h / 2)); o = bpy.context.object
        o.scale = (1.7, 1.7, h); o.data.materials.append(M_BLD)
        wm, wb = bsdf_mat(f"win{gx}{gy}", (1., .62, .22), 7.0)
        # windows as one mesh per building (two visible faces)
        verts, faces = [], []
        for k in range(int(h / .7)):
            z = .45 + k * .7
            for j in range(3):
                if random.random() < .6:
                    for side in (0, 1):
                        u = -.5 + .25 + j * .5 * .7
                        if side == 0: c = [(x + .86, y + u - .12, z - .14), (x + .86, y + u + .12, z - .14), (x + .86, y + u + .12, z + .14), (x + .86, y + u - .12, z + .14)]
                        else: c = [(x + u - .12, y - .86, z - .14), (x + u + .12, y - .86, z - .14), (x + u + .12, y - .86, z + .14), (x + u - .12, y - .86, z + .14)]
                        n = len(verts); verts += c; faces.append((n, n + 1, n + 2, n + 3))
        me = bpy.data.meshes.new(f"w{gx}{gy}"); me.from_pydata(verts, [], faces)
        ob = bpy.data.objects.new(f"w{gx}{gy}", me); sc.collection.objects.link(ob); me.materials.append(wm)
        # blackout sweep: from the back-left (far) towards the camera, frames 18 … 96, a little jitter
        d = (gx - gy + 7) / 14                                  # 0 far … 1 near
        fo = int(18 + 78 * d + random.uniform(-6, 6))
        s = wb.inputs["Emission Strength"]
        s.default_value = 7.0; s.keyframe_insert("default_value", frame=fo - 1)
        s.default_value = 0.0; s.keyframe_insert("default_value", frame=fo + 1)
        T_OUT.append(fo)
bpy.ops.mesh.primitive_uv_sphere_add(radius=.16, location=(0, 0, 7.4)); bpy.context.object.data.materials.append(M_RED)

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (.005, .008, .02, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(62), 0, math.radians(35))); bpy.context.object.data.energy = .2

bpy.ops.object.camera_add(); cam = bpy.context.object; cam.data.lens = 30; sc.camera = cam
for f in range(F0 - 1, F1 + 2):                              # slow descending dolly towards the city
    k = (f - 1) / 125
    k = k * k * (3 - 2 * k)
    loc = mathutils.Vector((19 - 6 * k, -19 + 6 * k, 18 - 7 * k))
    tgt = mathutils.Vector((0, -1, 1.2 + .8 * k))
    cam.location = loc; cam.rotation_euler = (tgt - loc).to_track_quat("-Z", "Y").to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
bpy.ops.render.render(animation=True)
print("done", F0, F1)
