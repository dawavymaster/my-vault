# 314: MVP celebration authoring for R6 (Smash Universe MVPClips310 format).
# Key poses per archetype -> per-frame contact solve (pinned soles, kneel/fist contacts, two-leg IK) -> baked 30 fps
# keys with linear segments. Angles in RosterMotion J units (character-space Euler XYZ degrees, Pos = root offset studs).
import numpy as np, math
from PIL import Image, ImageDraw
FPS = 30
J = ('Root', 'Neck', 'Right', 'Left', 'RLeg', 'LLeg')


def Rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def Ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def Rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def E(v): return Rx(math.radians(v[0])) @ Ry(math.radians(v[1])) @ Rz(math.radians(v[2]))


def euler(R, prev=None):
    b = math.asin(max(-1, min(1, R[0, 2]))); a = math.atan2(-R[1, 2], R[2, 2]); c = math.atan2(-R[0, 1], R[0, 0])
    v = [math.degrees(a), math.degrees(b), math.degrees(c)]
    if prev is not None:
        for i in range(3):
            while v[i] - prev[i] > 180: v[i] -= 360
            while v[i] - prev[i] < -180: v[i] += 360
    return v


def arc(u, v):
    u = u / np.linalg.norm(u); v = v / np.linalg.norm(v); c = float(np.dot(u, v)); ax = np.cross(u, v); s = np.linalg.norm(ax)
    if s < 1e-9: return np.eye(3)
    ax /= s; K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); ang = math.atan2(s, c)
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K


def ease(kind, u):
    if kind == 'l': return u
    if kind == 'i': return u * u
    if kind == 'i3': return u * u * u
    if kind == 'o': return 1 - (1 - u) ** 2
    if kind == 'o3': return 1 - (1 - u) ** 3
    return u * u * (3 - 2 * u)  # 's'


def samp(keys, t):
    # keys: [(t, value, ease_into_this_key)]
    if t <= keys[0][0]: return list(keys[0][1])
    if t >= keys[-1][0]: return list(keys[-1][1])
    for i in range(len(keys) - 1):
        a, b = keys[i], keys[i + 1]
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]); e = ease(b[2] if len(b) > 2 else 's', u)
            return [x + (y - x) * e for x, y in zip(a[1], b[1])]


PIV = {'RLeg': (1, -1, 0), 'LLeg': (-1, -1, 0), 'Right': (1.12, .5, 0), 'Left': (-1.12, .5, 0), 'Neck': (0, 1, 0)}
OFF = {'RLeg': (-.5, -1, 0), 'LLeg': (.5, -1, 0), 'Right': (.5, -.5, 0), 'Left': (-.5, -.5, 0), 'Neck': (0, .5, 0)}
SIZE = {'Torso': (2, 2, 1), 'RLeg': (1, 2, 1), 'LLeg': (1, 2, 1), 'Right': (1, 2, 1), 'Left': (1, 2, 1), 'Neck': (1.25, 1.2, 1.2)}
BASE = np.array([0, 3.0, 0])


def limb(Rt, pt, j, Rj):
    piv = pt + Rt @ np.array(PIV[j]); R = Rt @ Rj; c = piv + R @ np.array(OFF[j]); return c, R, piv


def corners(c, R, size):
    hx, hy, hz = [s / 2 for s in size]
    return [c + R @ np.array([x, y, z]) for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)]


def low(c, R, size): return min(p[1] for p in corners(c, R, size))
def sole(c, R): return c + R @ np.array([0, -1, 0])


def tilt_h(R):
    return -min((R @ np.array([x, 0, z]))[1] for x in (-.5, .5) for z in (-.5, .5))


def solve_frame(P, mode, tgt, pos_auth, reg=None):
    Rt = E(P['Root']); R = {j: E(P[j]) for j in J if j != 'Root'}
    pins = [l for l in ('RLeg', 'LLeg') if mode.get(l) == 'pin']
    pt = BASE + np.array(pos_auth, float)
    dv = np.array(OFF['RLeg']) + np.array([0, -1, 0]); D = np.linalg.norm(dv)  # pivot -> sole centre
    if reg is not None and len(pins) == 2: pt = reg.copy()
    if len(pins) == 1:
        l = pins[0]
        for _ in range(2):
            c, Rl, _ = limb(Rt, pt, l, R[l]); s = sole(c, Rl); h = tilt_h(Rl)
            want = np.array([tgt[l][0], h, tgt[l][1]]); pt = pt + (want - s)
    elif len(pins) == 2:
        for it in range(14):
            W = {l: np.array([tgt[l][0], tilt_h(Rt @ R[l]), tgt[l][1]]) for l in pins}
            anchor = (reg if reg is not None else BASE + np.array(pos_auth)).copy()
            wv = np.array([.4, .05, .18])
            def cost(p):
                c = 0.0
                for l in pins:
                    H = p + Rt @ np.array(PIV[l]); n = np.linalg.norm(H - W[l]); c += (n - D) ** 2
                    c += 50 * max(0.0, .9 - (H[1] - W[l][1])) ** 2  # hips stay above the feet
                return c + float(np.sum((wv * (p - anchor)) ** 2))
            step = .08; best = cost(pt)
            while step > 2e-4:
                moved = False
                for ax in range(3):
                    for sg in (1, -1):
                        q = pt.copy(); q[ax] += sg * step; cq = cost(q)
                        if cq < best: pt, best, moved = q, cq, True
                if not moved: step *= .5
            for l in pins:
                H = pt + Rt @ np.array(PIV[l]); want = Rt.T @ (W[l] - H)
                # sign of the leg's lateral offset: the sole centre is offset from the pivot by dv mirrored per leg
                dvl = np.array(OFF[l]) + np.array([0, -1, 0])
                R[l] = arc(R[l] @ dvl, want) @ R[l]
    for j, m in mode.items():
        if m in ('knee', 'fist'):
            def f(dg, j=j):
                Rj = Rx(math.radians(dg)) @ R[j]; c, Rw, _ = limb(Rt, pt, j, Rj); return low(c, Rw, SIZE[j])
            grid = np.linspace(-70, 70, 57); vals = [f(g) for g in grid]; best = None
            for i in range(len(grid) - 1):
                if (vals[i] >= 0) != (vals[i + 1] >= 0):
                    a, b = grid[i], grid[i + 1]
                    for _ in range(30):
                        mid = (a + b) / 2
                        if (f(a) >= 0) != (f(mid) >= 0): b = mid
                        else: a = mid
                    r = (a + b) / 2
                    if best is None or abs(r) < abs(best): best = r
            if best is not None: R[j] = Rx(math.radians(best)) @ R[j]
    out = {'Root': P['Root'], 'Pos': list(pt - BASE)}
    for j in J:
        if j != 'Root': out[j] = R[j]
    return out


def build(spec):
    L = spec['length']; N = int(round(L * FPS)) + 1; frames = []; prevE = {}; prevPt = None; prevAuth = None
    for f in range(N):
        t = f / FPS
        P = {j: samp(spec['keys'][j], max(0, t - spec.get('lag', {}).get(j, 0))) for j in J}
        pos = samp(spec['pos'], t)
        mode = {}; tgt = {}
        for (a, b, m) in spec['contacts']:
            if a - 1e-6 <= t < b - 1e-6:
                for k, v in m.items():
                    if isinstance(v, tuple): mode[k] = 'pin'; tgt[k] = v
                    else: mode[k] = v
        reg = None
        if prevPt is not None: reg = prevPt + (np.array(pos) - prevAuth)
        o = solve_frame(P, mode, tgt, pos, reg)
        prevPt = BASE + np.array(o['Pos']); prevAuth = np.array(pos)
        row = {'Root': o['Root'], 'Pos': o['Pos']}
        for j in J:
            if j == 'Root': continue
            row[j] = euler(o[j], prevE.get(j)); prevE[j] = row[j]
        row['_mode'] = mode; frames.append(row)
    # airborne -> contact continuity: blend the authored airborne Pos into the solved landing Pos over the last 0.3 s
    imp = spec['events']['impact']; ii = int(math.ceil(imp * FPS - 1e-6)); blend = spec.get('landBlend', .3)
    land = frames[ii]['Pos']; auth = samp(spec['pos'], imp); delta = [a - b for a, b in zip(land, auth)]
    for i in range(ii):
        t = i / FPS; u = (t - (imp - blend)) / blend
        if u > 0:
            e = u * u * (3 - 2 * u); frames[i]['Pos'] = [p + d * e for p, d in zip(frames[i]['Pos'], delta)]
    return frames


def fk(row):
    Rt = E(row['Root']); pt = BASE + np.array(row['Pos']); boxes = [('Torso', pt, Rt, SIZE['Torso'])]
    for j in J:
        if j == 'Root': continue
        c, R, _ = limb(Rt, pt, j, E(row[j])); boxes.append((j, c, R, SIZE[j]))
    return boxes


def report(frames, skip=()):
    rep = {'step': 0, 'stepAt': None, 'big': [], 'below': [], 'drift': {}}
    for i in range(1, len(frames)):
        for j in J:
            Ra, Rb = E(frames[i - 1][j]), E(frames[i][j]); c = (np.trace(Ra.T @ Rb) - 1) / 2
            d = math.degrees(math.acos(max(-1, min(1, c))))
            t = i / FPS
            if any(a <= t <= b for a, b in skip): continue
            if d > rep['step']: rep['step'] = d; rep['stepAt'] = (round(t, 3), j)
            if d > 30: rep['big'].append((round(t, 3), j, round(d, 1)))
        p0, p1 = np.array(frames[i - 1]['Pos']), np.array(frames[i]['Pos'])
    soles = {'RLeg': [], 'LLeg': []}
    for i, fr in enumerate(frames):
        for (j, c, R, s) in fk(fr):
            lo = low(c, R, s)
            if lo < -.05: rep['below'].append((round(i / FPS, 3), j, round(lo, 2)))
            if j in soles: soles[j].append((i / FPS, lo, sole(c, R), fr['_mode'].get(j)))
    for l, arr in soles.items():
        runs = []; run = []
        for t, lo, s, m in arr:
            if m == 'pin': run.append((t, s))
            else:
                if len(run) > 1: runs.append(run)
                run = []
        if len(run) > 1: runs.append(run)
        rep['drift'][l] = [(round(r[0][0], 2), round(r[-1][0], 2),
                            round(max(np.linalg.norm((r[i][1] - r[i - 1][1])[[0, 2]]) for i in range(1, len(r))), 3),
                            round(float(np.linalg.norm((r[-1][1] - r[0][1])[[0, 2]])), 3)) for r in runs]
    return rep


COL = {'Torso': (70, 110, 200), 'Neck': (240, 200, 160), 'Right': (220, 90, 80), 'Left': (90, 180, 110), 'RLeg': (200, 120, 60), 'LLeg': (60, 150, 170)}
FACES = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]


def render(frames, times, path, yaws=(90, 0, -30), scale=17):
    W, H = 150, 190; img = Image.new('RGB', (W * len(times), H * len(yaws)), (28, 30, 36)); d = ImageDraw.Draw(img)
    for col, t in enumerate(times):
        fr = frames[min(len(frames) - 1, int(round(t * FPS)))]
        for row, yaw in enumerate(yaws):
            ox, oy = col * W + W // 2, row * H + H - 20
            d.line([(col * W + 6, oy), (col * W + W - 6, oy)], fill=(140, 140, 140))
            # view from a camera at yaw (0 = in front of the hero, on -Z, looking +Z); screen x = camera right
            a = math.radians(yaw); fwd = np.array([-math.sin(a), 0, math.cos(a)])  # camera look dir
            right = np.array([-math.cos(a), 0, -math.sin(a)])
            polys = []
            for (j, c, R, s) in fk(fr):
                cs = corners(c, R, s)
                for fc in FACES:
                    pts = [cs[k] for k in fc]; depth = np.mean([np.dot(p, fwd) for p in pts])
                    polys.append((depth, [(ox + np.dot(p, right) * scale, oy - p[1] * scale) for p in pts], COL[j]))
            polys.sort(key=lambda x: -x[0])
            for dep, pts, c in polys: d.polygon(pts, fill=c, outline=(15, 15, 15))
            d.text((col * W + 4, row * H + 2), "t=%.2f y=%d" % (t, yaw), fill=(230, 230, 230))
    img.save(path)


def bake(frames, impact):
    out = {}
    for j in J + ('Pos',):
        keys = [[round(i / FPS, 4)] + [round(float(x), 2) for x in fr[j]] + ['l'] for i, fr in enumerate(frames)]
        slim = [keys[0]]
        for k in range(1, len(keys) - 1):
            a, b, c = slim[-1], keys[k], keys[k + 1]
            u = (b[0] - a[0]) / (c[0] - a[0])
            ok = all(abs(a[x] + (c[x] - a[x]) * u - b[x]) < (.02 if j == 'Pos' else .25) for x in (1, 2, 3))
            if not ok or abs(b[0] - impact) < 1e-3: slim.append(b)
        slim.append(keys[-1])
        out[j] = slim
    return out


def lua(clips, events, length, header):
    def row(k): return '{' + ','.join(('"%s"' % x) if isinstance(x, str) else ('%g' % x) for x in k) + '}'
    s = [header, 'return {length=%g,' % length,
         ' events={' + ','.join('%s={%s}' % (f, ','.join('%s=%g' % (k, v) for k, v in ev.items())) for f, ev in events.items()) + '},',
         ' tracks={']
    for f, tr in clips.items():
        s.append(' %s={' % f + ','.join('%s={%s}' % (j, ','.join(row(k) for k in tr[j])) for j in J + ('Pos',)) + '},')
    s.append('}}')
    return '\n'.join(s) + '\n'
