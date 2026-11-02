# 330: MVP celebration authoring for R6 (Smash Universe MVPClips310 format), extended from the 314 solver
# (Media/MVP 314/source/mvp314_anim.py). Changes vs 314:
#  - 'c' ease: Catmull-Rom flow THROUGH a breakdown key (no stop-start at every key); a key flows through only when both it
#    and the next key are 'c', otherwise its tangent is 0 (ease in/out at that key).
#  - one solver for 1 or 2 pinned soles: the root follows the authored path where the legs can reach it, the pinned legs are
#    aimed at their soles (no pop when the support count changes).
#  - 'swing' contact: a stepping foot travels from where it actually left the floor to its plant target, lifting first and
#    landing last (vertical at both ends), aimed by the same leg IK.
#  - free frames after the first contact continue from the solved root (no snap back to the authored path on a lift-off).
# Angles in RosterMotion J units (character-space Euler XYZ degrees), Pos = root offset studs (y 0 = standing, z+ = back).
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


def slerpR(A, B, u):
    Rr = A.T @ B; c = max(-1, min(1, (np.trace(Rr) - 1) / 2)); ang = math.acos(c)
    if ang < 1e-6: return B
    ax = np.array([Rr[2, 1] - Rr[1, 2], Rr[0, 2] - Rr[2, 0], Rr[1, 0] - Rr[0, 1]]) / (2 * math.sin(ang))
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); a = ang * u
    return A @ (np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K)


def ease(kind, u):
    if kind == 'l': return u
    if kind == 'i': return u * u
    if kind == 'i3': return u * u * u
    if kind == 'o': return 1 - (1 - u) ** 2
    if kind == 'o3': return 1 - (1 - u) ** 3
    return u * u * (3 - 2 * u)  # 's'


def _ek(k): return k[2] if len(k) > 2 else 's'


def samp(keys, t):
    # keys: [(t, value, ease_into_this_key)]
    if t <= keys[0][0]: return list(keys[0][1])
    if t >= keys[-1][0]: return list(keys[-1][1])
    for i in range(len(keys) - 1):
        a, b = keys[i], keys[i + 1]
        if a[0] <= t <= b[0]:
            span = b[0] - a[0]; u = (t - a[0]) / span; kind = _ek(b)
            if kind != 'c':
                e = ease(kind, u); return [x + (y - x) * e for x, y in zip(a[1], b[1])]
            out = []
            for ax in range(len(a[1])):
                va, vb = a[1][ax], b[1][ax]; slope = (vb - va) / span
                m0 = m1 = 0.0
                if i > 0 and _ek(a) == 'c':
                    p = keys[i - 1]; m0 = (vb - p[1][ax]) / (b[0] - p[0])
                if i + 2 < len(keys) and _ek(keys[i + 2]) == 'c':
                    q = keys[i + 2]; m1 = (q[1][ax] - va) / (q[0] - a[0])
                # monotone clamp (same rule as RosterMotion's sampler): no reversal inside a segment
                m0 = 0 if m0 * slope <= 0 else math.copysign(min(abs(m0), abs(slope) * 3), slope)
                m1 = 0 if m1 * slope <= 0 else math.copysign(min(abs(m1), abs(slope) * 3), slope)
                u2, u3 = u * u, u * u * u
                out.append((2 * u3 - 3 * u2 + 1) * va + (u3 - 2 * u2 + u) * span * m0 + (-2 * u3 + 3 * u2) * vb + (u3 - u2) * span * m1)
            return out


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


def swing_target(sw, t):
    # sw = (t0, t1, A(x, z, y0), B(x, z), lift): lift first, travel, land last (vertical at both ends). y0 = the height the
    # sole had when the swing began (0 for a step off the floor, the airborne height for a reach to a landing).
    t0, t1, A, B, lift = sw; u = min(1, max(0, (t - t0) / (t1 - t0)))
    h = min(1, max(0, (u - .15) / .6)); h = h * h * (3 - 2 * h)
    y0 = A[2] if len(A) > 2 else 0.0; d = u * u * (3 - 2 * u)
    y = (1 - d) * y0 + lift * math.sin(math.pi * min(1.0, u / .85)) ** .5
    return (A[0] + (B[0] - A[0]) * h, A[1] + (B[1] - A[1]) * h), y, u


D = float(np.linalg.norm(np.array(OFF['RLeg']) + np.array([0, -1, 0])))  # hip pivot -> sole centre
CONT = {}  # last knee/fist correction per limb (reset per build)


def aim_leg(Rt, pt, l, Rl, tg, reach_only=False):
    """Aim leg l at a stepping-foot target (x, z[, lift]). R6 pendulum: the sole rides the straight path at the rigid leg's
    natural height (it rises by itself as the hip moves away). Only where the natural height would be below the wanted
    clearance does the foot go further out from the hip; when the path passes under the leg it is nudged OUTWARD (away from
    the body), continuously, so it never sinks into the floor, never crosses the body and never flips through the hip."""
    dvl = np.array(OFF[l]) + np.array([0, -1, 0]); sgn = 1.0 if l == 'RLeg' else -1.0
    out = Rt @ np.array([sgn, 0, 0]); out = np.array([out[0], 0, out[2]]); out /= np.linalg.norm(out)
    for _ in range(3):
        lift = tg[2] if len(tg) > 2 else 0.0; th = tilt_h(Rt @ Rl)
        H = pt + Rt @ np.array(PIV[l]); want = th + lift
        if reach_only:
            P = np.array([tg[0], want, tg[1]])
        else:
            v = np.array([tg[0] - H[0], 0, tg[1] - H[2]])
            N = -out * .5  # the sole sits 0.5 inward of the hip pivot when the leg hangs straight
            k = max(0.0, .5 - float(np.linalg.norm(v - N))) / .5
            hz = v + out * (k * .6); n = float(np.linalg.norm(hz)); hz = hz / n if n > 1e-9 else out
            dy = H[1] - want
            rw = math.sqrt(D * D - dy * dy) if dy < D else 0.0
            r = min(D * .999, max(float(np.linalg.norm(v)), rw))
            P = np.array([H[0] + hz[0] * r, H[1] - math.sqrt(D * D - r * r), H[2] + hz[2] * r])
        Rl = arc(Rl @ dvl, Rt.T @ (P - H)) @ Rl
    return Rl


def solve_frame(P, mode, tgt, pos_auth, anchor, prevW=None, keep='xz'):
    Rt = E(P['Root']); R = {j: E(P[j]) for j in J if j != 'Root'}
    pins = [l for l in ('RLeg', 'LLeg') if mode.get(l) == 'pin']
    swings = [l for l in ('RLeg', 'LLeg') if mode.get(l) == 'swing']
    pt = anchor.copy()
    for outer in range(2):
        if pins or swings:
            # pins: the planted sole; swings: the PLANT point on the floor (not the lifted foot), weighted in late in the swing
            # sole heights use LAST frame's solved leg tilt (temporally coherent; iterating tilt and root oscillates when the
            # feet are close under the hips, where the two-sole root circle is ill-conditioned)
            th = {l: tilt_h(prevW[l]) if prevW and l in prevW and outer == 0 else tilt_h(Rt @ R[l]) for l in pins + swings}
            if len(th) == 2:  # equal sole heights: unequal corner heights tilt the root circle and slide the hips sideways
                m = max(th['RLeg'], th['LLeg']); th['RLeg'] = th['LLeg'] = m  # higher one: never sink
            W = {l: np.array([tgt[l][0], th[l], tgt[l][1]]) for l in pins}
            for l in swings: W[l] = np.array([tgt[l][4], th[l], tgt[l][5]])
            # a stepping foot pulls the root toward a reachable plant over the second half of its swing (no pop on the plant)
            wt = {l: 1.0 for l in pins}
            for l in swings:
                u = min(1.0, max(0.0, (tgt[l][3] - .25) / .45)); wt[l] = u * u * (3 - 2 * u)
            # closest reachable root to the authored anchor, solved exactly: one planted sole = nearest point on its reach
            # sphere (|hip - sole| = leg length); two = nearest point on the spheres' intersection circle. A late-swing
            # foot's plant point is blended in by its weight (root solved with and without it), then the planted sole is
            # re-satisfied exactly, so the root glides toward a reachable plant with no pop.
            def project(A, legs):
                # keep the authored HORIZONTAL position, give up height (owner crouch rule: the drop comes from leg pitch and
                # root height, never from the hips sliding sideways into the splits)
                C = [W[l] - Rt @ np.array(PIV[l]) for l in legs]
                if len(C) == 1 and keep == 'xy':  # crouch: keep side and height, the hips move fore/aft (sit into it)
                    r2 = D * D - (A[0] - C[0][0]) ** 2 - (A[1] - C[0][1]) ** 2
                    if r2 > 0:
                        dz = math.sqrt(r2); z1, z2 = C[0][2] + dz, C[0][2] - dz
                        return np.array([A[0], A[1], z1 if abs(z1 - A[2]) < abs(z2 - A[2]) else z2])
                if len(C) == 1:
                    h = np.array([A[0] - C[0][0], 0, A[2] - C[0][2]]); n = np.linalg.norm(h)
                    if n < D * .999: return np.array([A[0], C[0][1] + math.sqrt(D * D - n * n), A[2]])
                    return C[0] + h / n * D * .999 + np.array([0, D * math.sqrt(1 - .998), 0])
                d = np.linalg.norm(C[1] - C[0]); M = (C[0] + C[1]) / 2
                nrm = (C[1] - C[0]) / max(d, 1e-9); rho = math.sqrt(max(0.0, D * D - (d / 2) ** 2))
                e1 = np.cross(nrm, [0, 1., 0]); e1 = e1 / np.linalg.norm(e1) if np.linalg.norm(e1) > 1e-6 else np.array([1., 0, 0])
                e2 = np.cross(nrm, e1)
                th = np.linspace(0, 2 * math.pi, 2881)[:-1]
                P = M[None, :] + rho * (np.cos(th)[:, None] * e1[None, :] + np.sin(th)[:, None] * e2[None, :])
                dv = P - A[None, :]
                wy, wz = (.6, .03) if keep == 'xy' else (.05, .6)
                cost = dv[:, 0] ** 2 + wy * dv[:, 1] ** 2 + wz * dv[:, 2] ** 2
                cost += 50 * (P[:, 1] < M[1]) * (M[1] - P[:, 1]) ** 2  # hips above the feet
                return P[int(np.argmin(cost))]
            p0 = project(anchor.copy(), pins) if pins else anchor.copy()
            ws = max([wt[l] for l in swings] or [0]) if pins else 0  # an airborne reach for the floor never steers the root
            pt = p0 if ws <= 0 else p0 + (project(anchor.copy(), pins + [l for l in swings if wt[l] > 0]) - p0) * ws
            if ws > 0 and pins: pt = project(pt, pins)  # planted soles stay exactly reachable
        for l in pins:  # aim exactly at the sole point the root was solved for: the sole lands on it (no drift)
            dvl = np.array(OFF[l]) + np.array([0, -1, 0]); H = pt + Rt @ np.array(PIV[l])
            R[l] = arc(R[l] @ dvl, Rt.T @ (W[l] - H)) @ R[l]
        for l in swings:
            # the swing leg follows its AUTHORED keys mid-air; IK owns lift-off (eases off the start spot) and arrival
            # (eases onto the plant point, which the root already reaches)
            u = tgt[l][3]; dvl = np.array(OFF[l]) + np.array([0, -1, 0]); H = pt + Rt @ np.array(PIV[l]); Ra0 = R[l]
            WA = np.array([tgt[l][6], tilt_h(Rt @ Ra0) + tgt[l][2], tgt[l][7]]); RA = arc(Ra0 @ dvl, Rt.T @ (WA - H)) @ Ra0
            WB = np.array([tgt[l][4], tilt_h(Rt @ Ra0), tgt[l][5]]); RB = arc(Ra0 @ dvl, Rt.T @ (WB - H)) @ Ra0
            wa = 1 - min(1.0, u / .3); wa = wa * wa * (3 - 2 * wa)
            wb = min(1.0, max(0.0, (u - .62) / .33)); wb = wb * wb * (3 - 2 * wb)
            Rc = slerpR(Ra0, RA, wa) if wa > 0 else Ra0
            if wb > 0: Rc = slerpR(Rc, RB, wb)
            R[l] = Rc
    for l in [l for l in ('RLeg', 'LLeg') if mode.get(l) == 'reach']:
        x, z, u = tgt[l]; dvl = np.array(OFF[l]) + np.array([0, -1, 0]); H = pt + Rt @ np.array(PIV[l])
        Ra = aim_leg(Rt, pt, l, R[l], (x, z, 0.0))  # never aims through the floor when the hip is already low
        w = u * u * (3 - 2 * u); R[l] = slerpR(R[l], Ra, w)
    for j, m in mode.items():
        if m in ('knee', 'fist'):
            def f(dg, j=j):
                Rj = Rx(math.radians(dg)) @ R[j]; c, Rw, _ = limb(Rt, pt, j, Rj); return low(c, Rw, SIZE[j])
            grid = np.linspace(-110, 110, 89); vals = [f(g) for g in grid]; best = None
            for i in range(len(grid) - 1):
                if (vals[i] >= 0) != (vals[i + 1] >= 0):
                    a, b = grid[i], grid[i + 1]
                    for _ in range(30):
                        mid = (a + b) / 2
                        if (f(a) >= 0) != (f(mid) >= 0): b = mid
                        else: a = mid
                    r = (a + b) / 2
                    ref = CONT.get(j, 0.0)  # the root nearest last frame's correction (no hopping between solutions)
                    if best is None or abs(r - ref) < abs(best - ref): best = r
            if best is not None: R[j] = Rx(math.radians(best)) @ R[j]; CONT[j] = best
    out = {'Root': P['Root'], 'Pos': list(pt - BASE)}
    for j in J:
        if j != 'Root': out[j] = R[j]
    return out


def build(spec):
    L = spec['length']; N = int(round(L * FPS)) + 1; frames = []; prevE = {}; prevPt = None; prevAuth = None
    CONT.clear(); first = spec['events'].get('land', spec['events']['impact']); lastSole = {}; swingA = {}; lastCon = {}; prevW = {}
    for f in range(N):
        t = f / FPS
        P = {j: samp(spec['keys'][j], max(0, t - spec.get('lag', {}).get(j, 0))) for j in J}
        pos = samp(spec['pos'], t)
        mode = {}; tgt = {}
        for c in spec['contacts']:
            a, b, m = c
            if a - 1e-6 <= t < b - 1e-6:
                for k, v in m.items():
                    if isinstance(v, tuple) and v[0] == 'swing':
                        if (k, a) not in swingA: swingA[(k, a)] = lastSole.get(k, v[1])
                        (x, z), y, u = swing_target((a, b, swingA[(k, a)], v[1], v[2]), t)
                        A0 = swingA[(k, a)]; mode[k] = 'swing'; tgt[k] = (x, z, y, u, v[1][0], v[1][1], A0[0], A0[1])
                    elif isinstance(v, tuple) and v[0] == 'reach':  # airborne leg turns toward its plant point
                        mode[k] = 'reach'; tgt[k] = (v[1][0], v[1][1], (t - a) / (b - a))
                    elif v == 'hold':  # pin the sole where it is when the interval starts (a knee turning into a foot plant)
                        if (k, a) not in swingA: swingA[(k, a)] = lastSole.get(k)
                        mode[k] = 'pin'; tgt[k] = swingA[(k, a)][:2]
                    elif isinstance(v, tuple): mode[k] = 'pin'; tgt[k] = v
                    else: mode[k] = v
        contactSeen = t >= first - 1e-6 or spec.get('groundStart')
        # the solved root carries its offset from the authored path forward and lets it decay back (no snap, no ratchet)
        anchor = BASE + np.array(pos, float)
        if prevPt is not None and contactSeen: anchor = anchor + (prevPt - BASE - prevAuth) * spec.get('decay', .9)
        keep = next((k for (a, b, k) in spec.get('keep', []) if a - 1e-6 <= t < b - 1e-6), 'xz')
        o = solve_frame(P, mode, tgt, pos, anchor, prevW, keep)
        # a limb leaving a contact (pin/swing/knee/fist) eases from its last solved rotation into its authored keys
        for j in ('Right', 'Left', 'RLeg', 'LLeg'):
            if mode.get(j) and mode.get(j) != 'reach': lastCon[j] = (t, o[j])
            elif j in lastCon:
                t0, R0 = lastCon[j]; u = (t - t0) / spec.get('release', .25)
                if u < 1: o[j] = slerpR(R0, o[j], u * u * (3 - 2 * u))
        prevPt = BASE + np.array(o['Pos']); prevAuth = np.array(pos, float)
        row = {'Root': o['Root'], 'Pos': o['Pos']}
        Rt = E(o['Root']); prevW = {l: Rt @ o[l] for l in ('RLeg', 'LLeg')}
        for j in J:
            if j == 'Root': continue
            row[j] = euler(o[j], prevE.get(j)); prevE[j] = row[j]
            if j in ('RLeg', 'LLeg'):
                c, Rw, _ = limb(Rt, prevPt, j, o[j]); s = sole(c, Rw)
                lastSole[j] = (float(s[0]), float(s[2]), max(0.0, float(low(c, Rw, SIZE[j]))))
        row['_mode'] = mode; frames.append(row)
    if not spec.get('groundStart'):
        # airborne -> contact continuity: blend the authored airborne Pos into the solved landing Pos over the last 0.3 s
        imp = first; ii = int(math.ceil(imp * FPS - 1e-6)); blend = spec.get('landBlend', .3)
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


def splay(row, leg):
    # outward hip roll of a leg in torso space (owner crouch rule: <= 20 deg when the root is > 0.6 below standing)
    d = E(row[leg]) @ np.array([0, -1, 0]); s = 1 if leg == 'RLeg' else -1
    return math.degrees(math.asin(max(-1, min(1, s * d[0]))))


def report(frames, skip=()):
    rep = {'step': 0, 'stepAt': None, 'big': [], 'below': [], 'drift': {}, 'splay': 0, 'splayAt': None}
    for i in range(1, len(frames)):
        for j in J:
            Ra, Rb = E(frames[i - 1][j]), E(frames[i][j]); c = (np.trace(Ra.T @ Rb) - 1) / 2
            d = math.degrees(math.acos(max(-1, min(1, c))))
            t = i / FPS
            if any(a <= t <= b for a, b in skip): continue
            if d > rep['step']: rep['step'] = d; rep['stepAt'] = (round(t, 3), j)
            if d > 30: rep['big'].append((round(t, 3), j, round(d, 1)))
    soles = {'RLeg': [], 'LLeg': []}
    for i, fr in enumerate(frames):
        if fr['Pos'][1] < -.6:
            for l in ('RLeg', 'LLeg'):
                s = splay(fr, l)
                if s > rep['splay']: rep['splay'] = round(s, 1); rep['splayAt'] = (round(i / FPS, 3), l)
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


def draw_actor(d, fr, ox, oy, yaw, scale):
    a = math.radians(yaw); fwd = np.array([-math.sin(a), 0, math.cos(a)]); right = np.array([-math.cos(a), 0, -math.sin(a)])
    polys = []
    for (j, c, R, s) in fk(fr):
        cs = corners(c, R, s)
        for fc in FACES:
            pts = [cs[k] for k in fc]; depth = np.mean([np.dot(p, fwd) for p in pts])
            polys.append((depth, [(ox + np.dot(p, right) * scale, oy - p[1] * scale) for p in pts], COL[j]))
    polys.sort(key=lambda x: -x[0])
    for dep, pts, c in polys: d.polygon(pts, fill=c, outline=(15, 15, 15))


def render(frames, times, path, yaws=(90, 0, -30), scale=17, labels=None):
    # yaw 0 = camera in front of the hero (on -Z); -30 = the stage's front-left side; 90 = profile
    W, H = 150, 190; img = Image.new('RGB', (W * len(times), H * len(yaws)), (28, 30, 36)); d = ImageDraw.Draw(img)
    for col, t in enumerate(times):
        fr = frames[min(len(frames) - 1, int(round(t * FPS)))]
        for row, yaw in enumerate(yaws):
            ox, oy = col * W + W // 2, row * H + H - 20
            d.line([(col * W + 6, oy), (col * W + W - 6, oy)], fill=(140, 140, 140))
            draw_actor(d, fr, ox, oy, yaw, scale)
            lab = "t=%.2f y=%d" % (t, yaw)
            if labels and row == 0 and labels.get(col): lab += " " + labels[col]
            d.text((col * W + 4, row * H + 2), lab, fill=(230, 230, 230))
    img.save(path)


def strip(frames, path, yaw=-25, every=.1, cols=12, scale=16, title=''):
    # normal-timing strip: one cell every `every` s, read left to right, top to bottom
    times = [round(k * every, 3) for k in range(int(round((len(frames) - 1) / FPS / every)) + 1)]
    W, H = 128, 205; rows = (len(times) + cols - 1) // cols
    img = Image.new('RGB', (W * cols, H * rows + 18), (28, 30, 36)); d = ImageDraw.Draw(img)
    d.text((4, 3), title, fill=(255, 220, 120))
    for k, t in enumerate(times):
        fr = frames[min(len(frames) - 1, int(round(t * FPS)))]; cx, cy = (k % cols) * W, (k // cols) * H + 18
        oy = cy + H - 16; d.line([(cx + 4, oy), (cx + W - 4, oy)], fill=(120, 120, 120))
        draw_actor(d, fr, cx + W // 2, oy, yaw, scale); d.text((cx + 3, cy + 2), "%.1f" % t, fill=(230, 230, 230))
    img.save(path)


def gif(frames, path, yaw=-25, scale=24):
    # real-time 30 fps preview for a human viewer (not reviewable as motion by the author's still-image tools)
    ims = []
    for fr in frames:
        im = Image.new('RGB', (260, 300), (28, 30, 36)); d = ImageDraw.Draw(im); oy = 280
        d.line([(10, oy), (250, oy)], fill=(140, 140, 140)); draw_actor(d, fr, 130, oy, yaw, scale); ims.append(im)
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=33, loop=0)


def bake(frames, keep=()):
    out = {}
    for j in J + ('Pos',):
        keys = [[round(i / FPS, 4)] + [round(float(x), 3 if j == 'Pos' else 2) for x in fr[j]] + ['l'] for i, fr in enumerate(frames)]
        slim = [keys[0]]
        for k in range(1, len(keys) - 1):
            a, b, c = slim[-1], keys[k], keys[k + 1]
            u = (b[0] - a[0]) / (c[0] - a[0])
            ok = all(abs(a[x] + (c[x] - a[x]) * u - b[x]) < (.004 if j == 'Pos' else .1) for x in (1, 2, 3))
            if not ok or any(abs(b[0] - e) < 1e-3 for e in keep): slim.append(b)
        slim.append(keys[-1])
        out[j] = slim
    return out
