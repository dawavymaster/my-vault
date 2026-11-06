"""Round-trip a skin GLB into a clean scene and render preview sheets (proves the GLB, not the .blend).

    blender -b --factory-startup -P Projects/Clone-Army/tools/preview_glb.py -- <file.glb> <out_dir> [frames_per_clip]

Writes <out_dir>/hero.jpg, turnaround.jpg and one strip per animation (<Clip>.jpg).
"""
import bpy
import math
import os
import sys

import numpy as np
from mathutils import Vector

ARGV = sys.argv[sys.argv.index("--") + 1:]
GLB, OUT = os.path.abspath(ARGV[0]), os.path.abspath(ARGV[1])
PER_CLIP = int(ARGV[2]) if len(ARGV) > 2 else 6
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = 30
bpy.ops.import_scene.gltf(filepath=GLB)
arm = next(o for o in scene.objects if o.type == "ARMATURE")
clips = sorted(a.name for a in bpy.data.actions)
print("imported actions:", clips)

# ---- stage
for engine in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT", "CYCLES"):
    try:
        scene.render.engine = engine
        break
    except TypeError:
        continue
print("engine:", scene.render.engine)
try:
    scene.view_settings.view_transform = "Standard"
except TypeError:
    pass
scene.view_settings.look = "None" if "None" in [i.identifier for i in bpy.types.ColorManagedViewSettings.bl_rna.properties["look"].enum_items] else scene.view_settings.look
if scene.render.engine == "CYCLES":
    scene.cycles.samples = 48
    scene.cycles.device = "CPU"
else:
    try:
        scene.eevee.taa_render_samples = 48
    except AttributeError:
        pass

world = bpy.data.worlds.new("Stage")
scene.world = world
try:
    world.use_nodes = True
except Exception:
    pass
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs["Color"].default_value = (0.012, 0.014, 0.04, 1)
bg.inputs["Strength"].default_value = 1.0

bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=7, depth=0.4, location=(0, 0, -0.2))
floor = bpy.context.active_object
fm = bpy.data.materials.new("Floor")
try:
    fm.use_nodes = True
except Exception:
    pass
fb = next(n for n in fm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
fb.inputs["Base Color"].default_value = (0.09, 0.05, 0.16, 1)  # hub purple, dark
fb.inputs["Roughness"].default_value = 0.6
floor.data.materials.append(fm)


def light(name, kind, loc, energy, color, size=4.0):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.size = size
    ob = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(ob)
    ob.location = loc
    d = Vector((0, 0, 2.8)) - Vector(loc)
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return ob


light("Key", "AREA", (5, -7, 8), 2600, (1.0, 0.93, 0.85), 5)
light("Rim", "AREA", (-5, 7, 6), 2200, (0.55, 0.6, 1.0), 4)
light("Fill", "AREA", (-7, -5, 3), 500, (0.85, 0.75, 1.0), 6)

cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 50
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam


def aim(direction, dist, target=(0, 0, 3.0), lens=50):
    d = Vector(direction).normalized()
    cam.location = Vector(target) + d * dist
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    cam_data.lens = lens


def set_clip(name):
    ad = arm.animation_data or arm.animation_data_create()
    for tr in ad.nla_tracks:
        tr.mute = True
    act = bpy.data.actions[name]
    ad.action = act
    try:
        if ad.action_slot is None and len(act.slots):
            ad.action_slot = act.slots[0]
    except AttributeError:
        pass
    return act


def render(path, w, h, frame):
    scene.render.resolution_x, scene.render.resolution_y = w, h
    scene.frame_set(frame)
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def stitch(paths, out_path):
    rows = []
    for p in paths:
        img = bpy.data.images.load(p)
        w, h = img.size
        px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
        rows.append(px)
        bpy.data.images.remove(img)
    strip = np.concatenate(rows, axis=1)
    h, w = strip.shape[:2]
    out = bpy.data.images.new("strip", w, h, alpha=True)
    out.pixels.foreach_set(strip.ravel())
    out.filepath_raw = out_path
    out.file_format = "JPEG"
    try:
        out.save(quality=88)
    except TypeError:
        out.save()
    for p in paths:
        os.remove(p)


scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 88
tmp = os.path.join(OUT, "_tmp")
os.makedirs(tmp, exist_ok=True)

# hero + turnaround on Idle
act = set_clip("Idle") if "Idle" in clips else set_clip(clips[0])
aim((0.55, -1.0, 0.32), 13.5, lens=50)
render(os.path.join(OUT, "hero.jpg"), 900, 900, 20)
views = [((0, -1, 0.12), "front"), ((1, -0.25, 0.12), "side"), ((0, 1, 0.12), "back"), ((0.7, -0.7, 0.6), "high")]
paths = []
for i, (d, nm) in enumerate(views):
    aim(d, 14.0, lens=50)
    p = os.path.join(tmp, f"turn_{i}.jpg")
    render(p, 420, 520, 0)
    paths.append(p)
stitch(paths, os.path.join(OUT, "turnaround.jpg"))

# one strip per clip
for name in clips:
    act = set_clip(name)
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    frames = [round(f0 + (f1 - f0) * i / (PER_CLIP - 1)) for i in range(PER_CLIP)]
    if name == "Run":
        frames = [round(f0 + (f1 - f0) * i / PER_CLIP) for i in range(PER_CLIP)]
    dist = 16.0 if name in ("Spawn", "Merge", "PlusOne") else 13.0
    tgt = (1.0, 0, 3.0) if name == "PlusOne" else (0, 0, 3.0)
    aim((0.5, -1.0, 0.3), dist, target=tgt)
    paths = []
    for i, fr in enumerate(frames):
        p = os.path.join(tmp, f"{name}_{i}.jpg")
        render(p, 360, 440, fr)
        paths.append(p)
    stitch(paths, os.path.join(OUT, f"{name}.jpg"))
    print("rendered", name, frames)
os.rmdir(tmp)
