# 330: swing-foot drag check on the BAKED keys (fk.py sampler): frames inside a step where a sole is within 0.03 of the
# floor (touching) yet moves more than 0.04 horizontally in one frame = a visible drag/skate. 0.03-0.12 = skimming.
import json, sys, numpy as np, fk as F, specs330 as S, bake330 as B, mvp330_anim as M
res = {}
for sp in S.ALL:
    fr = M.build(sp); tr = M.bake(fr, list(sp['events'].values())); N = int(round(sp['length'] * 30)) + 1
    prev = {}; drag = []; skim = []
    for f in range(N):
        t = f / 30; o, P = F.parts(tr, t)
        for L in ('RLeg', 'LLeg'):
            low, sole, _ = F.legstats(o[L]); m = fr[f]['_mode'].get(L)
            if L in prev and m == 'swing':
                d = float(np.linalg.norm((sole - prev[L])[[0, 2]]))
                if low < .03 and d > .04: drag.append((round(t, 3), L, round(float(low), 3), round(d, 3)))
                elif low < .12 and d > .04: skim.append((round(t, 3), L, round(float(low), 3), round(d, 3)))
            prev[L] = sole
    res[sp['id']] = {'dragFrames': drag, 'skimFrames': skim}
    print(sp['id'], 'drag', drag, '\n   skim', len(skim), skim[:6])
if '--write' in sys.argv:
    c = json.load(open('../checks_330.json'))
    for k, v in res.items(): c[k]['swingFoot_dragUnder0.03_skim0.03to0.12'] = v
    json.dump(c, open('../checks_330.json', 'w'), indent=1, default=str)
