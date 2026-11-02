# 330 offline composition mock-ups: one still per variant at its release beat (tR + 0.12 s), rendered with a small pinhole
# compositor from the stage textures, using the SAME camera formulas, set dimensions and VFX sizes as MVPStage330.lua.
# It is a layout/colour/depth check, NOT a Roblox render: no engine lighting, the actor is a plain grey R6 stand-in posed by
# hand (the real poses come from MVPClips330), particles are hand-placed at their expected positions for that instant.
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TEXD = os.path.join(HERE, "..", "textures")
T314 = os.path.join(HERE, "..", "..", "..", "MVP 314", "source", "textures")
W, Hh = 1280, 720
PT, H, s = 3.4, 5.2, 1.0
INK, DEEPER, FRAME, STRIPE = (20, 22, 30), (14, 16, 24), (40, 44, 58), (62, 66, 82)
CYAN, GOLD = (0, 215, 255), (255, 200, 60)


def tex(name, folder=TEXD):
    return Image.open(os.path.join(folder, name)).convert("RGBA")


TX = {k: tex("mvp330_%s.png" % k) for k in ("crowd", "lightrig", "shaft", "emblem", "emblemring", "haze", "gloss", "reflect",
                                             "speedlines", "crater", "swirl", "shimmer", "bokeh")}
for k, f in (("flare", "mvp314_flare.png"), ("ring", "mvp314_ring.png"), ("ray", "mvp314_ray_c.png"), ("column", "mvp314_column_c.png"),
             ("spark", "mvp314_spark_b.png"), ("star", "mvp314_star.png"), ("wisp", "mvp314_wisp.png"), ("dust", "mvp314_dust.png")):
    TX[k] = tex(f, T314)
SOLID = Image.new("RGBA", (8, 8), (255, 255, 255, 255))


def smooth(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(a, b, t): return smooth((t - a) / (b - a))


class Cam:
    def __init__(self, pos, aim, fov, side=0.0):
        L = np.array(aim, float) - np.array(pos, float); L /= np.linalg.norm(L)
        R = np.cross(L, [0, 1, 0]); R /= np.linalg.norm(R); U = np.cross(R, L)
        self.p = np.array(pos, float) + R * side; self.R, self.U, self.L = R, U, L
        self.f = (Hh / 2) / math.tan(math.radians(fov) / 2)

    def proj(self, p):
        d = np.array(p, float) - self.p
        z = d @ self.L
        return np.array([W / 2 + self.f * (d @ self.R) / max(z, 1e-3), Hh / 2 - self.f * (d @ self.U) / max(z, 1e-3)]), z


def shot(yaw, dist, height, aim, side=0.0, fov=40):
    y = math.radians(yaw)
    pos = (aim[0] + math.sin(y) * dist, height, aim[2] - math.cos(y) * dist)
    return Cam(pos, aim, fov, side)


class Frame:
    def __init__(self):
        self.a = np.zeros((Hh, W, 3)); self.a[:] = np.array([6, 7, 11]) / 255

    def comp(self, layer, add=False, mul=1.0):
        L = np.asarray(layer, float) / 255
        rgb, al = L[..., :3], L[..., 3:4] * mul
        if add: self.a += rgb * al
        else: self.a = self.a * (1 - al) + rgb * al


def tinted(img, tint, alpha=1.0, vgrad=None):
    a = np.asarray(img, float).copy()
    a[..., :3] *= np.array(tint, float)[None, None, :] / 255
    a[..., 3] *= alpha
    if vgrad is not None:
        a[..., 3] *= np.linspace(vgrad[0], vgrad[1], a.shape[0])[:, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def warp(fr, img, scr, add, mask=False, mul=1.0):
    w, h = img.size
    xs, ys = [p[0] for p in scr], [p[1] for p in scr]
    if max(xs) < -50 or min(xs) > W + 50 or max(ys) < -50 or min(ys) > Hh + 50: return
    try: c = coeffs(scr, [(0, 0), (w, 0), (w, h), (0, h)])
    except np.linalg.LinAlgError: return
    layer = img.transform((W, Hh), Image.PERSPECTIVE, c, Image.BILINEAR)
    if mask:
        m = Image.new("L", (W, Hh), 0); ImageDraw.Draw(m).polygon([tuple(p) for p in scr], fill=255)
        layer.putalpha(Image.fromarray((np.asarray(layer)[..., 3] * (np.asarray(m) / 255)).astype(np.uint8)))
    fr.comp(layer, add, mul)


def quad3(fr, cam, img, corners, add=False, n=1, mul=1.0):
    """corners: TL, TR, BR, BL in world; texture (0,0) at TL."""
    c = [np.array(p, float) for p in corners]
    w, h = img.size
    for i in range(n):
        for j in range(n):
            u0, u1, v0, v1 = i / n, (i + 1) / n, j / n, (j + 1) / n
            def P(u, v): return (c[0] * (1 - u) + c[1] * u) * (1 - v) + (c[3] * (1 - u) + c[2] * u) * v
            pts = [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]
            pr = [cam.proj(p) for p in pts]
            if min(z for _, z in pr) < .5: continue
            sub = img.crop((int(u0 * w), int(v0 * h), max(int(u0 * w) + 1, int(u1 * w)), max(int(v0 * h) + 1, int(v1 * h))))
            warp(fr, sub, [p for p, _ in pr], add, mask=False, mul=mul)


def card(fr, cam, img, angle, r, y, w, h, add=False, mul=1.0):
    a = math.radians(angle); cx, cz = math.sin(a) * r, math.cos(a) * r
    rx, rz = math.cos(a), -math.sin(a)  # right vector as seen from the centre
    hw, hh = w / 2, h / 2
    quad3(fr, cam, img, [(cx - rx * hw, y + hh, cz - rz * hw), (cx + rx * hw, y + hh, cz + rz * hw),
                         (cx + rx * hw, y - hh, cz + rz * hw), (cx - rx * hw, y - hh, cz - rz * hw)], add, 1, mul)


def floorquad(fr, cam, img, cx, cz, size, y=0.0, add=False, n=1, mul=1.0, rot=0.0):
    hs = size / 2; ca, sa = math.cos(rot), math.sin(rot)
    def P(dx, dz): return (cx + dx * ca - dz * sa, y, cz + dx * sa + dz * ca)
    quad3(fr, cam, img, [P(-hs, hs), P(hs, hs), P(hs, -hs), P(-hs, -hs)], add, n, mul)


def beam(fr, cam, img, p0, p1, w0, w1, tint, alpha=1.0, vgrad=None, add=True):
    (s0, z0), (s1, z1) = cam.proj(p0), cam.proj(p1)
    if z0 < .5 or z1 < .5: return
    d = s1 - s0; L = np.linalg.norm(d)
    if L < 1: return
    n = np.array([-d[1], d[0]]) / L
    h0, h1 = cam.f * w0 / 2 / z0, cam.f * w1 / 2 / z1
    warp(fr, tinted(img, tint, alpha, vgrad), [s0 - n * h0, s0 + n * h0, s1 + n * h1, s1 - n * h1], add)


def sprite(fr, cam, img, p, size, tint, alpha=1.0, rot=0.0, add=True):
    sp, z = cam.proj(p)
    if z < .5: return
    px = cam.f * size / z
    if px < 1 or px > 3000: return
    im = tinted(img, tint, alpha).resize((max(1, int(px)), max(1, int(px))), Image.BILINEAR)
    if rot: im = im.rotate(rot, Image.BILINEAR, expand=True)
    layer = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); layer.paste(im, (int(sp[0] - im.width / 2), int(sp[1] - im.height / 2)), im)
    fr.comp(layer, add)


def poly(fr, cam, pts3, color, alpha=1.0, add=False):
    pr = [cam.proj(p) for p in pts3]
    if min(z for _, z in pr) < .5: return
    layer = Image.new("RGBA", (W, Hh), (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon([tuple(p) for p, _ in pr], fill=tuple(int(c) for c in color) + (int(255 * alpha),))
    fr.comp(layer, add)


def cylinder(fr, cam, r, y0, y1, color, seg=48):
    pts = [(math.sin(2 * math.pi * k / seg) * r, math.cos(2 * math.pi * k / seg) * r) for k in range(seg)]
    faces = []
    for k in range(seg):
        (x0, z0), (x1, z1) = pts[k], pts[(k + 1) % seg]
        nrm = np.array([(x0 + x1) / 2, 0, (z0 + z1) / 2]); nrm /= np.linalg.norm(nrm)
        mid = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
        if (cam.p - mid) @ nrm > 0:
            shade = .55 + .45 * max(0, nrm @ np.array([0, 0, -1]))
            faces.append(((mid - cam.p) @ cam.L, [(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)], shade))
    for _, f, sh in sorted(faces, key=lambda q: -q[0]): poly(fr, cam, f, np.array(color) * sh)
    poly(fr, cam, [(x, y1, z) for x, z in pts], np.array(color) * 1.15)


def rotx(a): c, s_ = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s_], [0, s_, c]])
def rotz(a): c, s_ = math.cos(a), math.sin(a); return np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]])


def r6(fr, cam, pose, col, flat=None):
    """plain grey R6 stand-in facing -Z. pose: dict limb -> (pitch deg, roll deg) about the shoulder/hip pivot."""
    base = PT
    parts = [("Torso", (0, base + 3, 0), (2, 2, 1), None, None), ("Head", (0, base + 4.6, 0), (1.2, 1.2, 1.2), None, None)]
    for name, px, py, sx in (("RArm", 1.5, base + 4, 1), ("LArm", -1.5, base + 4, -1), ("RLeg", .5, base + 2, 1), ("LLeg", -.5, base + 2, -1)):
        parts.append((name, (px, py, 0), (1, 2, 1), pose.get(name, (0, 0)), sx))
    faces = []
    key = np.array([.2, .6, -.77]); key /= np.linalg.norm(key)
    for name, c, size, rotp, sx in parts:
        hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
        corners = np.array([[x, y, z] for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)])
        Rm = np.eye(3); offs = np.zeros(3)
        if rotp:
            Rm = rotz(math.radians(rotp[1]) * sx) @ rotx(math.radians(rotp[0]))
            corners = corners + np.array([0, -1, 0]); offs = np.array([0, 0, 0])  # limb hangs from its pivot
        if name in ("RArm", "LArm"): corners[:, 0] += 0  # pivot at the shoulder top
        world = (Rm @ corners.T).T + np.array(c) + offs
        if rotp: world += np.array([0, 1, 0]) * 0 + np.array([0, 0, 0])
        idx = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        for f in idx:
            pts = world[list(f)]
            nrm = np.cross(pts[1] - pts[0], pts[2] - pts[0]); nrm /= np.linalg.norm(nrm) + 1e-9
            ctr = pts.mean(0)
            if nrm @ (ctr - np.array([c[0], c[1], c[2]])) < 0: nrm = -nrm
            if (cam.p - ctr) @ nrm <= 0: continue
            sh = .32 + .68 * max(0, nrm @ key)
            rim = max(0, nrm @ np.array([0, .3, .95])) * .9
            colr = np.array([150, 156, 170]) * sh + np.array(col) * rim * .8
            faces.append(((ctr - cam.p) @ cam.L, pts, np.clip(colr if flat is None else np.array(flat, float), 0, 255)))
    for _, pts, colr in sorted(faces, key=lambda q: -q[0]): poly(fr, cam, [tuple(p) for p in pts], colr)


def arena(fr, cam, col, t, tL, tR, dropIn=True):
    # backdrop cards, far -> near
    on0, gap = (tL - .02, .06) if dropIn else (.15, .22)
    for i in range(-2, 3):
        ton = on0 + abs(i) * gap; v = .82 * (1 - ramp(ton, ton + .12, t))
        card(fr, cam, tinted(TX["lightrig"], (255, 240, 215), 1 - v), i * 36, 150, 58, 74, 18, add=True, mul=1.5)
    gcol = tuple(np.array(col) * .4 + np.array([80, 110, 200]) * .6)
    glowV = (.8 if t < tL else .8 - .45 * ramp(tL, tL + .4, t)) if dropIn else .8 - .45 * ramp(.1, 1, t)
    for i in range(-2, 3): card(fr, cam, tinted(TX["haze"], gcol, 1 - glowV), i * 36, 138, 24, 82, 40, add=True, mul=1.4)
    cc = (78, 92, 130)
    for i in range(-2, 4): card(fr, cam, tinted(TX["crowd"], tuple(np.array(cc) * .75)), i * 28 - 14, 124, 27, 64, 17)
    for i in range(-3, 4): card(fr, cam, tinted(TX["crowd"], cc), i * 28, 112, 12, 58, 16, mul=1.0)
    rng = random.Random(int(t * 100))
    for k in range(10):  # crowd camera flashes at this instant
        a = math.radians(rng.uniform(-70, 70)); r = 114
        sprite(fr, cam, TX["star"], (math.sin(a) * r, rng.uniform(10, 27), math.cos(a) * r), 1.6, (255, 250, 240), 1)
    # shafts and their floor pools
    for i, a in enumerate((-72, -36, 36, 72), 1):
        src = (math.sin(math.radians(a)) * 148, 56, math.cos(math.radians(a)) * 148)
        R = 14 + (i % 2) * 12; ang = math.radians(a * .35) + .32 * math.sin(t * .5 + i * 1.7)
        dst = (math.sin(ang) * R, .2, -math.cos(ang) * R * .6 + 6)
        c = col if i % 2 == 1 else (200, 220, 255)
        v = ramp(on0 + (2 if abs(a) > 40 else 1) * gap, on0 + (2 if abs(a) > 40 else 1) * gap + .25, t)
        beam(fr, cam, TX["shaft"], src, dst, 4, 26, c, 1, (.42 * v, .12 * v))
    # floor + gloss + rings (subdivided so tiles behind the lens are skipped)
    floorquad(fr, cam, tinted(SOLID, INK), 0, 0, 212, -0.0, n=10)
    floorquad(fr, cam, tinted(TX["gloss"], (150, 175, 230), .5 * .8), 0, 0, 200, .03, add=True, n=10)
    floorquad(fr, cam, tinted(TX["ring"], CYAN, .18), 0, 0, 58, .04, add=True, n=6)
    for i, a in enumerate((-72, -36, 36, 72), 1):
        R = 14 + (i % 2) * 12; ang = math.radians(a * .35) + .32 * math.sin(t * .5 + i * 1.7)
        floorquad(fr, cam, tinted(TX["flare"], col if i % 2 == 1 else (200, 220, 255), .28), math.sin(ang) * R, -math.cos(ang) * R * .6 + 6, 14, .05, add=True, n=2)
    # barrier + LED strips (geometry)
    for k in range(24):
        a0, a1 = math.radians(k * 15 - 7.5), math.radians(k * 15 + 7.5)
        p = [(math.sin(a0) * 104, 3, math.cos(a0) * 104), (math.sin(a1) * 104, 3, math.cos(a1) * 104), (math.sin(a1) * 104, 0, math.cos(a1) * 104), (math.sin(a0) * 104, 0, math.cos(a0) * 104)]
        if all(cam.proj(q)[1] > .5 for q in p):
            poly(fr, cam, p, DEEPER)
            led = col if k % 3 == 0 else CYAN
            poly(fr, cam, [(q[0], 3.1, q[2]) for q in p[:2]] + [(q[0], 2.9, q[2]) for q in p[1::-1]], led, .65, add=True)
    # bokeh + haze
    rng = random.Random(7)
    for k in range(9): sprite(fr, cam, TX["bokeh"], (rng.uniform(-75, 75), rng.uniform(14, 40), 100), rng.uniform(1.5, 3.2), col if k % 2 else GOLD, .35)
    for i, (a, r, y) in enumerate(((-40, 66, 5), (12, 78, 6.5), (48, 70, 4.5), (-12, 88, 8))):
        card(fr, cam, tinted(TX["haze"], (120, 140, 190), .45), a, r, y, 92, 14, mul=.9)


def emblem(fr, cam, col, e):
    e *= .6
    hero = np.array([0, PT + H * .6, 0]); away = hero - cam.p; away[1] = 0; away /= np.linalg.norm(away)
    c = hero + away * 46 + np.array([0, 5, 0]); rt = np.cross([0, 1, 0], -away); rt /= np.linalg.norm(rt); up = np.array([0, 1, 0])
    def q(h): return [c - rt * h + up * h, c + rt * h + up * h, c + rt * h - up * h, c - rt * h - up * h]
    quad3(fr, cam, tinted(TX["emblem"], col, e), q(12), add=True, mul=1.6)
    rc = tuple(np.array(col) * .7 + np.array(CYAN) * .3)
    quad3(fr, cam, tinted(TX["emblemring"].rotate(-35), rc, e * .8), q(15), add=True, mul=1.6)


def rays(fr, cam, col, strength, t):
    hero = np.array([0, PT + H * .6, 0]); away = hero - cam.p; away[1] = 0; away /= np.linalg.norm(away)
    hub = hero + away * 7
    fwd = -away; right = np.cross([0, 1, 0], fwd); right /= np.linalg.norm(right)
    for i in range(1, 13):
        a = math.radians(i * 30 + (i % 2) * 9) + t * .12; L = 52 if i % 2 == 0 else 70
        end = hub + right * math.cos(a) * L + np.array([0, 1, 0]) * math.sin(a) * L + away * 26
        beam(fr, cam, TX["ray"], hub, end, .8, 9 if i % 2 == 0 else 14, CYAN if i % 3 == 0 else col, 1.6, (strength * .85, 0))


def podium(fr, cam, col):
    cylinder(fr, cam, 7.56, 1.44, 1.56, CYAN); cylinder(fr, cam, 7.5, 0, 1.6, DEEPER)
    cylinder(fr, cam, 6.05, 2.83, 2.93, col); cylinder(fr, cam, 6, 1.6, 3.0, FRAME)
    cylinder(fr, cam, 5, 3.0, 3.4, STRIPE)


def post(fr, banner_u, col):
    img = np.clip(fr.a, 0, 1)
    bright = np.clip(img - .7, 0, 1)
    bl = np.asarray(Image.fromarray((bright * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), float) / 255
    img = np.clip(img * 1.0 + bl * .55, 0, 1)
    out = Image.fromarray((img * 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    bars = int(Hh * .1); d.rectangle([0, 0, W, bars], fill=0); d.rectangle([0, Hh - bars, W, Hh], fill=0)
    if banner_u > 0:  # stand-in for the Arcade310 name card wipe (UI is unchanged from 314; not part of this pass)
        x0, y1 = 45, Hh - bars - 14; wpx = int(596 * .78 * banner_u)
        d.rectangle([x0 + 25, y1 - 180, x0 + 25 + wpx, y1 - 25], fill=(18, 20, 28))
        d.text((x0 + 32, y1 - 172), "[name card wipe: Arcade310 kit]", fill=(140, 140, 150))
    return out


def burst(fr, cam, col, hot, k, centre, n=34, speed=24, seed=1):
    rng = random.Random(seed)
    layer = Image.new("RGBA", (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for i in range(n):
        v = np.array([rng.gauss(0, 1) for _ in range(3)]); v /= np.linalg.norm(v)
        r0, r1 = speed * k * .6, speed * k
        a, za = cam.proj(np.array(centre) + v * r0); b, zb = cam.proj(np.array(centre) + v * r1)
        if za > .5 and zb > .5: d.line([tuple(a), tuple(b)], fill=tuple(int(c) for c in hot) + (230,), width=2)
    fr.comp(layer.filter(ImageFilter.GaussianBlur(.6)), add=True)


POSES = {  # stand-in release poses (pitch forward +, roll outward +), degrees
    "V1": {"RArm": (0, 170), "LArm": (0, 25), "RLeg": (0, 8), "LLeg": (0, 8)},
    "V2": {"RArm": (-10, 110), "LArm": (-10, 110), "RLeg": (0, 18), "LLeg": (0, 18)},
    "V3": {"RArm": (95, 8), "LArm": (30, 20), "RLeg": (-8, 6), "LLeg": (12, 4)},
    "V4": {"RArm": (20, 135), "LArm": (20, 135), "RLeg": (0, 14), "LLeg": (0, 14)},
    "V5": {"RArm": (-15, 35), "LArm": (-15, 35), "RLeg": (0, 6), "LLeg": (0, 6)},
}
COLS = {"V1": (80, 150, 255), "V2": (90, 205, 70), "V3": (225, 40, 55), "V4": (255, 185, 55), "V5": (170, 95, 255)}
META = {"V1": (.55, .55, 1.9, 2.2, 3.5, .1), "V2": (.6, .6, 1.95, 2.3, 3.6, .12), "V3": (.7, .7, 1.8, 2.1, 3.4, .06),
        "V4": (.5, .5, 1.3, 2.6, 3.7, 0), "V5": (.45, .45, 2.0, 2.4, 3.6, 0)}  # land, impact, coil, release, hold, hit-stop (placeholders)
END = 5.6


def camera_for(vid, t, tL, tI, tC, tR, tH, hs):
    hk = H / 5.2; torso = (0, PT + H * .55, 0)
    if vid == "V1":
        c2 = tR - .25; a = ramp(tH - .3, END, t); u = ramp(c2, END, t)
        return shot(-32 + 20 * a, (3.25 - .2 * u) * H, PT + H * (.22 + .3 * a), (0, PT + H * .55, 0), -H * .3 * (1 - .5 * a), 43 - 5 * u)
    if vid == "V2":
        c2 = tR - .2; a = ramp(tH - .3, END, t); u = ramp(c2, END, t)
        return shot(-26 + 14 * a, (3.7 - .45 * u) * H, PT + H * (.18 + .22 * a), (0, PT + H * .6, 0), -H * .25 * (1 - .5 * a), 48 - 4 * u)
    if vid == "V3":
        c2 = tR - .3; a = ramp(tH - .3, END, t); u = ramp(c2, END, t)
        return shot(-10 + 6 * a, (2.9 - .25 * u) * H, PT + H * (.5 + .05 * a), (0, PT + H * .58, 0), -H * .18, 42 - 3 * u)
    if vid == "V4":
        c2 = tR - .06; a = ramp(tH - .3, END, t); u = ramp(c2, END, t)
        return shot(-16 + 8 * a, (3.8 - .35 * u) * H, PT + H * (.3 + .15 * a), (0, PT + H * .55, 0), 0, 50 - 4 * u)
    c1 = tR - .3; a = ramp(tH - .3, END, t); u = ramp(c1, END, t)
    return shot(-30 + 16 * a, (3.1 - .3 * u) * H, PT + H * (.2 + .25 * a), (0, PT + H * .58, 0), -H * .25 * (1 - .5 * a), 42 - 4 * u)


def render(vid, dt=.12, fx=True, tag=""):
    tL, tI, tC, tR, tH, hs = META[vid]
    tI2 = tI; sv = lambda x: x if x <= tI else x + hs
    tL, tC, tR, tH = sv(tL), sv(tC), sv(tR), sv(tH)
    t = tR + dt
    col = COLS[vid]; hot = tuple(np.array(col) * .55 + 255 * .45)
    cam = camera_for(vid, t, tL, tI2, tC, tR, tH, hs)
    fr = Frame()
    arena(fr, cam, col, t, tL, tR, dropIn=vid != "V5")
    torso = (0, PT + H * .55, 0)
    e = .7 + .25 * math.exp(-(t - tR) * 4)
    emblem(fr, cam, col, e)
    if fx: rays(fr, cam, col, .55 + .6 * math.exp(-(t - tR) * 4), t)
    podium(fr, cam, col)
    floorquad(fr, cam, tinted(TX["flare"], col, .25), 0, 0, 10, PT + .02, add=True, n=2)
    away = np.array([0, 0, 0]) - cam.p; away[1] = 0; away /= np.linalg.norm(away)
    floorquad(fr, cam, tinted(TX["reflect"].resize((128, 128 * 9 // 3)), col, .3), 0, 0, 9, PT + .025, add=True, n=2, rot=math.atan2(away[0], away[2]))
    if fx:
        if vid == "V2":
            floorquad(fr, cam, tinted(TX["crater"], col, .12), 0, 0, 9, PT + .03, add=True, n=2)
        if vid == "V4":
            k = dt / .55; wc = 4.6 * 1.3 * (1 - k) ** 1.4
            beam(fr, cam, TX["ray"], (0, PT, 0), (0, PT + 46, 0), wc * 2.6, wc * 1.6, col, .55, (1, 1))
            floorquad(fr, cam, tinted(TX["ring"], col, .35 + .0), 0, 0, 9.4, PT + .035, add=True, n=2)
        if vid == "V5":
            beam(fr, cam, TX["shimmer"], (0, PT, 2.2), (0, PT + H * 1.25, 2.2), 7, 8, tuple(np.array(col) * .5 + np.array([255, 170, 90]) * .5), .22 * .85, (1, 1), add=True)
    r6(fr, cam, POSES[vid], col if fx else (0, 0, 0))
    if fx:
        # shared release: chest flare, halo ring, radial sparks, aura wisps, embers
        k = dt / .22
        sprite(fr, cam, TX["flare"], (0, torso[1] + .4, -.6), 2 + 4 * min(1, k / .3) if vid != "V3" else 0.01, hot, max(0, 1 - k))
        sz = 1 + 4 * min(1, (dt / .45) / .4)
        quad3(fr, cam, tinted(TX["ring"], hot, .8), [(-sz / 2, torso[1], sz / 2), (sz / 2, torso[1], sz / 2), (sz / 2, torso[1], -sz / 2), (-sz / 2, torso[1], -sz / 2)], add=True)
        burst(fr, cam, col, hot, dt, (0, torso[1] + .4, 0), n=34 if vid != "V3" else 20, speed=24)
        rng = random.Random(3)
        for i in range(10): sprite(fr, cam, TX["wisp"], (rng.uniform(-1.2, 1.2), rng.uniform(PT + 1.5, PT + 5.5), rng.uniform(-.7, .7)), rng.uniform(.7, 1.2), col, .45, rng.uniform(-10, 10))
        for i in range(16): sprite(fr, cam, TX["spark"], (rng.uniform(-5, 5), rng.uniform(PT, PT + 7), rng.uniform(-5, 5)), .3, GOLD, .8)
        if vid == "V1":
            pass  # the lightning, impact frame and rings belong to the landing (see the impact-frame still)
        if vid == "V2":
            for j, d0 in enumerate((0, .09)):
                u = (dt - d0) / .45
                if u > 0: sprite(fr, cam, TX["ring"], (0, PT + H * .85, -.3), 1.5 + 12.5 * u, hot, (1 - u) * .75)
        if vid == "V3":
            sprite(fr, cam, TX["flare"], (1.5, PT + 3.6, -2.05), 2.4, hot, .9)
            for i in range(14): sprite(fr, cam, TX["star"], (rng.uniform(-2, 2), torso[1] + rng.uniform(-1.5, 2), rng.uniform(-2, 1)), .7, (255, 255, 255), .9, rng.uniform(0, 90))
        if vid == "V4":
            u = dt / .45; sz = 2 + 16 * min(1, u / .35)
            sprite(fr, cam, TX["ring"], (0, torso[1], -.5), sz, hot, .9 * (1 - u))
            floorquad(fr, cam, tinted(TX["ring"], hot, .55), 0, 0, 9.6 + 10.4 * (dt / .75) / .4, .15, add=True, n=4)
        if vid == "V5":
            sprite(fr, cam, TX["dust"].crop((0, 0, 256, 256)), (.5, PT + .4, -.3), 1.4, (150, 154, 168), .35, add=False)
    out = post(fr, ramp(tR + .05, tR + .4, t), col)
    name = "%s%s release %.2fs.jpg" % (vid, tag, t)
    out.save(os.path.join(HERE, name), quality=88)
    return name, cam


def render_v1_impact():
    """V1 impact frame (tI + 0.05): grey world, hero-tint silhouette, black speed lines; no white anywhere."""
    tL, tI, tC, tR, tH, hs = META["V1"]
    t = tI + .05; col = COLS["V1"]; hot = tuple(np.array(col) * .55 + 255 * .45)
    u = t / (tI + hs + .45)
    cam = shot(-22, (16 - 2.5 * smooth(u)), PT + .8, (0, PT + H * .42, 0), 0, 54 - 4 * u)
    fr = Frame(); arena(fr, cam, col, t, tL, tR)
    podium(fr, cam, col)
    hero = np.array([0, PT + H * .6, 0]); away = hero - cam.p; away[1] = 0; away /= np.linalg.norm(away)
    hub = hero + away * 7
    rt = np.cross([0, 1, 0], -away); rt /= np.linalg.norm(rt); up = np.array([0, 1, 0])
    sl = np.asarray(TX["speedlines"], float).copy(); sl[..., :3] *= np.array(hot)[None, None, :] / 255; sl[..., 3] *= .7  # hero-tint lines, 70%
    quad3(fr, cam, Image.fromarray(sl.astype(np.uint8), "RGBA"), [hub - rt * 20 + up * 20, hub + rt * 20 + up * 20, hub + rt * 20 - up * 20, hub - rt * 20 - up * 20], add=True)
    g = fr.a.mean(axis=2, keepdims=True); fr.a = np.clip((g - .5) * 1.45 + .5 - .15, 0, 1) * np.ones((1, 1, 3))  # ColorCorrection: sat -1, contrast .45, brightness -.15
    # crouched landing silhouette filled with the hot tint (Highlight fill drawn after the grade)
    r6(fr, cam, {"RArm": (60, 30), "LArm": (-20, 40), "RLeg": (70, 10), "LLeg": (-30, 5)}, (0, 0, 0), flat=hot)
    lay = np.asarray(Image.new("RGBA", (W, Hh)), float)
    out = post(fr, 0, col)
    a = np.asarray(out, float)
    out.save(os.path.join(HERE, "V1 impact frame %.2fs.jpg" % t), quality=88)


if __name__ == "__main__":
    names = []
    for v in ("V1", "V2", "V3", "V4", "V5"):
        n, cam = render(v); names.append(n); print("wrote", n, "cam", np.round(cam.p, 1))
    render("V4", fx=False, tag=" effects-off")
    render_v1_impact()
    # contact sheet
    ims = [Image.open(os.path.join(HERE, n)).resize((640, 360)) for n in names]
    sheet = Image.new("RGB", (1280, 1080));
    for i, im in enumerate(ims): sheet.paste(im, ((i % 2) * 640, (i // 2) * 360))
    sheet.save(os.path.join(HERE, "contact sheet release beats.jpg"), quality=85)
    print("done")
