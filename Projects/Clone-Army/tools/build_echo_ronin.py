"""Build the Echo Ronin clone skin for +1 Clone Army and export it as GLB.

Headless, deterministic, no addon needed:
    blender -b --factory-startup -P Projects/Clone-Army/tools/build_echo_ronin.py -- <out_dir>

Conventions (vault: Exporting FBX vs GLB, Modeling Characters for R15 and Custom Rigs):
- 1 Blender unit = 1 stud, faces -Y, soles on Z = 0, transforms applied, one armature.
- R15 bone names/pivots (Route B, R15-compatible); every bone points +Z with local X = creature
  right, so rest frames land as zero rotation in Roblox. Extra bones (Scarf_*, VFX_*) are leaves.
- One material + one UV set per mesh. Body uses a 256 px palette atlas (base / emissive / ORM).
- VFX are meshes on VFX_* bones (GLB cannot carry ParticleEmitters); hidden ones rest at scale ~0
  in clips. Roblox ignores bone scale, so in Studio toggle the VFX_* MeshParts by script.
- Clips: Idle (loop), Run (loop), Spawn, PlusOne, Merge. Every bone keyed every frame.
"""
import bpy
import bmesh
import json
import math
import os
import re
import struct
import sys

import numpy as np
from mathutils import Matrix, Quaternion, Vector, Euler

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(ARGV[0]) if ARGV else os.path.normpath(os.path.join(HERE, "..", "assets", "skins", "EchoRonin"))
NAME = "EchoRonin"
FPS = 30
os.makedirs(os.path.join(OUT, "textures"), exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = FPS
COL = scene.collection

# --------------------------------------------------------------------------- textures
GRID, CELL = 4, 64
TEX = GRID * CELL
# name: (cell index, base hex, emissive hex | None, metallic, roughness)
PAL = {
    "ink":       (0,  "1B1F3D", None,     0.0,  0.80),
    "lacquer":   (1,  "2D3A7E", None,     0.15, 0.30),
    "trim":      (2,  "4A5BB8", None,     0.15, 0.40),
    "black":     (3,  "111222", None,     0.0,  0.70),
    "red":       (4,  "E2432A", None,     0.0,  0.55),
    "reddark":   (5,  "93271C", None,     0.0,  0.65),
    "gold":      (6,  "EDBB4C", None,     1.0,  0.28),
    "glow":      (7,  "FFE08A", "FFC531", 0.0,  0.30),
    "bone":      (8,  "F1EADB", None,     0.0,  0.45),
    "boneshade": (9,  "BDB3A1", None,     0.0,  0.50),
    "sole":      (10, "08080D", None,     0.0,  0.90),
}


def hex_rgb(h):
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def make_image(name, px, colorspace="sRGB"):
    h, w = px.shape[:2]
    img = bpy.data.images.new(name, w, h, alpha=True)
    img.colorspace_settings.name = colorspace
    img.pixels.foreach_set(px.astype(np.float32).ravel())
    img.filepath_raw = os.path.join(OUT, "textures", name + ".png")
    img.file_format = "PNG"
    img.save()
    img.pack()
    return img


def build_palette():
    base = np.ones((TEX, TEX, 4))
    emis = np.zeros((TEX, TEX, 4))
    emis[..., 3] = 1.0
    orm = np.ones((TEX, TEX, 4))
    ramp = 0.70 + 0.38 * (np.arange(CELL) / (CELL - 1))  # value gradient: dark feet -> light chest
    for _, (i, bh, eh, metal, rough) in PAL.items():
        cx, cy = (i % GRID) * CELL, (i // GRID) * CELL
        rgb = hex_rgb(bh)
        if eh:
            cell = np.ones((CELL, CELL, 1)) * rgb[None, None, :]
            emis[cy:cy + CELL, cx:cx + CELL, :3] = hex_rgb(eh)
        else:
            cell = np.clip(rgb[None, None, :] * ramp[:, None, None], 0, 1) * np.ones((CELL, CELL, 1))
        base[cy:cy + CELL, cx:cx + CELL, :3] = cell
        orm[cy:cy + CELL, cx:cx + CELL, :3] = (1.0, rough, metal)
    return (make_image(NAME + "_Color", base), make_image(NAME + "_Emissive", emis),
            make_image(NAME + "_ORM", orm, "Non-Color"))


def build_vfx_tex():
    n, h = 128, 64
    px = np.zeros((n, n, 4))
    gold, white = hex_rgb("FFC93A"), hex_rgb("FFF7DC")
    s = (np.arange(h) + 0.5) / h
    yy, xx = np.meshgrid(s, s, indexing="ij")
    r = np.sqrt((xx - 0.5) ** 2 + (yy - 0.5) ** 2) / 0.5
    a = np.clip(1 - r, 0, 1) ** 1.8                                      # A: radial disc
    px[0:h, 0:h, :3] = gold + (white - gold) * np.clip(1 - r * 1.7, 0, 1)[..., None]
    px[0:h, 0:h, 3] = a
    band = np.clip(1 - np.abs(s - 0.5) / 0.5, 0, 1) ** 1.3               # B: soft band across u
    px[0:h, h:n, :3] = gold + (white - gold) * 0.6 * (band ** 3)[None, :, None]
    px[0:h, h:n, 3] = band[None, :]
    fade = (1 - s) ** 1.6                                                # C: fade bottom -> top
    px[h:n, 0:h, :3] = gold + (white - gold) * (fade ** 2)[:, None, None]
    px[h:n, 0:h, 3] = fade[:, None]
    px[h:n, h:n, :3] = 0.25 * white + 0.75 * gold                        # D: solid
    px[h:n, h:n, 3] = 1.0
    return make_image(NAME + "_VFX", px)


def build_ghost_tex():
    px = np.zeros((64, 16, 4))
    t = (np.arange(64) + 0.5) / 64
    gold, white = hex_rgb("F5A623"), hex_rgb("FFE39A")
    px[..., :3] = (gold + (white - gold) * t[:, None])[:, None, :]
    px[..., 3] = (0.10 + 0.28 * t)[:, None]
    return make_image(NAME + "_Ghost", px)


def uvA(s, t): return (0.02 + 0.46 * s, 0.02 + 0.46 * t)
def uvB(s, t): return (0.52 + 0.46 * s, 0.02 + 0.46 * t)
def uvC(s, t): return (0.02 + 0.46 * s, 0.52 + 0.46 * t)
UVD = (0.75, 0.75)


def pal_uv(color, z):
    i = PAL[color][0]
    t = min(max(z / 5.8, 0.0), 1.0)
    return (((i % GRID) + 0.5) / GRID, ((i // GRID) + 0.2 + 0.6 * t) / GRID)


# --------------------------------------------------------------------------- armature
SCARF_DIRS = [(0.10, 0.85, -0.45), (0.14, 0.75, -0.62), (0.16, 0.62, -0.75), (0.18, 0.50, -0.85)]


def scarf_points(sx, seglen):
    p = Vector((sx * 0.20, 0.60, 4.00))
    pts = [p.copy()]
    for d in SCARF_DIRS:
        p = p + Vector((d[0] * sx, d[1], d[2])).normalized() * seglen
        pts.append(p.copy())
    return pts


SCARF = {"L": scarf_points(1, 0.47), "R": scarf_points(-1, 0.41)}

BONES = [
    ("Root", (0, 0, 0), None),
    ("HumanoidRootNode", (0, 0, 3.01), "Root"),
    ("LowerTorso", (0, 0, 2.01), "HumanoidRootNode"),
    ("UpperTorso", (0, 0, 2.41), "LowerTorso"),
    ("Head", (0, 0, 4.06), "UpperTorso"),
]
for side, sx in (("Left", 1), ("Right", -1)):
    BONES += [
        (side + "UpperArm", (sx * 1.0, 0, 3.80), "UpperTorso"),
        (side + "LowerArm", (sx * 1.5, 0, 3.02), side + "UpperArm"),
        (side + "Hand", (sx * 1.5, 0, 2.29), side + "LowerArm"),
        (side + "UpperLeg", (sx * 0.5, 0, 2.01), "LowerTorso"),
        (side + "LowerLeg", (sx * 0.5, 0, 1.14), side + "UpperLeg"),
        (side + "Foot", (sx * 0.5, 0, 0.26), side + "LowerLeg"),
    ]
for s in ("L", "R"):
    for i in range(4):
        BONES.append((f"Scarf_{s}{i + 1}", tuple(SCARF[s][i]), "UpperTorso" if i == 0 else f"Scarf_{s}{i}"))
BONES += [
    ("VFX_Rune", (0, 0, 0.03), "Root"),
    ("VFX_Burst", (0, 0, 0.05), "Root"),
    ("VFX_Pillar", (0, 0, 0.0), "Root"),
    ("VFX_Ghost", (0, 0, 0.0), "Root"),
    ("VFX_Sigil", (0, 0, 6.45), "HumanoidRootNode"),
    ("VFX_Orbit", (0, 0, 3.0), "HumanoidRootNode"),
    ("VFX_Core", (0, -0.62, 3.48), "UpperTorso"),
    ("VFX_Visor", (0, -0.74, 4.66), "Head"),
]
BONE_NAMES = [b[0] for b in BONES]

arm_data = bpy.data.armatures.new(NAME + "_Rig")
arm = bpy.data.objects.new(NAME + "_Rig", arm_data)
COL.objects.link(arm)
bpy.context.view_layer.objects.active = arm
arm.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
for name, head, parent in BONES:
    eb = arm_data.edit_bones.new(name)
    eb.head = head
    eb.tail = (head[0], head[1], head[2] + (0.4 if not name.startswith(("VFX", "Scarf")) else 0.2))
    eb.align_roll(Vector((0, 1, 0)))  # local Z = +Y (back) -> local X = -X world = creature right
    eb.use_deform = True
    if parent:
        eb.parent = arm_data.edit_bones[parent]
        eb.use_connect = False
bpy.ops.object.mode_set(mode="OBJECT")

PB = arm.pose.bones
BONE = arm.data.bones
REST_Q = {b.name: b.matrix_local.to_quaternion() for b in BONE}
EULER_BONES = {"HumanoidRootNode"} | {n for n in BONE_NAMES if n.startswith("VFX_")}
for pb in PB:
    pb.rotation_mode = "XYZ" if pb.name in EULER_BONES else "QUATERNION"


# --------------------------------------------------------------------------- mesh builder
class MeshBuilder:
    def __init__(self, name):
        self.name = name
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.verify()
        self.dl = self.bm.verts.layers.deform.verify()
        self.mark = self.bm.verts.layers.int.new("piece")
        self.gi = {b: i for i, b in enumerate(BONE_NAMES)}
        self.pid = 1

    def new_verts(self):
        return [v for v in self.bm.verts if v[self.mark] == 0]

    def place(self, at=(0, 0, 0), rot=(0, 0, 0), M=None):
        T = Matrix.Translation(Vector(at)) @ Euler([math.radians(a) for a in rot], "XYZ").to_matrix().to_4x4()
        if M is not None:
            T = M @ T
        bmesh.ops.transform(self.bm, matrix=T, verts=self.new_verts())

    def finalize(self, color=None, bone=None, weights=None, uv_const=None, uv_set=False, sharp=50.0):
        verts = self.new_verts()
        for v in verts:
            v[self.mark] = self.pid
            wl = weights(v.co) if weights else [(bone, 1.0)]
            tot = sum(w for _, w in wl if w > 0)
            for b, w in wl:
                if w > 0:
                    v[self.dl][self.gi[b]] = w / tot
        self.pid += 1
        faces = {f for v in verts for f in v.link_faces}
        for f in faces:
            f.smooth = True
            if not uv_set:
                for lp in f.loops:
                    lp[self.uv].uv = uv_const if uv_const else pal_uv(color, lp.vert.co.z)
        for e in {e for v in verts for e in v.link_edges}:
            if len(e.link_faces) == 2 and e.calc_face_angle(0.0) > math.radians(sharp):
                e.smooth = False

    # -- primitives (geometry built at origin, then placed) --
    def box(self, size, at, rot=(0, 0, 0), bevel=0.0, seg=2, taper=None, taper_bottom=None,
            color="ink", bone=None, weights=None, M=None, uv_const=None):
        vs = bmesh.ops.create_cube(self.bm, size=1.0)["verts"]
        for v in vs:
            x, y, z = v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]
            if taper and v.co.z > 0:
                x, y = x * taper[0], y * taper[1]
            if taper_bottom and v.co.z < 0:
                x, y = x * taper_bottom[0], y * taper_bottom[1]
            v.co = Vector((x, y, z))
        if bevel > 0:
            edges = list({e for v in vs for e in v.link_edges})
            bmesh.ops.bevel(self.bm, geom=edges, offset=bevel, segments=seg, profile=0.5,
                            affect="EDGES", clamp_overlap=True)
        self.place(at, rot, M)
        self.finalize(color, bone, weights, uv_const)

    def cyl(self, r1, r2, depth, at, rot=(0, 0, 0), seg=16, color="ink", bone=None, scale=(1, 1, 1),
            uv_const=None, M=None):
        vs = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=seg,
                                   radius1=r1, radius2=r2, depth=depth)["verts"]
        for v in vs:
            v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
        self.place(at, rot, M)
        self.finalize(color, bone, None, uv_const)

    def sphere(self, r, at, color="ink", bone=None, useg=12, vseg=8, scale=(1, 1, 1)):
        vs = bmesh.ops.create_uvsphere(self.bm, u_segments=useg, v_segments=vseg, radius=r)["verts"]
        for v in vs:
            v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
        self.place(at)
        self.finalize(color, bone)

    def octa(self, rx, h, at, rot=(0, 0, 0), bone=None):
        bm = self.bm
        p = [bm.verts.new(c) for c in ((rx, 0, 0), (0, rx, 0), (-rx, 0, 0), (0, -rx, 0), (0, 0, h), (0, 0, -h))]
        for i in range(4):
            bm.faces.new((p[i], p[(i + 1) % 4], p[4]))
            bm.faces.new((p[(i + 1) % 4], p[i], p[5]))
        self.place(at, rot)
        self.finalize(bone=bone, uv_const=UVD, sharp=10)

    def ring(self, r_in, r_out, seg, z=0.0, a0=0.0, a1=360.0, region=uvB, bone=None, at=(0, 0, 0),
             rot=(0, 0, 0), thick=0.0):
        """Flat annulus (optionally extruded). UV: s = radial, t = along arc."""
        bm = self.bm
        full = abs(a1 - a0) >= 359.9
        count = seg if full else seg + 1
        layers = [z] if thick == 0 else [z - thick / 2, z + thick / 2]
        rings = []
        for zz in layers:
            vi, vo = [], []
            for k in range(count):
                a = math.radians(a0 + (a1 - a0) * k / seg)
                c, s = math.cos(a), math.sin(a)
                vi.append(bm.verts.new((r_in * c, r_in * s, zz)))
                vo.append(bm.verts.new((r_out * c, r_out * s, zz)))
            rings.append((vi, vo))

        def quad(a, b, c, d, uvs):
            f = bm.faces.new((a, b, c, d))
            for lp, uv in zip(f.loops, uvs):
                lp[self.uv].uv = uv
        for li, (vi, vo) in enumerate(rings):
            for k in range(seg):
                k2 = (k + 1) % count if full else k + 1
                t0, t1 = k / seg, (k + 1) / seg
                quad(vi[k], vo[k], vo[k2], vi[k2], [region(0, t0), region(1, t0), region(1, t1), region(0, t1)])
        if thick:
            (bi, bo), (ti, to) = rings
            for k in range(seg):
                k2 = (k + 1) % count if full else k + 1
                for a, b in ((bo, to), (ti, bi)):
                    f = bm.faces.new((a[k], a[k2], b[k2], b[k]))
                    for lp in f.loops:
                        lp[self.uv].uv = region(0.5, 0.5)
        self.place(at, rot)
        self.finalize(bone=bone, uv_set=True, sharp=80)

    def tube(self, r, height, seg, z0=0.0, bone=None, region=uvC, at=(0, 0, 0), t0=0.0):
        """Open cylinder. UV region C: t = height fraction (bright bottom, faded top); t0 > 0 starts
        partly faded so the column never goes fully opaque."""
        base_region = region
        region = lambda s, t: base_region(s, t0 + (1 - t0) * t)  # noqa: E731
        bm = self.bm
        bot, top = [], []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            bot.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z0)))
            top.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z0 + height)))
        for k in range(seg):
            k2 = (k + 1) % seg
            f = bm.faces.new((bot[k], bot[k2], top[k2], top[k]))
            s0, s1 = k / seg, (k + 1) / seg
            for lp, uv in zip(f.loops, [region(s0, 0), region(s1, 0), region(s1, 1), region(s0, 1)]):
                lp[self.uv].uv = uv
        self.place(at)
        self.finalize(bone=bone, uv_set=True, sharp=80)

    def card(self, w, h, at, bone=None, region=uvA, rot=(0, 0, 0)):
        """Flat quad in the XZ plane facing -Y. UV region A (radial glow)."""
        bm = self.bm
        vs = [bm.verts.new(c) for c in ((-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2))]
        f = bm.faces.new(vs)
        for lp, uv in zip(f.loops, [region(0, 0), region(1, 0), region(1, 1), region(0, 1)]):
            lp[self.uv].uv = uv
        self.place(at, rot)
        self.finalize(bone=bone, uv_set=True, sharp=80)

    def ribbon(self, pts, w0, w1, thick, bones, color, tip_color, sections=18, twist=25.0):
        """Scarf tail along a polyline; weights blend between consecutive chain bones."""
        bm = self.bm
        seglens = [(pts[i + 1] - pts[i]).length for i in range(len(pts) - 1)]
        total = sum(seglens)
        rows = []
        for k in range(sections + 1):
            s = total * k / sections
            acc, i = 0.0, 0
            while i < len(seglens) - 1 and acc + seglens[i] < s:
                acc += seglens[i]
                i += 1
            frac = (s - acc) / seglens[i]
            c = pts[i].lerp(pts[i + 1], min(frac, 1.0))
            tang = (pts[i + 1] - pts[i]).normalized()
            side = Vector((1, 0, 0))
            nrm = tang.cross(side).normalized()
            side = nrm.cross(tang).normalized()
            q = Quaternion(tang, math.radians(twist * k / sections))
            side, nrm = q @ side, q @ nrm
            w = (w0 + (w1 - w0) * k / sections) / 2
            # swallow-tail notch at the very end
            notch = 0.12 if k == sections else 0.0
            row = [bm.verts.new(c + side * w + nrm * thick / 2), bm.verts.new(c - side * w + nrm * thick / 2),
                   bm.verts.new(c - side * w - nrm * thick / 2), bm.verts.new(c + side * w - nrm * thick / 2)]
            if notch:
                for v in row:
                    v.co = v.co + tang * notch
            wts = []
            if i >= len(bones) - 1 and frac >= 1.0:
                wts = [(bones[-1], 1.0)]
            else:
                b0 = bones[min(i, len(bones) - 1)]
                b1 = bones[min(i + 1, len(bones) - 1)]
                wts = [(b0, 1 - frac), (b1, frac)] if b0 != b1 else [(b0, 1.0)]
            for v in row:
                for b, wv in wts:
                    if wv > 0:
                        v[self.dl][self.gi[b]] = v[self.dl].get(self.gi[b], 0.0) + wv
            col = tip_color if k >= sections - 1 else color
            rows.append((row, col))
        for k in range(sections):
            r0, col = rows[k]
            r1 = rows[k + 1][0]
            for j in range(4):
                j2 = (j + 1) % 4
                f = bm.faces.new((r0[j], r0[j2], r1[j2], r1[j]))
                for lp in f.loops:
                    lp[self.uv].uv = pal_uv(col, lp.vert.co.z)
        for row, col in (rows[0], rows[-1]):
            f = bm.faces.new(row if row is rows[-1][0] else list(reversed(row)))
            for lp in f.loops:
                lp[self.uv].uv = pal_uv(col, lp.vert.co.z)
        for v in self.new_verts():
            v[self.mark] = self.pid
        self.pid += 1
        for f in {f for row, _ in rows for v in row for f in v.link_faces}:
            f.smooth = True

    def build(self, material):
        self.bm.verts.layers.int.remove(self.mark)
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces[:])
        me = bpy.data.meshes.new(self.name)
        ob = bpy.data.objects.new(self.name, me)
        COL.objects.link(ob)
        for b in BONE_NAMES:  # group names must exist before to_mesh, or the deform weights are dropped
            ob.vertex_groups.new(name=b)
        self.bm.to_mesh(me)
        self.bm.free()
        # drop groups no vertex uses (keeps glTF joints tidy; skin still lists every bone)
        used = set()
        for v in me.vertices:
            for g in v.groups:
                used.add(g.group)
        unused = [vg.name for vg in ob.vertex_groups if vg.index not in used]  # names: indices shift on remove
        for nm in unused:
            ob.vertex_groups.remove(ob.vertex_groups[nm])
        me.materials.append(material)
        ob.parent = arm
        mod = ob.modifiers.new("Armature", "ARMATURE")
        mod.object = arm
        return ob


# --------------------------------------------------------------------------- materials
def new_material(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    return m, nt, bsdf


def tex_node(nt, img, interp="Linear"):
    n = nt.nodes.new("ShaderNodeTexImage")
    n.image = img
    n.interpolation = interp
    return n


def mat_body(base, emis, orm):
    m, nt, bsdf = new_material("M_EchoRonin_Body")
    nt.links.new(tex_node(nt, base).outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex_node(nt, emis).outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = 4.0
    sep = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(tex_node(nt, orm).outputs["Color"], sep.inputs["Color"])
    nt.links.new(sep.outputs["Green"], bsdf.inputs["Roughness"])
    nt.links.new(sep.outputs["Blue"], bsdf.inputs["Metallic"])
    return m


def mat_glow(name, img, strength):
    m, nt, bsdf = new_material(name)
    t = tex_node(nt, img)
    nt.links.new(t.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(t.outputs["Color"], bsdf.inputs["Emission Color"])
    nt.links.new(t.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Emission Strength"].default_value = strength
    bsdf.inputs["Roughness"].default_value = 1.0
    for attr, val in (("surface_render_method", "BLENDED"), ("blend_method", "BLEND")):
        try:
            setattr(m, attr, val)
        except Exception:
            pass
    m.use_backface_culling = False
    return m


T_BASE, T_EMIS, T_ORM = build_palette()
M_BODY = mat_body(T_BASE, T_EMIS, T_ORM)
M_VFX = mat_glow("M_EchoRonin_VFX", build_vfx_tex(), 3.0)
M_GHOST = mat_glow("M_EchoRonin_Ghost", build_ghost_tex(), 0.9)


# --------------------------------------------------------------------------- body
def TR(at, rot=(0, 0, 0)):
    return Matrix.Translation(Vector(at)) @ Euler([math.radians(a) for a in rot], "XYZ").to_matrix().to_4x4()


def mir(at, rot, sx):
    """Mirror a left-side (+X) placement to side sx."""
    return (at[0] * sx, at[1], at[2]), (rot[0], rot[1] * sx, rot[2] * sx)


B = MeshBuilder(NAME + "_Body")

# HEAD -------------------------------------------------------------------------------
H = "Head"
B.box((1.30, 1.26, 1.20), (0, 0.05, 4.70), bevel=0.26, seg=3, taper=(0.90, 0.92), color="lacquer", bone=H)
B.box((1.10, 0.20, 0.80), (0, -0.60, 4.55), bevel=0.09, seg=2, taper_bottom=(0.62, 1.0), color="bone", bone=H)
B.box((1.24, 0.22, 0.15), (0, -0.585, 5.0), bevel=0.05, seg=1, color="trim", bone=H)
B.box((0.36, 0.10, 0.70), (0, 0.71, 5.08), rot=(-38, 0, 0), bevel=0.06, seg=1, taper=(0.35, 0.5), color="red", bone=H)
B.box((0.26, 0.06, 0.26), (0, -0.665, 5.13), rot=(0, 45, 0), bevel=0.02, seg=1, color="gold", bone=H)
B.box((0.28, 0.06, 0.08), (0, -0.70, 5.13), color="glow", bone=H)
B.box((0.08, 0.06, 0.28), (0, -0.70, 5.13), color="glow", bone=H)
B.box((1.02, 0.06, 0.26), (0, -0.71, 4.66), bevel=0.02, seg=1, color="black", bone=H)  # dark eye band: glow needs a dark surround
B.box((0.08, 0.05, 0.20), (0, -0.705, 4.40), color="boneshade", bone=H)                # nose ridge
for sx in (1, -1):
    at, rot = mir((0.25, -0.735, 4.66), (0, -12, 0), sx)
    B.box((0.36, 0.06, 0.10), at, rot, bevel=0.02, seg=1, color="glow", bone=H)        # visor slit
    at, rot = mir((0.33, -0.705, 4.37), (0, 8, 0), sx)
    B.box((0.07, 0.05, 0.24), at, rot, color="red", bone=H)                             # cheek mark
    at, rot = mir((0.24, -0.68, 5.28), (0, 25, 0), sx)
    B.box((0.16, 0.08, 0.44), at, rot, bevel=0.025, seg=1, color="gold", bone=H)        # crest horn A
    at, rot = mir((0.47, -0.70, 5.64), (0, 40, 0), sx)
    B.box((0.14, 0.07, 0.50), at, rot, bevel=0.02, seg=1, taper=(0.3, 0.8), color="gold", bone=H)  # horn B
    at, rot = mir((0.70, 0.02, 4.40), (0, 0, 18), sx)
    B.box((0.10, 0.55, 0.45), at, rot, bevel=0.03, seg=1, color="trim", bone=H)         # side flap
    at, rot = mir((0.785, -0.24, 4.40), (0, 0, 18), sx)
    B.box((0.11, 0.07, 0.47), at, rot, color="gold", bone=H)                            # flap edge

# UPPER TORSO ------------------------------------------------------------------------
U = "UpperTorso"
B.box((1.72, 0.94, 1.50), (0, 0.02, 3.28), bevel=0.20, seg=2, taper=(1.10, 1.0), taper_bottom=(0.9, 0.95), color="ink", bone=U)
B.box((1.40, 0.16, 0.92), (0, -0.46, 3.50), bevel=0.08, seg=2, taper=(1.12, 1.0), taper_bottom=(0.85, 1.0), color="lacquer", bone=U)
B.box((1.20, 0.17, 0.06), (0, -0.47, 3.05), color="gold", bone=U)
B.cyl(0.30, 0.30, 0.08, (0, -0.57, 3.48), rot=(90, 0, 0), seg=20, color="gold", bone=U)
B.box((0.40, 0.08, 0.12), (0, -0.62, 3.48), color="glow", bone=U)
B.box((0.12, 0.08, 0.40), (0, -0.62, 3.48), color="glow", bone=U)
B.box((0.30, 1.00, 1.80), (0, 0.02, 3.25), rot=(0, -38, 0), bevel=0.03, seg=1, color="red", bone=U)  # sash
B.box((0.34, 0.07, 0.10), (0, 0.53, 3.60), color="gold", bone=U)                                     # back plus
B.box((0.10, 0.07, 0.34), (0, 0.53, 3.60), color="gold", bone=U)
B.box((1.25, 0.25, 0.42), (0, 0.40, 4.00), rot=(-12, 0, 0), bevel=0.06, seg=1, color="lacquer", bone=U)  # collar
B.cyl(0.66, 0.58, 0.34, (0, 0.02, 4.10), seg=16, scale=(1, 0.86, 1), color="red", bone=U)            # scarf wrap
B.box((0.40, 0.24, 0.32), (0, 0.58, 4.04), bevel=0.08, seg=1, color="reddark", bone=U)               # knot
B.cyl(0.55, 0.52, 0.12, (0, 0.02, 4.30), seg=16, scale=(1, 0.86, 1), color="reddark", bone=U)        # wrap fold

# SHOULDERS + ARMS -------------------------------------------------------------------
for side, sx in (("Left", 1), ("Right", -1)):
    UA, LA, HA = side + "UpperArm", side + "LowerArm", side + "Hand"
    B.sphere(0.44, (sx * 1.30, 0, 3.72), color="ink", bone=UA)
    at, rot = mir((1.42, 0.0, 4.02), (0, 24, 0), sx)
    B.box((0.92, 1.06, 0.15), at, rot, bevel=0.05, seg=2, color="lacquer", bone=UA)
    at, rot = mir((1.52, 0.0, 3.84), (0, 32, 0), sx)
    B.box((0.82, 1.00, 0.13), at, rot, bevel=0.04, seg=1, color="red", bone=UA)
    at, rot = mir((1.84, 0.0, 3.83), (0, 24, 0), sx)
    B.box((0.06, 1.08, 0.08), at, rot, color="gold", bone=UA)
    B.box((0.74, 0.78, 1.10), (sx * 1.5, 0, 3.30), bevel=0.20, seg=2, color="ink", bone=UA)
    B.sphere(0.37, (sx * 1.5, 0, 3.0), color="ink", bone=LA)
    B.box((0.80, 0.84, 0.82), (sx * 1.5, 0, 2.62), bevel=0.12, seg=2, taper=(1.06, 1.06), taper_bottom=(0.92, 0.92), color="red", bone=LA)
    B.box((0.86, 0.90, 0.09), (sx * 1.5, 0, 2.30), bevel=0.03, seg=1, color="gold", bone=LA)
    for z in (2.56, 2.76):
        B.box((0.835, 0.875, 0.05), (sx * 1.5, 0, z), color="reddark", bone=LA)
    B.box((0.05, 0.36, 0.56), (sx * 1.905, 0, 2.64), color="glow", bone=LA)                          # glow seam
    B.box((0.62, 0.68, 0.52), (sx * 1.5, -0.02, 2.0), bevel=0.16, seg=2, taper_bottom=(0.88, 0.9), color="black", bone=HA)
    B.box((0.50, 0.10, 0.18), (sx * 1.5, -0.36, 2.08), bevel=0.03, seg=1, color="trim", bone=HA)

# LOWER TORSO + TASSETS --------------------------------------------------------------
L = "LowerTorso"
B.box((1.80, 0.92, 0.55), (0, 0.02, 2.24), bevel=0.16, seg=2, color="ink", bone=L)
B.box((1.86, 0.98, 0.20), (0, 0.02, 2.48), bevel=0.06, seg=2, color="red", bone=L)
B.box((0.34, 0.08, 0.26), (0, -0.50, 2.48), bevel=0.03, seg=1, color="gold", bone=L)
B.box((0.16, 0.04, 0.05), (0, -0.545, 2.48), color="glow", bone=L)
B.box((0.05, 0.04, 0.16), (0, -0.545, 2.48), color="glow", bone=L)


def tasset_weights(leg, top, length, amount):
    def fn(co):
        w = amount * min(max((top - co.z) / length, 0.0), 1.0)
        return [(L, 1.0 - w), (leg, w)]
    return fn


for side, sx in (("Left", 1), ("Right", -1)):
    leg = side + "UpperLeg"
    M = TR((sx * 0.47, -0.50, 1.95), (-10, 0, 0))
    wf = tasset_weights(leg, 2.30, 0.70, 0.65)
    B.box((0.66, 0.10, 0.70), (0, 0, 0), bevel=0.03, seg=1, taper_bottom=(1.12, 1.0), color="lacquer", weights=wf, M=M)
    B.box((0.74, 0.11, 0.08), (0, 0, -0.31), color="red", weights=wf, M=M)
    B.box((0.06, 0.115, 0.30), (0, 0, 0.05), color="gold", weights=wf, M=M)
    at, rot = mir((0.98, 0.02, 1.97), (0, -10, 0), sx)
    M = TR(at, rot)
    ws = tasset_weights(leg, 2.30, 0.66, 0.4)
    B.box((0.10, 0.78, 0.66), (0, 0, 0), bevel=0.03, seg=1, taper_bottom=(1.0, 1.1), color="lacquer", weights=ws, M=M)
    B.box((0.11, 0.84, 0.08), (0, 0, -0.30), color="red", weights=ws, M=M)
M = TR((0, 0.52, 1.97), (10, 0, 0))
B.box((1.40, 0.10, 0.66), (0, 0, 0), bevel=0.03, seg=1, taper_bottom=(1.1, 1.0), color="lacquer", bone=L, M=M)
B.box((1.48, 0.11, 0.08), (0, 0, -0.30), color="red", bone=L, M=M)

# LEGS -------------------------------------------------------------------------------
for side, sx in (("Left", 1), ("Right", -1)):
    UL, LL, FT = side + "UpperLeg", side + "LowerLeg", side + "Foot"
    B.sphere(0.42, (sx * 0.5, 0, 1.98), color="ink", bone=UL)
    B.box((0.84, 0.86, 1.02), (sx * 0.52, 0.0, 1.58), bevel=0.20, seg=2, taper_bottom=(1.12, 1.10), color="ink", bone=UL)
    B.sphere(0.35, (sx * 0.5, 0, 1.12), color="ink", bone=LL)
    B.box((0.70, 0.76, 0.88), (sx * 0.5, 0.02, 0.70), bevel=0.16, seg=2, taper_bottom=(0.88, 0.9), color="ink", bone=LL)
    B.box((0.58, 0.12, 0.74), (sx * 0.5, -0.40, 0.76), bevel=0.04, seg=2, taper_bottom=(0.75, 1.0), color="lacquer", bone=LL)
    B.box((0.07, 0.04, 0.44), (sx * 0.5, -0.47, 0.80), color="glow", bone=LL)
    B.box((0.52, 0.14, 0.34), (sx * 0.5, -0.40, 1.18), bevel=0.05, seg=1, color="gold", bone=LL)
    B.box((0.74, 0.80, 0.11), (sx * 0.5, 0.02, 0.36), bevel=0.03, seg=1, color="red", bone=LL)
    B.box((0.66, 1.02, 0.30), (sx * 0.5, -0.14, 0.16), bevel=0.12, seg=2, taper=(0.95, 0.9), color="black", bone=FT)
    B.box((0.68, 1.04, 0.06), (sx * 0.5, -0.14, 0.03), bevel=0.02, seg=1, color="sole", bone=FT)

# SCARF TAILS ------------------------------------------------------------------------
B.ribbon(SCARF["L"], 0.36, 0.26, 0.05, [f"Scarf_L{i}" for i in range(1, 5)], "red", "gold", twist=25)
B.ribbon(SCARF["R"], 0.32, 0.22, 0.05, [f"Scarf_R{i}" for i in range(1, 5)], "red", "gold", twist=-20)

BODY = B.build(M_BODY)


# --------------------------------------------------------------------------- pose maths
def world_q(p=0.0, r=0.0, y=0.0):
    """Armature-space rotation. p: about -X (+ = hanging limb forward / upright top back),
    r: about +Y (+ = hanging limb toward -X / upright top toward +X), y: about +Z (+ = turn left)."""
    return (Quaternion((0, 0, 1), math.radians(y)) @ Quaternion((0, 1, 0), math.radians(r))
            @ Quaternion((-1, 0, 0), math.radians(p)))


def local_q(name, q):
    R = REST_Q[name]
    return R.inverted() @ q @ R


def to_local(name, v):
    return REST_Q[name].inverted() @ Vector(v)


def pose_mat(name, cache):
    if name in cache:
        return cache[name]
    b, pb = BONE[name], PB[name]
    if b.parent:
        m = pose_mat(b.parent.name, cache) @ (b.parent.matrix_local.inverted() @ b.matrix_local) @ pb.matrix_basis
    else:
        m = b.matrix_local @ pb.matrix_basis
    cache[name] = m
    return m


VFX_DEFAULT = {
    "VFX_Rune": {"s": 1.0}, "VFX_Burst": {"s": 0.0}, "VFX_Pillar": {"s": 0.0}, "VFX_Ghost": {"s": 0.0},
    "VFX_Sigil": {"s": 1.0}, "VFX_Orbit": {"s": 1.0}, "VFX_Core": {"s": 1.0}, "VFX_Visor": {"s": 1.0},
}

CONTACTS = []
for side, sx in (("Left", 1), ("Right", -1)):
    CONTACTS += [(side + "Foot", Vector((sx * 0.5, -0.64, 0.0)), 0.0),
                 (side + "Foot", Vector((sx * 0.5, 0.36, 0.0)), 0.0),
                 (side + "LowerLeg", Vector((sx * 0.5, -0.05, 1.12)), 0.35),
                 (side + "Hand", Vector((sx * 1.5, -0.02, 2.0)), 0.27)]


def apply(spec):
    for pb in PB:
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.rotation_euler = (0, 0, 0)
    for name, v in spec.get("pose", {}).items():
        if name.startswith("Left"):
            q = world_q(v[0], -v[1], v[2])
        elif name.startswith("Right"):
            q = world_q(v[0], v[1], -v[2])
        else:
            q = world_q(*v)
        PB[name].rotation_quaternion = local_q(name, q)
    h = spec.get("hrn", {})
    pb = PB["HumanoidRootNode"]
    pb.rotation_euler = (math.radians(-h.get("lean", 0.0)), math.radians(h.get("yaw", 0.0)), 0.0)
    pb.location = to_local("HumanoidRootNode", h.get("loc", (0, 0, 0)))
    s = h.get("s", 1.0)
    pb.scale = (s, s, s)
    vfx = spec.get("vfx", {})
    for name, d0 in VFX_DEFAULT.items():
        d = {**d0, **vfx.get(name, {})}
        pb = PB[name]
        pb.rotation_euler = (math.radians(-d.get("tilt", 0.0)), math.radians(d.get("spin", 0.0)), 0.0)
        pb.location = to_local(name, d.get("loc", (0, 0, 0)))
        s = d.get("s", 1.0)
        s = (s, s, s) if isinstance(s, (int, float)) else s
        if min(s) < 0.01:  # a column squeezed to zero width still rasterises as a hairline: hide it fully
            s = (0.0, 0.0, 0.0)
        s = tuple(max(c, 1e-4) for c in s)
        pb.scale = (s[0], s[2], s[1])  # world (x, y, z) -> bone local (x, y=up, z=back)
    if spec.get("ground", True):
        cache = {}
        low = min((pose_mat(b, cache) @ (BONE[b].matrix_local.inverted() @ p)).z - r for b, p, r in CONTACTS)
        pb = PB["HumanoidRootNode"]
        pb.location = pb.location + to_local("HumanoidRootNode", (0, 0, spec.get("lift", 0.0) - low))


# --------------------------------------------------------------------------- poses
def sym(d):
    out = {}
    for k, v in d.items():
        out["Left" + k] = v
        out["Right" + k] = v
    return out


def mix(a, b, t):
    out = {}
    for k in set(a) | set(b):
        va, vb = a.get(k, (0.0, 0.0, 0.0)), b.get(k, (0.0, 0.0, 0.0))
        out[k] = tuple(x + (y - x) * t for x, y in zip(va, vb))
    return out


def clamp01(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def smooth(t): t = clamp01(t); return t * t * (3 - 2 * t)
def ease_out(t): t = clamp01(t); return 1 - (1 - t) ** 3
def ease_in(t): t = clamp01(t); return t ** 3
def back(t, s=1.9): t = clamp01(t) - 1; return t * t * ((s + 1) * t + s) + 1


def lerp(a, b, t):
    if isinstance(a, dict):
        return mix(a, b, t)
    if isinstance(a, (int, float)):
        return a + (b - a) * t
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def track(f, keys, ease=smooth):
    """keys: [(frame, value[, ease for the segment ending here])]."""
    if f <= keys[0][0]:
        return keys[0][1]
    for i in range(1, len(keys)):
        if f <= keys[i][0]:
            f0, v0 = keys[i - 1][0], keys[i - 1][1]
            f1, v1 = keys[i][0], keys[i][1]
            e = keys[i][2] if len(keys[i]) > 2 else ease
            return lerp(v0, v1, e((f - f0) / (f1 - f0)) if f1 > f0 else 1.0)
    return keys[-1][1]


def arm_ik(side, target, guess=(40.0, 0.0, 0.0, 60.0)):
    """Coordinate-descent IK for (pitch, out, twist, elbow) so the hand centre reaches target
    (armature space, torso at rest)."""
    sx = 1 if side == "Left" else -1
    S = Vector((sx * 1.0, 0, 3.80))
    E = Vector((sx * 1.5, 0, 3.02))
    Hc = Vector((sx * 1.5, -0.02, 2.0))
    u0, f0 = E - S, Hc - E
    tgt = Vector(target)

    def cost(pp):
        p, o, tw, e = pp
        q1 = world_q(p, -sx * o, sx * tw)
        hand = S + q1 @ u0 + (q1 @ world_q(e, 0, 0)) @ f0
        pen = (min(e, 0) ** 2 + max(e - 140, 0) ** 2) * 1e-2
        return (hand - tgt).length_squared + 2e-6 * (tw * tw + o * o) + pen

    pp, step = list(guess), 16.0
    best = cost(pp)
    while step > 0.02:
        improved = False
        for i in range(4):
            for d in (step, -step):
                trial = pp.copy()
                trial[i] += d
                c = cost(trial)
                if c < best:
                    pp, best, improved = trial, c, True
        if not improved:
            step /= 2
    p, o, tw, e = pp
    return {side + "UpperArm": (p, o, tw), side + "LowerArm": (e, 0.0, 0.0)}, math.sqrt(max(best, 0))


IDLE = {
    "LowerTorso": (0, 0, 0), "UpperTorso": (-5, 0, 0), "Head": (4, 0, 0),
    **sym({"UpperArm": (8, 12, 0), "LowerArm": (28, 0, 0), "Hand": (6, 0, 0),
           "UpperLeg": (15, 5, 0), "LowerLeg": (-30, -3, 0), "Foot": (15, -2, 0)}),
}

seal_l, e1 = arm_ik("Left", (0.30, -0.98, 3.20), (45, -10, 0, 80))
seal_r, e2 = arm_ik("Right", (-0.30, -0.98, 3.20), (45, -10, 0, 80))
SEAL = {**IDLE, "UpperTorso": (-8, 0, 0), "Head": (-8, 0, 0), **seal_l, **seal_r,
        **sym({"Hand": (-10, 0, 0)})}
hip_l, e3 = arm_ik("Left", (1.05, -0.05, 2.45), (-10, 30, 0, 90))
guard_l, e4 = arm_ik("Left", (-0.22, -1.05, 4.00), (70, -30, 0, 100))
guard_r, e5 = arm_ik("Right", (0.22, -1.00, 3.78), (70, -30, 0, 100))
print("IK residuals (studs): seal %.3f %.3f hip %.3f guard %.3f %.3f" % (e1, e2, e3, e4, e5))

LAND = {
    "LowerTorso": (-8, 0, 0), "UpperTorso": (-26, 0, 0), "Head": (24, 0, 0),
    "LeftUpperArm": (52, 16, 0), "LeftLowerArm": (12, 0, 0), "LeftHand": (20, 0, 0),
    "RightUpperArm": (-38, 38, 0), "RightLowerArm": (30, 0, 0), "RightHand": (0, 0, 0),
    "LeftUpperLeg": (78, 12, 0), "LeftLowerLeg": (-118, 0, 0), "LeftFoot": (40, 0, 0),
    "RightUpperLeg": (6, 8, 0), "RightLowerLeg": (-108, 0, 0), "RightFoot": (12, 0, 0),
}
HERO = {
    **IDLE, "UpperTorso": (6, 0, 8), "Head": (12, 0, -6), **hip_l, "LeftHand": (10, 0, 0),
    "RightUpperArm": (162, 12, 0), "RightLowerArm": (12, 0, 0), "RightHand": (0, 0, 0),
    **sym({"UpperLeg": (4, 14, 0), "LowerLeg": (-8, -6, 0), "Foot": (4, -8, 0)}),
}
TADA = {
    **IDLE, "UpperTorso": (2, -6, -8), "Head": (6, 4, 30), "LowerTorso": (0, -3, 0),
    "LeftUpperArm": (22, 78, 0), "LeftLowerArm": (12, 0, 0), "LeftHand": (0, 0, 0),
    "RightUpperArm": (10, 62, 0), "RightLowerArm": (40, 0, 0), "RightHand": (10, 0, 0),
    **sym({"UpperLeg": (10, 10, 0), "LowerLeg": (-20, -6, 0), "Foot": (10, -4, 0)}),
}
GUARD = {
    **IDLE, "LowerTorso": (-6, 0, 0), "UpperTorso": (-14, 0, 0), "Head": (-4, 0, 0),
    **guard_l, **guard_r, **sym({"Hand": (0, 0, 0)}),
    **sym({"UpperLeg": (40, 12, 0), "LowerLeg": (-72, -4, 0), "Foot": (32, -6, 0)}),
}
BURST = {
    **IDLE, "LowerTorso": (0, 0, 0), "UpperTorso": (10, 0, 0), "Head": (16, 0, 0),
    **sym({"UpperArm": (-6, 120, 0), "LowerArm": (14, 0, 0), "Hand": (0, 0, 0),
           "UpperLeg": (6, 16, 0), "LowerLeg": (-10, -8, 0), "Foot": (4, -8, 0)}),
}


def scarf(f, period, waves=1, lift=0.0, amp=4.0, sway=4.0):
    w = 2 * math.pi * waves / period
    out = {}
    for s, sx, ph in (("L", 1, 0.0), ("R", -1, 1.3)):
        for i in range(4):
            a = amp * (0.6 + 0.35 * i) * math.sin(w * f - 0.9 * i + ph)
            y = sway * (0.5 + 0.3 * i) * math.sin(w * f - 0.7 * i + ph + 0.8)
            out[f"Scarf_{s}{i + 1}"] = (-(lift if i == 0 else lift * 0.15) + a, 0.0, y * sx)
    return out


def bump(f, f0, f1, f2, peak=1.0, base=0.0, ease_up=ease_out, ease_dn=smooth):
    return track(f, [(f0, base), (f1, peak, ease_up), (f2, base, ease_dn)])


# --------------------------------------------------------------------------- clips
def clip_idle(f):
    t = 2 * math.pi * f / 120
    pose = dict(IDLE)
    pose["UpperTorso"] = (-5 + 1.5 * math.sin(2 * t), 0, 2 * math.sin(t))
    pose["Head"] = (4 - 1.2 * math.sin(2 * t), 0, 7 * math.sin(t + 0.6))
    for side in ("Left", "Right"):
        pose[side + "UpperArm"] = (8 + 1.5 * math.sin(2 * t), 12 + 2 * math.sin(2 * t + 0.4), 0)
        pose[side + "LowerArm"] = (28 + 3 * math.sin(2 * t), 0, 0)
    pose.update(scarf(f, 120, waves=2, lift=4, amp=4, sway=5))
    return {"pose": pose, "vfx": {
        "VFX_Sigil": {"spin": 360 * f / 120, "loc": (0, 0, 0.08 * math.sin(2 * t))},
        "VFX_Orbit": {"spin": 360 * f / 120, "tilt": 6 * math.sin(t)},
        "VFX_Rune": {"spin": -90 * f / 120},
        "VFX_Core": {"s": 1 + 0.12 * math.sin(2 * t)},
        "VFX_Visor": {"s": 1 + 0.08 * math.sin(2 * t + 1.2)},
    }}


def clip_run(f):
    t = 2 * math.pi * f / 20
    pose = {}
    for side, ph in (("Left", 0.0), ("Right", math.pi)):
        tt = t + ph
        c = math.cos(tt)
        thigh = 5 + 34 * math.sin(tt)
        knee = -(14 + 72 * max(0.0, c) ** 1.5 + 14 * max(0.0, -c))
        pose[side + "UpperLeg"] = (thigh, 4, 0)
        pose[side + "LowerLeg"] = (knee, -2, 0)
        pose[side + "Foot"] = (-(thigh + knee) * 0.85 - 22 * max(0.0, c), 0, 0)
        pose[side + "UpperArm"] = (14 - 48 * math.sin(tt), 16, 0)
        pose[side + "LowerArm"] = (82 - 16 * math.sin(tt), 0, 0)
        pose[side + "Hand"] = (10, 0, 0)
    pose["LowerTorso"] = (0, 0, -8 * math.sin(t))
    pose["UpperTorso"] = (-15, 0, 14 * math.sin(t))
    pose["Head"] = (12, 0, -6 * math.sin(t))
    pose.update(scarf(f, 20, waves=2, lift=32, amp=9, sway=5))
    return {"pose": pose, "lift": 0.07 * (0.5 - 0.5 * math.cos(2 * t)), "vfx": {
        "VFX_Sigil": {"spin": 180 * f / 20, "tilt": 12},
        "VFX_Orbit": {"spin": 120 * f / 20, "tilt": 8},
        "VFX_Rune": {"spin": -45 * f / 20, "s": 0.85},
        "VFX_Core": {"s": 1 + 0.1 * math.sin(2 * t)},
    }}


def clip_spawn(f):
    pose = track(f, [(0, LAND), (14, LAND), (22, mix(LAND, {**LAND, "UpperTorso": (-30, 0, 0)}, 1.0)),
                     (32, HERO), (38, HERO), (45, IDLE)])
    pose = dict(pose)
    pose.update(scarf(f, 45, waves=1, lift=track(f, [(0, 40), (24, 10), (34, 30), (45, 4)]), amp=6, sway=4))
    hs = track(f, [(0, 0.0), (3, 0.0), (11, 1.0, back), (45, 1.0)])
    spin = 360 * f / 45
    return {"pose": pose, "hrn": {"s": max(hs, 1e-4)}, "vfx": {
        "VFX_Pillar": {"s": track(f, [(0, (0.3, 0.3, 0.0)), (4, (1, 1, 1), ease_out), (14, (1, 1, 1)),
                                      (24, (0.0, 0.0, 1.4), ease_in), (45, (0.0, 0.0, 1.4))])},
        "VFX_Burst": {"s": 0.0 if f < 6 or f > 24 else track(f, [(6, 0.2), (22, 3.2, ease_out), (24, 3.5)])},
        "VFX_Rune": {"s": track(f, [(0, 0.0), (8, 0.0), (20, 1.0, back)]), "spin": -2 * f},
        "VFX_Sigil": {"s": track(f, [(0, 0.0), (22, 0.0), (28, 1.25, ease_out), (34, 1.0)]), "spin": spin * 2},
        "VFX_Orbit": {"s": track(f, [(0, 0.0), (16, 0.0), (28, 1.0, back)]), "spin": spin * 1.5},
        "VFX_Core": {"s": bump(f, 10, 14, 22, peak=2.2, base=1.0)},
        "VFX_Visor": {"s": track(f, [(0, 0.0), (24, 0.0), (28, 1.6, ease_out), (36, 1.0)])},
    }}


def clip_plusone(f):
    pose = track(f, [(0, IDLE), (10, SEAL), (18, SEAL), (28, TADA, ease_out), (46, TADA), (64, IDLE)])
    pose = dict(pose)
    if 10 <= f <= 17:
        ut = pose["UpperTorso"]
        pose["UpperTorso"] = (ut[0], ut[1], ut[2] + 1.5 * math.sin(f * 2.5))
    pose.update(scarf(f, 64, waves=2, lift=bump(f, 12, 18, 40, peak=28, base=4), amp=6, sway=5))
    gx = track(f, [(19, (0.0, 0.0, 0.0)), (32, (2.5, 0.35, 0.0)), (52, (2.5, 0.35, 0.0)), (60, (2.5, 0.35, 0.3), ease_in)])
    if f < 15 or f >= 60:
        gs = 0.0
    elif f <= 19:
        gs = track(f, [(15, 0.0), (19, 1.0, back)])
    else:
        gs = track(f, [(19, (1, 1, 1)), (52, (1, 1, 1)), (60, (0.15, 0.15, 1.8), ease_in)])
    if 50 <= f <= 62:
        ps = track(f, [(50, (0.3, 0.3, 0.0)), (54, (0.5, 0.5, 1.0), ease_out), (58, (0.5, 0.5, 1.0)),
                       (62, (0.0, 0.0, 1.2), ease_in)])
    else:
        ps = 0.0
    return {"pose": pose, "hrn": {"loc": track(f, [(18, (0, 0, 0)), (28, (-0.35, 0, 0), ease_out), (46, (-0.35, 0, 0)), (64, (0, 0, 0))])},
            "vfx": {
                "VFX_Ghost": {"s": gs, "loc": gx, "spin": track(f, [(19, 0.0), (32, -20.0)])},
                "VFX_Pillar": {"s": ps, "loc": (2.5, 0.35, 0.0)},
                "VFX_Burst": {"s": 0.0 if f < 15 or f > 26 else track(f, [(15, 0.2), (26, 1.9, ease_out)])},
                "VFX_Core": {"s": track(f, [(0, 1.0), (10, 1.0), (15, 2.6, ease_out), (26, 1.0)])},
                "VFX_Visor": {"s": bump(f, 10, 15, 26, peak=1.6, base=1.0)},
                "VFX_Sigil": {"spin": 720 * f / 64, "loc": (0, 0, bump(f, 12, 18, 28, peak=0.45)),
                              "s": bump(f, 12, 15, 26, peak=1.35, base=1.0)},
                "VFX_Orbit": {"spin": 540 * f / 64, "s": bump(f, 12, 16, 30, peak=1.4, base=1.0)},
                "VFX_Rune": {"spin": -2.5 * f, "s": bump(f, 12, 16, 30, peak=1.25, base=1.0)},
            }}


def clip_merge(f):
    pose = track(f, [(0, IDLE), (10, GUARD), (28, GUARD), (34, BURST, ease_out), (42, BURST), (54, IDLE)])
    pose = dict(pose)
    pose.update(scarf(f, 54, waves=2, lift=track(f, [(0, 4), (14, 20), (24, 50), (36, 30), (54, 4)]), amp=7, sway=8))
    yaw = track(f, [(0, 0.0), (14, 0.0), (28, 360.0)])
    hs = track(f, [(0, 1.0), (14, 1.0), (28, 1.3, ease_in), (40, 1.0, back), (54, 1.0)])
    if f < 14:
        gs = track(f, [(0, 0.0), (4, 0.9, ease_out), (12, 0.55), (14, 0.0)])
    else:
        gs = 0.0
    return {"pose": pose, "hrn": {"yaw": yaw, "s": hs}, "vfx": {
        "VFX_Ghost": {"s": gs, "loc": track(f, [(0, (3.0, 1.4, 0.0)), (12, (0.0, 0.0, 0.0), ease_in)]),
                      "spin": track(f, [(0, 40.0), (12, 0.0)])},
        "VFX_Orbit": {"s": track(f, [(0, 1.0), (12, 0.3, ease_in), (14, 0.3), (20, 1.9, ease_out), (36, 1.0)]),
                      "spin": track(f, [(0, 0.0), (54, 1080.0)], ease=lambda x: clamp01(x))},
        "VFX_Burst": {"s": 0.0 if f < 27 or f > 40 else track(f, [(27, 0.2), (40, 4.4, ease_out)])},
        "VFX_Pillar": {"s": 0.0 if f < 26 or f > 40 else track(f, [(26, (0.3, 0.3, 0.0)), (29, (1.5, 1.5, 1.1), ease_out),
                                                               (40, (0.0, 0.0, 1.5), ease_in)])},
        "VFX_Core": {"s": track(f, [(0, 1.0), (12, 1.6), (26, 1.6), (30, 3.2, ease_out), (42, 1.0)])},
        "VFX_Visor": {"s": bump(f, 26, 30, 40, peak=1.8, base=1.0)},
        "VFX_Sigil": {"spin": 1080 * f / 54, "s": bump(f, 26, 30, 40, peak=1.7, base=1.0)},
        "VFX_Rune": {"spin": -4 * f, "s": track(f, [(0, 1.0), (12, 0.6), (26, 0.6), (34, 1.5, ease_out), (46, 1.0)])},
    }}


CLIPS = [("Idle", 120, clip_idle, True), ("Run", 20, clip_run, True), ("Spawn", 45, clip_spawn, False),
         ("PlusOne", 64, clip_plusone, False), ("Merge", 54, clip_merge, False)]

# --------------------------------------------------------------------------- ghost (seal-pose copy)
apply({"pose": SEAL, "ground": False})
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
posed = bpy.data.meshes.new_from_object(BODY.evaluated_get(dg), depsgraph=dg)
tmp = bpy.data.objects.new("tmp_ghost", posed)
COL.objects.link(tmp)
dec = tmp.modifiers.new("Decimate", "DECIMATE")
dec.ratio = 0.4
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
low = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg), depsgraph=dg)
bpy.data.objects.remove(tmp)
G = MeshBuilder(NAME + "_VFX_Ghost")
gv = [G.bm.verts.new(v.co) for v in low.vertices]
for p in low.polygons:
    try:
        G.bm.faces.new([gv[i] for i in p.vertices])
    except ValueError:
        pass
G.finalize(bone="VFX_Ghost", uv_const=None, color="glow", sharp=180)
for f in G.bm.faces:
    for lp in f.loops:
        lp[G.uv].uv = (0.5, min(max(lp.vert.co.z / 5.6, 0.02), 0.98))
GHOST = G.build(M_GHOST)
apply({"pose": {}, "ground": False})

# --------------------------------------------------------------------------- VFX meshes
VFX_OBJS = [GHOST]

V = MeshBuilder(NAME + "_VFX_Rune")
for i in range(8):
    V.ring(1.55, 1.72, 6, z=0.0, a0=i * 45 + 5, a1=i * 45 + 37, bone="VFX_Rune", at=(0, 0, 0.035))
V.ring(1.88, 1.98, 64, bone="VFX_Rune", at=(0, 0, 0.03))
V.ring(1.18, 1.25, 48, bone="VFX_Rune", at=(0, 0, 0.03))
for i in range(4):
    a = math.radians(i * 90 + 21)
    V.octa(0.10, 0.10, (1.93 * math.cos(a), 1.93 * math.sin(a), 0.06), rot=(90, 0, 0), bone="VFX_Rune")
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Burst")
V.ring(0.78, 1.0, 64, bone="VFX_Burst", at=(0, 0, 0.06))
V.tube(0.98, 0.7, 48, bone="VFX_Burst", at=(0, 0, 0.05), t0=0.35)
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Pillar")
V.tube(1.15, 9.0, 32, bone="VFX_Pillar", t0=0.4)
V.tube(0.40, 9.0, 16, bone="VFX_Pillar", t0=0.3)
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Sigil")
SZ = 6.45
V.box((0.62, 0.12, 0.18), (0, 0, SZ), bevel=0.03, seg=1, bone="VFX_Sigil", uv_const=UVD)
V.box((0.18, 0.12, 0.62), (0, 0, SZ), bevel=0.03, seg=1, bone="VFX_Sigil", uv_const=UVD)
V.ring(0.44, 0.54, 32, region=lambda s, t: UVD, bone="VFX_Sigil", at=(0, 0, SZ), rot=(90, 0, 0), thick=0.08)
for i in range(4):
    a = math.radians(45 + 90 * i)
    V.octa(0.07, 0.13, (0.66 * math.cos(a), 0, SZ + 0.66 * math.sin(a)), rot=(0, -math.degrees(a) + 90, 0), bone="VFX_Sigil")
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Orbit")
for i in range(6):
    a = math.radians(60 * i)
    z = 3.0 + (0.45 if i % 2 == 0 else -0.25)
    r = 1.85
    V.octa(0.09, 0.26, (r * math.cos(a), r * math.sin(a), z), rot=(0, 20, math.degrees(a)), bone="VFX_Orbit")
    # comet tail: arc strip trailing the shard (orbit spins +Z, so the tail sits at smaller angles)
    bm = V.bm
    n = 8
    top, bot = [], []
    for k in range(n + 1):
        aa = a - math.radians(28) * k / n
        hh = 0.07 * (1 - 0.7 * k / n)
        top.append(bm.verts.new((r * math.cos(aa), r * math.sin(aa), z + hh)))
        bot.append(bm.verts.new((r * math.cos(aa), r * math.sin(aa), z - hh)))
    for k in range(n):
        fc = bm.faces.new((bot[k], bot[k + 1], top[k + 1], top[k]))
        for lp, uv in zip(fc.loops, [uvC(0, k / n), uvC(0, (k + 1) / n), uvC(1, (k + 1) / n), uvC(1, k / n)]):
            lp[V.uv].uv = uv
    V.finalize(bone="VFX_Orbit", uv_set=True, sharp=80)
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Core")
V.card(0.8, 0.8, (0, -0.68, 3.48), bone="VFX_Core")
V.card(1.5, 0.06, (0, -0.69, 3.48), bone="VFX_Core")
V.card(0.06, 0.9, (0, -0.69, 3.48), bone="VFX_Core")
VFX_OBJS.append(V.build(M_VFX))

V = MeshBuilder(NAME + "_VFX_Visor")
V.card(1.25, 0.42, (0, -0.75, 4.66), bone="VFX_Visor")
V.card(1.8, 0.07, (0, -0.76, 4.66), bone="VFX_Visor")
VFX_OBJS.append(V.build(M_VFX))

# --------------------------------------------------------------------------- bake clips
arm.animation_data_create()
for clip_name, n, fn, cyclic in CLIPS:
    act = bpy.data.actions.new(clip_name)
    act.use_fake_user = True
    arm.animation_data.action = act
    for f in range(n + 1):
        apply(fn(f))
        for pb in PB:
            rp = "rotation_quaternion" if pb.rotation_mode == "QUATERNION" else "rotation_euler"
            pb.keyframe_insert(rp, frame=f, group=pb.name)
            pb.keyframe_insert("location", frame=f, group=pb.name)
            pb.keyframe_insert("scale", frame=f, group=pb.name)
    act.use_frame_range = True
    act.frame_start, act.frame_end = 0, n
    act.use_cyclic = cyclic
    print(f"baked {clip_name}: {n + 1} frames")

arm.animation_data.action = None
apply({"pose": {}, "ground": False})
scene.frame_start, scene.frame_end = 0, 120
bpy.context.view_layer.update()

# --------------------------------------------------------------------------- export
blend_path = os.path.join(OUT, NAME + ".blend")
glb_path = os.path.join(OUT, NAME + ".glb")
bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)

for ob in bpy.data.objects:
    ob.select_set(False)
arm.select_set(True)
BODY.select_set(True)
for ob in VFX_OBJS:
    ob.select_set(True)
bpy.context.view_layer.objects.active = arm

kw = dict(
    filepath=glb_path, export_format="GLB", use_selection=True, export_yup=True, export_apply=False,
    export_materials="EXPORT", export_image_format="AUTO", export_skins=True, export_all_influences=False,
    export_influence_nb=4, export_animations=True, export_animation_mode="ACTIONS",
    export_anim_single_armature=True, export_reset_pose_bones=True, export_force_sampling=True,
    export_frame_step=1, export_optimize_animation_size=False, export_anim_slide_to_zero=True,
    export_def_bones=False, export_morph=False, export_cameras=False, export_lights=False, export_extras=False,
)
dropped = []
while True:
    try:
        bpy.ops.export_scene.gltf(**kw)
        break
    except TypeError as exc:
        m = re.search(r'keyword "(\w+)" unrecognized', str(exc))
        if not m:
            raise
        dropped.append(m.group(1))
        kw.pop(m.group(1))
print("exporter dropped unknown keywords:", dropped)


# --------------------------------------------------------------------------- validate
def inspect_glb(path):
    with open(path, "rb") as fh:
        data = fh.read()
    clen, _ = struct.unpack_from("<II", data, 12)
    js = json.loads(data[20:20 + clen])
    acc = js["accessors"]
    tris, attrs = {}, {}
    for m in js["meshes"]:
        tris[m["name"]] = sum(acc[p["indices"]]["count"] // 3 for p in m["primitives"])
        attrs[m["name"]] = sorted(m["primitives"][0]["attributes"].keys())
    anims = [{"name": a["name"], "channels": len(a["channels"]),
              "seconds": round(max(acc[s["input"]]["max"][0] for s in a["samplers"]), 3)}
             for a in js.get("animations", [])]
    skins = js.get("skins", [])
    skinned = [n.get("name") for n in js["nodes"] if "mesh" in n and "skin" in n]
    skin = skins[0] if skins else {"joints": []}
    return {
        "skins": len(skins), "skinned_meshes": skinned,
        "bytes": len(data), "tris": tris, "total_tris": sum(tris.values()), "attributes": attrs,
        "materials": [{"name": m["name"], "alpha": m.get("alphaMode", "OPAQUE")} for m in js.get("materials", [])],
        "images": len(js.get("images", [])), "animations": anims,
        "joints": [js["nodes"][j]["name"] for j in skin["joints"]],
    }


report = inspect_glb(glb_path)
report["ik_residuals"] = [round(x, 3) for x in (e1, e2, e3, e4, e5)]
with open(os.path.join(OUT, NAME + ".report.json"), "w") as fh:
    json.dump(report, fh, indent=1)
print("REPORT", json.dumps({k: v for k, v in report.items() if k != "joints"}))
print("JOINTS", len(report["joints"]), report["joints"])
