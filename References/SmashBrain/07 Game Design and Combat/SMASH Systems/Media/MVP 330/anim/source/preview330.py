# 330: quick iteration: build one or all variations, print the solver report, render pose sheets and timing strips.
# usage: python preview330.py [V1 V2 ...]
import sys, os, json
import mvp330_anim as M, specs330 as S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'evidence')
os.makedirs(OUT, exist_ok=True)
want = sys.argv[1:] or [s['id'] for s in S.ALL]
for spec in S.ALL:
    if spec['id'] not in want: continue
    fr = M.build(spec); r = M.report(fr, skip=spec.get('skip', []))
    print(spec['id'], 'step %.1f at %s' % (r['step'], r['stepAt']), 'big', r['big'][:8], 'below', r['below'][:6],
          'splay', r['splay'], r['splayAt'], 'drift', json.dumps(r['drift']))
    ev = spec['events']; keyt = sorted(set([.3, .45] + [round(v, 2) for v in ev.values()] + [ev['impact'] + .1, ev['victory'] + .1, 2.8, 4.0, 4.6]))
    keyt = [t for t in keyt if t <= spec['length']]
    lab = {i: k for i, t in enumerate(keyt) for k, v in ev.items() if abs(v - t) < 1e-6}
    M.render(fr, keyt, os.path.join(OUT, 'solver %s %s poses.png' % (spec['id'], spec['name'])), yaws=(90, 0, -30), labels=lab)
    M.strip(fr, os.path.join(OUT, 'strip %s %s front-left 0.1s.png' % (spec['id'], spec['name'])), yaw=-30,
            title='%s %s - every 0.1 s at normal timing, front-left view (stage camera side). Read left to right.' % (spec['id'], spec['name']))
    M.strip(fr, os.path.join(OUT, 'strip %s %s profile 0.1s.png' % (spec['id'], spec['name'])), yaw=90,
            title='%s %s - every 0.1 s, profile view (hero faces right).' % (spec['id'], spec['name']))
