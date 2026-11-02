# 330: MVP stage/backdrop + per-variant VFX textures. White/grey on transparent (tinted in Roblox with Color/ImageColor3).
# No text, letters, digits, logos or symbols with outside meaning anywhere (ToS warning history). Deterministic seeds.
# Beam/Trail strips (shaft, reflect, shimmer) are authored TALL: Roblox runs Beam textures down the image's vertical axis,
# top = Attachment0 (measured in Studio for 314).
import numpy as np, math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures")
os.makedirs(OUT, exist_ok=True)


def save(name, a, grey=None):
    """a = alpha (0..1); grey = luminance (0..1, default white)."""
    h, w = a.shape
    rgba = np.zeros((h, w, 4))
    rgba[..., :3] = 1.0 if grey is None else np.clip(grey, 0, 1)[..., None]
    rgba[..., 3] = np.clip(a, 0, 1)
    Image.fromarray((rgba * 255 + .5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name))


def grid(h, w=None):
    w = w or h
    y, x = np.mgrid[0:h, 0:w]
    return (x + .5) / w * 2 - 1, (y + .5) / h * 2 - 1


def noise_wrap(h, w, cells_x, cells_y, seed, wrap_x=True, wrap_y=False):
    """bicubic value noise; periodic in x (and/or y) so cards tile."""
    r = np.random.default_rng(seed)
    g = r.random((cells_y, cells_x))
    reps = (3 if wrap_y else 1, 3 if wrap_x else 1)
    big = np.tile(g, reps)
    img = Image.fromarray((big * 255).astype(np.uint8)).resize((w * reps[1], h * reps[0]), Image.BICUBIC)
    a = np.asarray(img, float) / 255
    y0 = h if wrap_y else 0
    x0 = w if wrap_x else 0
    return a[y0:y0 + h, x0:x0 + w]


def fbm_wrap(h, w, seed, octaves=4, base=4, wrap_y=False):
    t = np.zeros((h, w)); amp = 1; s = 0
    for o in range(octaves):
        c = base * 2 ** o
        t += amp * noise_wrap(h, w, c * 2, max(2, c // (1 if wrap_y else 2)), seed + o, True, wrap_y); s += amp; amp *= .5
    return t / s


# 1 crowd: three tiers of head/shoulder silhouettes, some raised arms, tile horizontally. Front row darkest (grey 0.10),
#   back rows lighter (atmospheric depth). A faint top rim catches the stage light. Alpha is solid inside the figures.
def crowd():
    W, H, S = 1024, 256, 2
    a = Image.new("L", (W * S, H * S), 0); g = Image.new("L", (W * S, H * S), 0)
    da, dg = ImageDraw.Draw(a), ImageDraw.Draw(g)
    rng = random.Random(330)
    rows = [(112, 8.0, 92), (164, 10.0, 58), (218, 12.5, 28)]  # (shoulder y, head radius, grey) back -> front
    for (sy, hr, gv) in rows:
        x = rng.uniform(0, 12)
        while x < W:
            hx = x + rng.uniform(-3, 3); hy = sy - hr * 2.1 + rng.uniform(-4, 4); r = hr * rng.uniform(.85, 1.15)
            for off in (-W, 0, W):  # wrap so the card tiles
                cx = (hx + off) * S
                if -60 * S < cx < (W + 60) * S:
                    sh = r * 1.9
                    box = [cx - sh * S, (hy + r * 1.6) * S, cx + sh * S, (hy + r * 1.6 + r * 4.2) * S]
                    da.rounded_rectangle(box, radius=int(r * 1.4 * S), fill=255); dg.rounded_rectangle(box, radius=int(r * 1.4 * S), fill=gv)
                    hb = [cx - r * S, (hy - r) * S, cx + r * S, (hy + r) * S]
                    da.ellipse(hb, fill=255); dg.ellipse(hb, fill=gv)
                    if rng.random() < .11:  # raised arm (cheering), a thick rounded line
                        side = rng.choice((-1, 1)); ax0 = cx + side * sh * .7 * S; ay0 = (hy + r * 2.2) * S
                        ax1 = ax0 + side * rng.uniform(2, 9) * S; ay1 = (hy - r * rng.uniform(2.2, 3.4)) * S
                        da.line([ax0, ay0, ax1, ay1], fill=255, width=int(r * .9 * S)); dg.line([ax0, ay0, ax1, ay1], fill=gv, width=int(r * .9 * S))
                        da.ellipse([ax1 - r * .55 * S, ay1 - r * .55 * S, ax1 + r * .55 * S, ay1 + r * .55 * S], fill=255)
                        dg.ellipse([ax1 - r * .55 * S, ay1 - r * .55 * S, ax1 + r * .55 * S, ay1 + r * .55 * S], fill=gv)
            x += hr * rng.uniform(3.7, 4.5)
    # railing / barrier band across the bottom
    da.rectangle([0, 236 * S, W * S, H * S], fill=255); dg.rectangle([0, 236 * S, W * S, H * S], fill=18)
    A = np.asarray(a.resize((W, H), Image.LANCZOS), float) / 255
    G = np.asarray(g.resize((W, H), Image.LANCZOS), float) / 255
    # top rim: where alpha rises going down (top edges), add a little light
    edge = np.clip(A - np.roll(A, 3, axis=0), 0, 1)
    G = np.clip(G + .45 * edge, 0, 1)
    # fade the very top so the card edge never shows
    yy = np.linspace(0, 1, H)[:, None]
    A = A * np.clip(yy / .08, 0, 1)
    save("mvp330_crowd.png", A, G)


# 2 stadium light rig: a lattice truss (grey .28) carrying six lamp heads (white cores + soft glow). Tinted warm white.
def lightrig():
    W, H, S = 1024, 256, 2
    a = Image.new("L", (W * S, H * S), 0); g = Image.new("L", (W * S, H * S), 0)
    da, dg = ImageDraw.Draw(a), ImageDraw.Draw(g)
    top, bot = 70, 118
    for y in (top, bot):
        da.rectangle([0, (y - 4) * S, W * S, (y + 4) * S], fill=255); dg.rectangle([0, (y - 4) * S, W * S, (y + 4) * S], fill=72)
    step = 48
    for i in range(0, W // step + 1):
        x0 = i * step
        da.line([x0 * S, top * S, (x0 + step) * S, bot * S], fill=255, width=3 * S); dg.line([x0 * S, top * S, (x0 + step) * S, bot * S], fill=60, width=3 * S)
        da.line([x0 * S, top * S, x0 * S, bot * S], fill=255, width=3 * S); dg.line([x0 * S, top * S, x0 * S, bot * S], fill=60, width=3 * S)
    lamps = [W * (k + .5) / 6 for k in range(6)]
    for lx in lamps:  # lamp housings hang under the truss
        box = [(lx - 30) * S, (bot + 2) * S, (lx + 30) * S, (bot + 62) * S]
        da.rounded_rectangle(box, radius=12 * S, fill=255); dg.rounded_rectangle(box, radius=12 * S, fill=40)
    A = np.asarray(a.resize((W, H), Image.LANCZOS), float) / 255
    G = np.asarray(g.resize((W, H), Image.LANCZOS), float) / 255
    x, y = np.mgrid[0:H, 0:W][1].astype(float), np.mgrid[0:H, 0:W][0].astype(float)
    glow = np.zeros((H, W))
    for lx in lamps:
        r = np.hypot(x - lx, (y - (bot + 32)) * 1.0)
        glow += np.exp(-(r / 20) ** 2) + .45 * np.exp(-(r / 52) ** 2) + .5 * np.exp(-((y - (bot + 32)) / 3) ** 2) * np.exp(-(np.abs(x - lx) / 70) ** 1.5)
    glow = np.clip(glow, 0, 1)
    A = np.clip(A + glow, 0, 1)
    G = np.clip(G * (1 - glow) + glow, 0, 1)
    save("mvp330_lightrig.png", A, G)


# 3 volumetric light shaft for Beams (tall strip, top = lamp end): soft horizontal profile, fades along its length,
#   faint dust streaks inside so it reads as light through haze rather than a flat ramp.
def shaft():
    W, H = 128, 512
    x, y = grid(H, W); v = (y + 1) / 2  # 0 top -> 1 bottom
    prof = np.exp(-(x / .55) ** 2) * .75 + np.exp(-(x / .18) ** 2) * .35
    along = np.clip(v / .05, 0, 1) * (1 - v) ** .9
    streak = noise_wrap(H, W, 24, 3, 77, True, False)
    a = prof * along * (.7 + .5 * streak)
    a *= np.clip((1 - np.abs(x)) / .15, 0, 1)
    save("mvp330_shaft.png", a)


# 4 holographic emblem: no letters. Double ring + a four-point star with chevron wings + tick marks, horizontal scanlines.
def emblem():
    N, S = 512, 2
    im = Image.new("L", (N * S, N * S), 0); d = ImageDraw.Draw(im)
    c = N * S / 2
    def circ(r, w, v=255): d.ellipse([c - r, c - r, c + r, c + r], outline=v, width=int(w))
    circ(.46 * N * S, 7 * S); circ(.405 * N * S, 2 * S, 170)
    star = []
    for k in range(8):
        ang = math.pi / 2 + k * math.pi / 4; r = (.33 if k % 2 == 0 else .1) * N * S
        star.append((c + math.cos(ang) * r, c - math.sin(ang) * r))
    d.polygon(star, fill=255)
    for j in range(2):  # two stacked chevrons under the star (rank-like, no letters)
        y0 = c + (.17 + j * .075) * N * S; w, h, t = .19 * N * S, .07 * N * S, .035 * N * S
        d.polygon([(c - w, y0), (c, y0 + h), (c + w, y0), (c + w, y0 + t), (c, y0 + h + t), (c - w, y0 + t)], fill=210)
    d.ellipse([c - .07 * N * S, c - .07 * N * S, c + .07 * N * S, c + .07 * N * S], fill=0)  # hollow core
    d.ellipse([c - .035 * N * S, c - .035 * N * S, c + .035 * N * S, c + .035 * N * S], fill=255)
    for k in range(48):
        ang = k * 2 * math.pi / 48; r0, r1 = .415 * N * S, (.44 if k % 4 else .45) * N * S
        d.line([c + math.cos(ang) * r0, c + math.sin(ang) * r0, c + math.cos(ang) * r1, c + math.sin(ang) * r1], fill=200, width=2 * S)
    core = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255
    glow = np.asarray(im.resize((N, N), Image.LANCZOS).filter(ImageFilter.GaussianBlur(10)), float) / 255
    a = np.clip(core * .9 + glow * .8, 0, 1)
    yy = np.arange(N)[:, None]
    a *= .72 + .28 * (np.sin(yy * math.pi / 3) > 0)  # scanlines
    x, y = grid(N); a *= np.clip((1 - np.hypot(x, y)) / .04, 0, 1)
    save("mvp330_emblem.png", a)


# 5 rotating outer ring for the emblem: segmented arcs of three widths (no symbol shapes).
def emblem_ring():
    N = 512; x, y = grid(N); r = np.hypot(x, y); th = (np.arctan2(y, x) + 2 * math.pi) % (2 * math.pi)
    a = np.zeros((N, N))
    seg = (np.floor(th / (2 * math.pi) * 12) % 2 == 0)
    a += seg * np.exp(-((r - .93) / .012) ** 2)
    seg2 = ((th / (2 * math.pi) * 36) % 1) < .55
    a += .6 * seg2 * np.exp(-((r - .86) / .008) ** 2)
    a += .35 * np.exp(-((r - .80) / .004) ** 2)
    a *= np.clip((1 - r) / .02, 0, 1)
    save("mvp330_emblemring.png", np.clip(a, 0, 1))


# 6 haze: soft drifting cloud band, tiles horizontally, faded top and bottom.
def haze():
    W, H = 512, 128
    n = fbm_wrap(H, W, 31, octaves=4, base=3)
    v = np.linspace(-1, 1, H)[:, None]
    a = np.clip((n - .35) * 1.8, 0, 1) * np.exp(-(v / .55) ** 2)
    save("mvp330_haze.png", a * .9)


# 7 floor gloss: soft central pool, concentric engraved rings, radial seams, outer fade (sits flat on the arena floor).
def gloss():
    N = 1024; x, y = grid(N); r = np.hypot(x, y); th = np.arctan2(y, x)
    a = .32 * np.exp(-(r / .35) ** 2) + .12 * np.exp(-(r / .8) ** 2)
    for rr, w, v in ((.16, .004, .55), (.24, .003, .4), (.40, .005, .5), (.43, .002, .35), (.62, .004, .4), (.80, .006, .45), (.83, .002, .3)):
        a += v * np.exp(-((r - rr) / w) ** 2)
    seam = np.exp(-((np.mod(th + math.pi / 16, math.pi / 8) - math.pi / 16) * r / .003) ** 2) * (r > .43) * (r < .8)
    a += .25 * seam
    a *= .85 + .15 * noise_wrap(N, N, 64, 64, 9, True, True)
    a *= np.clip((1 - r) / .12, 0, 1)
    save("mvp330_gloss.png", np.clip(a, 0, 1))


# 8 floor reflection streak (tall, centred on the hero's feet): soft column with wet-floor ripple bands fading both ways.
def reflect():
    W, H = 128, 512
    x, y = grid(H, W); v = np.abs(y)  # symmetric about the middle: no dependence on SurfaceGui face orientation
    a = np.exp(-(x / .32) ** 2) * (1 - v) ** 1.6
    a *= .65 + .35 * np.sin(v * 70 + 3 * noise_wrap(H, W, 8, 16, 5, True, False)) ** 2
    a *= np.clip((1 - np.abs(x)) / .2, 0, 1)
    save("mvp330_reflect.png", a)


# 9 radial speed lines for the impact frame card: thin wedges from an empty centre to the edge.
def speedlines():
    N, S = 1024, 2
    im = Image.new("L", (N * S, N * S), 0); d = ImageDraw.Draw(im); c = N * S / 2
    rng = random.Random(9)
    for k in range(150):
        ang = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(.3, .55) * N * S; r1 = .75 * N * S; w = rng.uniform(.004, .014)
        p = [(c + math.cos(ang) * r0, c + math.sin(ang) * r0), (c + math.cos(ang + w) * r1, c + math.sin(ang + w) * r1),
             (c + math.cos(ang - w) * r1, c + math.sin(ang - w) * r1)]
        d.polygon(p, fill=255)
    a = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255
    x, y = grid(N); r = np.hypot(x, y)
    a *= np.clip((1.42 - r) / .3, 0, 1)
    save("mvp330_speedlines.png", a)


# 10 crater: a ring of fractured ground with radial glowing cracks (tinted hero colour, LightInfluence 0); fades before
#    the card edge so it never hangs over the podium rim.
def crater():
    N, S = 512, 2
    im = Image.new("L", (N * S, N * S), 0); d = ImageDraw.Draw(im); c = N * S / 2
    rng = random.Random(10)
    for k in range(22):
        ang = k / 22 * 2 * math.pi + rng.uniform(-.1, .1); r = .12 * N * S; pts = [(c + math.cos(ang) * r, c + math.sin(ang) * r)]
        L = rng.uniform(.28, .43) * N * S
        while r < L:
            r += rng.uniform(.03, .06) * N * S; ang += rng.uniform(-.18, .18); pts.append((c + math.cos(ang) * r, c + math.sin(ang) * r))
        d.line(pts, fill=255, width=int(rng.uniform(2, 4.5) * S), joint="curve")
        if rng.random() < .6:
            i = rng.randrange(1, len(pts)); bx, by = pts[i]; ba = ang + rng.choice((-1, 1)) * rng.uniform(.4, .9)
            d.line([bx, by, bx + math.cos(ba) * .07 * N * S, by + math.sin(ba) * .07 * N * S], fill=200, width=2 * S)
    core = np.asarray(im.resize((N, N), Image.LANCZOS), float) / 255
    glow = np.asarray(im.resize((N, N), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5)), float) / 255
    x, y = grid(N); r = np.hypot(x, y); th = np.arctan2(y, x)
    rim = np.exp(-((r - .26 - .02 * np.sin(th * 9)) / .035) ** 2) * (.6 + .4 * noise_wrap(N, N, 40, 40, 4, True, True))
    a = np.clip(core + .9 * glow + .7 * rim + .25 * np.exp(-(r / .2) ** 2), 0, 1)
    a *= np.clip((.95 - r) / .12, 0, 1)
    save("mvp330_crater.png", a)


# 11 swirl crescent: a tapered arc (thick head, thin tail) with inner speed striations, for spin streaks and vortices.
def swirl():
    N = 512; x, y = grid(N); r = np.hypot(x, y); th = (np.arctan2(-y, x) + 2 * math.pi) % (2 * math.pi)
    span = math.radians(230); u = np.clip(th / span, 0, 1)
    inside = th <= span
    width = .02 + .11 * (1 - u) ** 1.3
    centre = .72 - .06 * u
    a = inside * np.exp(-((r - centre) / width) ** 2) * (1 - u) ** .5 * np.clip(th / 1.0, 0, 1) ** 1.2  # soft head
    a *= .75 + .25 * np.sin(r * 160) ** 2
    a *= np.clip((1 - r) / .05, 0, 1)
    save("mvp330_swirl.png", np.clip(a * 1.2, 0, 1))


# 12 heat shimmer (tall, tiles vertically for TextureSpeed scrolling): faint wavy vertical lines.
def shimmer():
    W, H = 256, 512
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    a = np.zeros((H, W))
    for k in range(9):
        x0 = (k + .5) / 9 * W
        wob = 9 * np.sin(yy / H * 2 * math.pi * 3 + k * 1.7) + 4 * np.sin(yy / H * 2 * math.pi * 7 + k)
        a += np.exp(-((xx - x0 - wob) / 2.2) ** 2) * (.5 + .5 * np.sin(yy / H * 2 * math.pi * 2 + k * 2.1) ** 2)
    xn = xx / W * 2 - 1
    a *= np.exp(-(xn / .6) ** 2) * .55
    save("mvp330_shimmer.png", np.clip(a, 0, 1))


# 13 bokeh: soft disc with a slightly brighter rim (out-of-focus stadium lights drifting in the deep background).
def bokeh():
    N = 128; x, y = grid(N); r = np.hypot(x, y)
    a = (.45 + .45 * np.exp(-((r - .82) / .06) ** 2)) * np.clip((.9 - r) / .06, 0, 1)
    save("mvp330_bokeh.png", a)


if __name__ == "__main__":
    for f in (crowd, lightrig, shaft, emblem, emblem_ring, haze, gloss, reflect, speedlines, crater, swirl, shimmer, bokeh):
        f(); print("ok", f.__name__)
    # self-check: every texture exists, is RGBA, has visible alpha and stays fully transparent on its border where it must
    names = sorted(os.listdir(OUT))
    assert len(names) == 13, names
    for n in names:
        im = Image.open(os.path.join(OUT, n)); assert im.mode == "RGBA", n
        al = np.asarray(im)[..., 3]; assert al.max() > 200 or n in ("mvp330_shimmer.png", "mvp330_haze.png", "mvp330_gloss.png", "mvp330_reflect.png", "mvp330_shaft.png"), (n, al.max())
        assert max(im.size) <= 1024, n
    for n in ("mvp330_emblem.png", "mvp330_emblemring.png", "mvp330_crater.png", "mvp330_bokeh.png", "mvp330_swirl.png"):
        al = np.asarray(Image.open(os.path.join(OUT, n)))[..., 3]
        assert al[0].max() == 0 and al[-1].max() == 0 and al[:, 0].max() == 0 and al[:, -1].max() == 0, n
    print("self-check passed:", len(names), "textures")
