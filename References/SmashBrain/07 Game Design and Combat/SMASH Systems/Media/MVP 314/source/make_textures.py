# 314: MVP cutscene VFX textures (white/grey on transparent, tinted in Roblox with Color / Color3). No text, no logos.
import numpy as np, math, os, random
from PIL import Image, ImageDraw, ImageFilter
OUT = r"C:\Users\hayks\AppData\Local\Temp\su310\mvp"
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(314)


def save(name, rgba):
    img = Image.fromarray(np.clip(rgba * 255, 0, 255).astype(np.uint8), 'RGBA')
    img.save(os.path.join(OUT, name)); return img


def white(alpha, tint=1.0):
    h, w = alpha.shape; out = np.zeros((h, w, 4)); out[..., :3] = tint; out[..., 3] = np.clip(alpha, 0, 1); return out


def grid(n, m=None):
    m = m or n; y, x = np.mgrid[0:n, 0:m]; return (x + .5) / m * 2 - 1, (y + .5) / n * 2 - 1


def value_noise(h, w, scale, seed):
    r = np.random.default_rng(seed); gh, gw = int(h / scale) + 3, int(w / scale) + 3
    g = r.random((gh, gw)); img = Image.fromarray((g * 255).astype(np.uint8)).resize((int(gw * scale), int(gh * scale)), Image.BICUBIC)
    return np.asarray(img, float)[:h, :w] / 255


def fbm(h, w, seed, octaves=4, base=64):
    t = np.zeros((h, w)); a = 1; s = 0
    for o in range(octaves):
        t += a * value_noise(h, w, max(2, base / 2 ** o), seed + o); s += a; a *= .5
    return t / s


# 1 energy flare: hot core, soft halo, anamorphic horizontal streak, thin 4-point spikes
def flare():
    n = 512; x, y = grid(n); r = np.hypot(x, y)
    a = np.exp(-(r / .06) ** 2) + .55 * np.exp(-(r / .2) ** 2) + .18 * np.exp(-(r / .45) ** 2)
    a += .7 * np.exp(-(y / .012) ** 2) * np.exp(-(np.abs(x) / .55) ** 1.4)          # horizontal streak
    a += .45 * np.exp(-(x / .012) ** 2) * np.exp(-(np.abs(y) / .35) ** 1.4)         # vertical spike
    d1, d2 = (x + y) / 1.414, (x - y) / 1.414
    a += .18 * (np.exp(-(d1 / .01) ** 2) * np.exp(-(np.abs(d2) / .2) ** 1.5) + np.exp(-(d2 / .01) ** 2) * np.exp(-(np.abs(d1) / .2) ** 1.5))
    a *= np.clip((1 - r) / .08, 0, 1)  # clean zero edge
    save('mvp314_flare.png', white(a))


# 2 lightning strips for Beams: U (x) runs from Attachment0 to Attachment1; both ends sit on the centre line
def bolt(seed):
    W, H, S = 1024, 128, 2; r = random.Random(seed)
    def path(x0, y0, x1, y1, amp, depth):
        pts = [(x0, y0), (x1, y1)]
        for d in range(depth):
            new = [pts[0]]
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                mx, my = (ax + bx) / 2, (ay + by) / 2 + r.uniform(-amp, amp); new += [(mx, my), (bx, by)]
            pts = new; amp *= .55
        return pts
    trunk = path(0, H / 2, W, H / 2, 40, 7)
    trunk = [(x, H / 2 + (y - H / 2) * min(1, x / 40, (W - x) / 40)) for x, y in trunk]  # pin both ends to the centre
    big = Image.new('L', (W * S, H * S), 0); d = ImageDraw.Draw(big)
    def draw(pts, w, v): d.line([(x * S, y * S) for x, y in pts], fill=v, width=int(w * S), joint='curve')
    branches = []
    for k in range(4):
        i = r.randrange(len(trunk) // 6, len(trunk) * 5 // 6); x0, y0 = trunk[i]; L = r.uniform(90, 220); dy = r.choice((-1, 1)) * r.uniform(18, 40)
        b = path(x0, y0, min(W - 4, x0 + L), max(6, min(H - 6, y0 + dy)), 12, 5); branches.append(b)
    glow = big.copy(); gd = ImageDraw.Draw(glow)
    for b in branches: gd.line([(x * S, y * S) for x, y in b], fill=90, width=5 * S)
    gd.line([(x * S, y * S) for x, y in trunk], fill=200, width=9 * S)
    glow = glow.filter(ImageFilter.GaussianBlur(9 * S))
    for b in branches: draw(b, 1.6, 150)
    draw(trunk, 3.2, 255)
    core = np.asarray(big.resize((W, H), Image.LANCZOS), float) / 255; g = np.asarray(glow.resize((W, H), Image.LANCZOS), float) / 255
    a = np.clip(core + 1.6 * g, 0, 1)
    vy = np.abs(np.linspace(-1, 1, H))[:, None]; a = a * np.clip((1 - vy) / .25, 0, 1)  # no hard card edge
    save('mvp314_bolt%d.png' % seed, white(a))


# 3 shockwave ring: thin bright rim, faint inner wash, ragged outer streaks, empty centre
def ring():
    n = 512; x, y = grid(n); r = np.hypot(x, y); th = np.arctan2(y, x)
    R = .78; rim = np.exp(-((r - R) / .022) ** 2)
    inner = .28 * np.clip((r - .45) / (R - .45), 0, 1) ** 2 * (r < R)
    nz = fbm(n, n, 7, 3, 48); streak = np.clip(np.cos(th * 46 + nz * 6) * .5 + .5, 0, 1) ** 3
    outer = .5 * np.exp(-((r - R - .03) / .07) ** 2) * (r > R) * (.35 + .65 * streak)
    a = (rim + inner + outer) * np.clip((.99 - r) / .04, 0, 1)
    save('mvp314_ring.png', white(np.clip(a, 0, 1)))


# 4 dust/smoke puff flipbook, 4x4 (16 frames): grows, breaks up, thins; first frame small, last nearly empty
def dust():
    C, N = 256, 4; sheet = np.zeros((C * N, C * N, 4))
    base = fbm(C, C, 21, 5, 96); det = fbm(C, C, 33, 4, 40)
    x, y = grid(C); r = np.hypot(x, y)
    for k in range(16):
        u = k / 15; rad = .28 + .55 * (1 - (1 - u) ** 2)
        warp = (base - .5) * .5 + (det - .5) * .25
        body = np.clip((rad - r + warp * (.4 + .6 * u)) / (.18 + .2 * u), 0, 1)
        holes = np.clip((det + base * .6 - (.25 + .75 * u ** 1.4)) * 3, 0, 1) if u > .05 else 1
        dens = (1 - u) ** 1.6 * (.95 if k else .8)
        a = body * holes * dens * np.clip((.97 - r) / .06, 0, 1)
        shade = .75 + .25 * np.clip(1 - (y + 1) / 2 + (base - .5) * .6, 0, 1)  # lighter top, darker underside
        cell = np.zeros((C, C, 4)); cell[..., 0] = cell[..., 1] = cell[..., 2] = shade; cell[..., 3] = np.clip(a, 0, 1)
        cy, cx = divmod(k, N); sheet[cy * C:(cy + 1) * C, cx * C:(cx + 1) * C] = cell
    save('mvp314_dust.png', sheet)


# 5 spark streak (VelocityParallel: image top = direction of travel): bright head, tapered tail
def spark():
    W, H = 128, 512; x, y = grid(H, W); v = (y + 1) / 2  # 0 top .. 1 bottom
    width = .07 + .1 * np.exp(-((v - .06) / .05) ** 2)          # needle head, no round blob
    along = np.clip(1 - v, 0, 1) ** 1.3 * np.clip(v / .03, 0, 1)
    a = np.exp(-(x / width) ** 2) * along + .35 * np.exp(-(np.hypot(x / .2, (v - .06) / .08)) ** 2)
    save('mvp314_spark.png', white(np.clip(a, 0, 1)))


# 6 god-ray card for Beams (U = from the hub outward): soft across, fades out along, faint inner streaks
def ray():
    W, H = 512, 128; x, y = grid(H, W); u = (x + 1) / 2
    nz = fbm(H, W, 51, 3, 32)
    across = np.exp(-(y / .55) ** 2) * (.7 + .3 * np.cos(y * 9 + nz * 3) ** 2)
    along = np.clip(u / .06, 0, 1) * (1 - u) ** 1.3
    edge = np.clip((1 - np.abs(y)) / .3, 0, 1)
    save('mvp314_ray.png', white(np.clip(across * along * 1.1 * edge, 0, 1)))


# 7 energy column, tileable along U (Beam TextureMode Wrap + TextureSpeed): hot centre band, streaming streaks
def column():
    W, H = 256, 256; x, y = grid(H, W)
    s = np.zeros((H, W))
    for k, (f, ph, amp) in enumerate([(2, .3, .5), (4, 1.1, .35), (6, 2.0, .25), (8, .7, .2)]):
        s += amp * (np.sin((x + 1) * math.pi * f + ph + y * 3 * (k % 2 * 2 - 1)) * .5 + .5)
    s = s / 1.3
    core = np.exp(-(y / .14) ** 2); body = np.exp(-(y / .55) ** 2) * (.35 + .65 * s)
    edge = np.clip((1 - np.abs(y)) / .3, 0, 1)
    save('mvp314_column.png', white(np.clip((core * .9 + body * .8) * edge, 0, 1)))


# 8 ground cracks (glow lines, used on a LightInfluence-0 SurfaceGui) + 9 scorch (dark Decal)
def cracks():
    n, S = 1024, 2; img = Image.new('L', (n * S, n * S), 0); d = ImageDraw.Draw(img); r = random.Random(9)
    c = n * S / 2
    def crack(x, y, ang, L, w, depth):
        pts = [(x, y)]
        for i in range(int(L / 18)):
            ang += r.uniform(-.35, .35); x += math.cos(ang) * 18 * S; y += math.sin(ang) * 18 * S; pts.append((x, y))
            if depth and r.random() < .12: crack(x, y, ang + r.choice((-1, 1)) * r.uniform(.4, .9), L * .45, max(1, w * .6), depth - 1)
        for i in range(len(pts) - 1):
            k = 1 - i / len(pts); d.line([pts[i], pts[i + 1]], fill=int(255 * (.55 + .45 * k)), width=max(1, int(w * S * k + 1)))
    for k in range(11):
        crack(c, c, k / 11 * 2 * math.pi + r.uniform(-.2, .2), r.uniform(380, 470), 5, 2)
    lines = img.resize((n, n), Image.LANCZOS); glow = lines.filter(ImageFilter.GaussianBlur(6))
    x, y = grid(n); rr = np.hypot(x, y)
    a = np.clip(np.asarray(lines, float) / 255 + 1.2 * np.asarray(glow, float) / 255, 0, 1) * np.clip((.98 - rr) / .2, 0, 1)
    a += .55 * np.exp(-(rr / .1) ** 2)  # hot centre where the hero lands
    save('mvp314_crack.png', white(np.clip(a, 0, 1)))
    nz = fbm(n, n, 61, 5, 160)
    sa = np.clip(1 - rr / (.62 + .3 * (nz - .5)), 0, 1) ** 1.2 * .9
    sc = np.zeros((n, n, 4)); sc[..., :3] = .03; sc[..., 3] = sa; save('mvp314_scorch.png', sc)


# 10 confetti flipbook, 4x4: one paper slip tumbling (in-plane spin + flip), lit shading, loops
def confetti():
    C, N, S = 256, 4, 2; sheet = Image.new('RGBA', (C * N, C * N), (0, 0, 0, 0))
    for k in range(16):
        u = k / 16; spin = u * 2 * math.pi; flip = math.cos(u * 4 * math.pi)
        w, h = 46 * max(.12, abs(flip)), 92; shade = int(150 + 105 * abs(flip))
        cell = Image.new('RGBA', (C * S, C * S), (0, 0, 0, 0)); d = ImageDraw.Draw(cell)
        pts = [(-w, -h), (w, -h), (w, h), (-w, h)]; cs, sn = math.cos(spin), math.sin(spin)
        pts = [((C + px * cs - py * sn) * S / 2 * 2 / 2 + C * S / 2 - C / 2 * S / 2 * 0, (C + px * sn + py * cs)) for px, py in pts]
        pts = [(C * S / 2 + (px * cs - py * sn) * S / 2 * 1.0, C * S / 2 + (px * sn + py * cs) * S / 2 * 1.0) for px, py in [(-w, -h), (w, -h), (w, h), (-w, h)]]
        d.polygon(pts, fill=(shade, shade, shade, 255))
        cell = cell.resize((C, C), Image.LANCZOS); cy, cx = divmod(k, N); sheet.paste(cell, (cx * C, cy * C))
    sheet.save(os.path.join(OUT, 'mvp314_confetti.png'))


# 11 star twinkle: thin 4-point star with a soft glow
def star():
    n = 256; x, y = grid(n); r = np.hypot(x, y)
    arms = np.exp(-(np.abs(x) / .025) * 1.0) * np.exp(-(np.abs(y) / .6) ** 1.2) + np.exp(-(np.abs(y) / .025)) * np.exp(-(np.abs(x) / .6) ** 1.2)
    a = arms + np.exp(-(r / .08) ** 2) + .25 * np.exp(-(r / .3) ** 2)
    save('mvp314_star.png', white(np.clip(a * np.clip((1 - r) / .1, 0, 1), 0, 1)))


# 12 aura wisp: rooted bright base, licking tapered tip (image top = up)
def wisp():
    W, H = 256, 512; x, y = grid(H, W); v = (1 - y) / 2  # 0 bottom .. 1 top
    nz = fbm(H, W, 71, 4, 60); xx = x + (nz - .5) * .6 * v
    width = .55 * (1 - v) ** .7 * np.clip(v / .12, 0, 1) + .02
    a = np.exp(-(xx / width) ** 2) * np.clip((1 - v) * 1.2, 0, 1) * np.clip(v / .08, 0, 1)
    a *= .55 + .45 * nz
    save('mvp314_wisp.png', white(np.clip(a * 1.3, 0, 1)))


if __name__ == '__main__':
    flare(); [bolt(s) for s in (1, 2, 3)]; ring(); dust(); spark(); ray(); column(); cracks(); confetti(); star(); wisp()
    print(sorted(os.listdir(OUT)))
