# 330: build the five variations, bake 30 fps keys, write ../MVPClips330.lua, re-check the BAKED keys with the independent
# Hermite sampler in fk.py (ported from MVPStage310.sampleTrack), write ../checks_330.json, and render the evidence.
import json, os, math
import numpy as np
import mvp330_anim as M, specs330 as S, fk as F

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); EVD = os.path.join(ROOT, 'evidence')
os.makedirs(EVD, exist_ok=True)
J = M.J
# deliberate fast intervals allowed above ~30 deg/frame (listed in README/checks)
EXC = {'V1': [(1.90, 2.00, 'Right', 'fist-to-sky whip')], 'V2': [(1.90, 2.04, 'Right', 'roar arm fling'), (1.90, 2.04, 'Left', 'roar arm fling'), (1.80, 1.94, 'RLeg', 'stomp drive-down')],
       'V3': [(0.0, 0.56, '*', 'front flip spin')]}
LIMIT = 31.0  # "about 30 deg per frame"


def meta_of(sp):
    ev = sp['events']; fl = sp['flavour']
    land = ev.get('land', ev['impact'])
    impact = None if fl in ('Power', 'Walk') else ev['impact']
    beats = {k: v for k, v in ev.items() if k not in ('land', 'impact', 'coil', 'victory', 'hold')}
    return {'id': sp['id'], 'name': sp['name'], 'land': land, 'impact': impact, 'coil': ev['coil'], 'release': ev['victory'],
            'hold': ev['hold'], 'archetypeFlavour': fl, 'length': sp['length'], 'beats': beats}


def lua_val(v):
    if v is None: return 'nil'
    if isinstance(v, str): return '"%s"' % v
    if isinstance(v, dict): return '{' + ','.join('%s=%s' % (k, lua_val(x)) for k, x in v.items()) + '}'
    return '%g' % v


def fk_check(tr, length, start, name, ledger=()):
    N = int(round(length * 30)) + 1; prev = None; steps = []; below = []; soles = {'RLeg': [], 'LLeg': []}
    for f in range(N):
        t = f / 30; o, P = F.parts(tr, t)
        if prev:
            for j in J: steps.append((round(t, 3), j, F.geo(prev[j], P[j])))
        prev = P
        for part, m in o.items():  # every limb's 8 corners (fk.py's own check only looks at the legs)
            size = (2, 2, 1) if part == 'Torso' else ((1.25, 1.2, 1.2) if part == 'Head' else (1, 2, 1))
            hx, hy, hz = [s / 2 for s in size]
            lo = min((m @ np.array([x, y, z, 1]))[1] for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz))
            if lo < -.05: below.append((round(t, 3), part, round(float(lo), 3)))
        for L in ('RLeg', 'LLeg'):
            low, sole, _ = F.legstats(o[L]); soles[L].append((t, low, sole))
    drift = {}
    for L in ('RLeg', 'LLeg'):  # fk.py's planted rule: lowest leg corner within 0.12 of the floor, from the first contact on
        run = []; runs = []
        for t, low, sole in soles[L]:
            if t >= start - 1e-6 and low < .12: run.append((t, sole))
            else:
                if len(run) > 2: runs.append(run)
                run = []
        if len(run) > 2: runs.append(run)
        drift[L] = [(round(r[0][0], 2), round(r[-1][0], 2), round(max(np.linalg.norm(r[i][1][[0, 2]] - r[i - 1][1][[0, 2]]) for i in range(1, len(r))), 3),
                     round(float(np.linalg.norm(r[-1][1][[0, 2]] - r[0][1][[0, 2]])), 3)) for r in runs]
    # the same baked-key sampler, planted intervals taken from the contact ledger (pinned soles), not the 0.12 heuristic
    led = {}
    for L in ('RLeg', 'LLeg'):
        runs = []; run = []
        for t, low, sole in soles[L]:
            if any(a - 1e-6 <= t < b - 1e-6 and L in pins for a, b, pins in ledger): run.append((t, sole))
            else:
                if len(run) > 1: runs.append(run)
                run = []
        if len(run) > 1: runs.append(run)
        led[L] = [(round(r[0][0], 2), round(r[-1][0], 2), round(max(np.linalg.norm(r[i][1][[0, 2]] - r[i - 1][1][[0, 2]]) for i in range(1, len(r))), 3),
                   round(float(np.linalg.norm(r[-1][1][[0, 2]] - r[0][1][[0, 2]])), 3)) for r in runs]
    return steps, below, drift, led


def main():
    tracks = {}; events = {}; metas = {}; checks = {}
    for sp in S.ALL:
        fr = M.build(sp); rep = M.report(fr, skip=sp.get('skip', []))
        ev = sp['events']; keep = list(ev.values())
        tr = M.bake(fr, keep)
        tracks[sp['id']] = tr; metas[sp['id']] = meta_of(sp)
        events[sp['id']] = {'impact': ev.get('land', ev['impact']) if sp['flavour'] in ('Power', 'Walk') else ev['impact'],
                            'coil': ev['coil'], 'victory': ev['victory'], 'hold': ev['hold'], **({'plant': ev['plant']} if 'plant' in ev else {})}
        # independent re-check of the baked keys
        start = 0.0 if sp.get('groundStart') else metas[sp['id']]['land']
        ledger = [(a, b, [k for k, v in m.items() if (isinstance(v, tuple) and v[0] not in ('swing', 'reach')) or v == 'hold'])
                  for a, b, m in sp['contacts']]
        steps, below, drift, led = fk_check(tr, sp['length'], start, sp['id'], ledger)
        exc = EXC.get(sp['id'], [])
        def excused(t, j): return next((d for a, b, jj, d in exc if a - 1e-6 <= t <= b + 1e-6 and (jj == '*' or jj == j)), None)
        over = [(t, j, round(d, 1), excused(t, j)) for t, j, d in steps if d > LIMIT]
        worst = max((d for t, j, d in steps if not excused(t, j)), default=0)
        worstAt = next(((t, j) for t, j, d in steps if not excused(t, j) and d == worst), None)
        checks[sp['id']] = {
            'name': sp['name'], 'length': sp['length'], 'keys': {j: len(tr[j]) for j in tr},
            'fk_baked': {'maxJointStepDegPerFrame_excludingListed': round(worst, 1), 'at': worstAt,
                         'over31_all': over, 'listedExceptions': [[a, b, j, d] for a, b, j, d in exc],
                         'limbCornersBelowMinus0.05': below[:20], 'belowCount': len(below), 'ledgerPinnedDrift_from_to_perFrame_total': led,
                         'heuristicLowFootDrift_from_to_perFrame_total': drift,
                         'heuristicRule': 'fk.py rule: any leg whose lowest corner is < 0.12 above the floor from %.2f s counts as planted (also catches lift-off/touch-down frames of steps)' % start},
            'solver': {'maxStep': round(rep['step'], 1), 'at': rep['stepAt'], 'below': len(rep['below']), 'maxHipSplayWhenRootBelow0.6': rep['splay'],
                       'pinnedDrift_from_to_perFrame_total': rep['drift']}}
        # evidence
        lab = {}
        times = sorted(set(round(v, 2) for v in ev.values()) | {.3, .45, 2.8, 4.0, 4.6}); times = [t for t in times if t <= sp['length']]
        lab = {i: k for i, t in enumerate(times) for k, v in ev.items() if abs(round(v, 2) - t) < 1e-6}
        M.render(fr, times, os.path.join(EVD, 'solver %s %s poses.png' % (sp['id'], sp['name'])), labels=lab)
        M.strip(fr, os.path.join(EVD, 'strip %s %s front-left 0.1s.png' % (sp['id'], sp['name'])), yaw=-30,
                title='%s %s - every 0.1 s at normal timing, front-left view (stage camera side). Read left to right.' % (sp['id'], sp['name']))
        M.strip(fr, os.path.join(EVD, 'strip %s %s profile 0.1s.png' % (sp['id'], sp['name'])), yaw=90,
                title='%s %s - every 0.1 s, profile view (hero faces right).' % (sp['id'], sp['name']))
        M.gif(fr, os.path.join(EVD, 'preview %s %s 30fps.gif' % (sp['id'], sp['name'])), yaw=-30)
        fb = checks[sp['id']]['fk_baked']
        print(sp['id'], 'max', fb['maxJointStepDegPerFrame_excludingListed'], fb['at'], 'unlisted>31', [o for o in fb['over31_all'] if not o[3]],
              'below', fb['belowCount'], fb['limbCornersBelowMinus0.05'][:3])
        print('   ledger', led)
        print('   heuristic', drift)
    write_lua(tracks, events, metas)
    json.dump(checks, open(os.path.join(ROOT, 'checks_330.json'), 'w'), indent=1, default=str)


HDR = r'''-- 330: MVPClips330 - five MVP celebration variations for R6 (drop-in for MVPClips310; same RosterMotion keyframe format).
-- Owner request 2026-10-25: "improve the MVP cutscene animations, add like 5 variations". Authored offline as key poses in a
-- Python R6 solver (SmashBrain/07 Game Design and Combat/SMASH Systems/Media/MVP 330/anim/source: specs330.py, mvp330_anim.py, bake330.py), baked at 30 fps:
-- {t, rx, ry, rz, "l"} per joint (character-space Euler XYZ degrees, linear between baked frames), Pos = root offset in studs.
--   V1 Superhero landing (Flier)  cannonball drop -> three-point landing (right fist + left foot, right knee tucked) -> head stays
--       bowed, then snaps up to the lens -> push-off and a real step -> fist to the sky -> fists-clenched ready stance
--   V2 Ground-pound roar (Heavy)  hammer fall -> two-fist smash in a deep tucked crouch -> heaves -> hunched rise -> knee lift
--       with wrists crossed -> STOMP + arms flung up and wide + head back (roar) -> arms crossed, chin down
--   V3 Acrobat (Agile)            tucked front flip, arms wide at the apex -> Spider perch, left hand planted, right arm out ->
--       scans, finds the lens -> pop up (back foot steps under) into a point at the lens -> two-finger salute off the brow
--   V4 Power-up (Power)           slow descent, soft touchdown (no hit-stop) -> two steps out to a wide stance -> gather (fists
--       back, torso curls) -> clench -> release (arms spread, chest out, head back) -> lift-off into a low hover
--   V5 Swagger walk-in (Walk)     no drop-in: starts standing at the back of the podium top (z +2.5), three steps toward the
--       lens with real plants -> settle step -> shoulders wind, then turn to camera -> left hand on hip, head tilt, one nod
-- Old archetype keys stay: tracks/events.Flier = V1, .Heavy = V2, .Agile = V3, so MVPStage310 keeps working unchanged.
-- Meta[id] = {id, name, land, impact (nil = no hit-stop), coil, release, hold, archetypeFlavour, length, beats} in CLIP seconds
-- (a stage that holds the clip clock for a hit-stop at `impact` must add that hold to later clip times).
-- Checks (re-run on these baked keys, see checks_330.json): joint change <= ~30 deg/frame except the listed V1 fist whip,
-- V2 arm fling and V3 flip spin; no limb corner more than 0.05 below the floor; planted soles drift <= 0.04/frame, <= 0.06 total.
-- Not a Moon/Eclipse export and not yet played in Studio: the lead installs and Play-tests.'''


def write_lua(tracks, events, metas):
    def row(k): return '{' + ','.join(('"%s"' % x) if isinstance(x, str) else ('%g' % x) for x in k) + '}'
    ids = [sp['id'] for sp in S.ALL]
    out = [HDR, 'local M={length=%g,' % max(sp['length'] for sp in S.ALL), ' tracks={']
    for vid in ids:
        tr = tracks[vid]; out.append(' %s={' % vid + ','.join('%s={%s}' % (j, ','.join(row(k) for k in tr[j])) for j in J + ('Pos',)) + '},')
    out.append(' },')
    out.append(' events={' + ','.join('%s=%s' % (v, lua_val(events[v])) for v in ids) + '},')
    out.append(' Meta={' + ','.join('%s={%s}' % (v, ','.join('%s=%s' % (k, lua_val(x)) for k, x in metas[v].items())) for v in ids) + '},')
    out.append(' Variants={' + ','.join('"%s"' % v for v in ids) + '},')
    out.append('}')
    out.append('for old,new in pairs({Flier="V1",Heavy="V2",Agile="V3"})do M.tracks[old]=M.tracks[new];M.events[old]=M.events[new];M.Meta[old]=M.Meta[new] end')
    out.append('''-- a random variant id different from lastId (any id when lastId is nil or unknown); rng = optional Random object
function M.pick(lastId,rng)
 local pool={}
 for _,id in M.Variants do if id~=lastId then table.insert(pool,id) end end
 if #pool==0 then pool=M.Variants end
 local i=rng and rng:NextInteger(1,#pool) or math.random(1,#pool)
 return pool[i]
end
return M''')
    open(os.path.join(ROOT, 'MVPClips330.lua'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
