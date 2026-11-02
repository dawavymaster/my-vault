import sys, mvp330_anim as M, specs330 as S, numpy as np
for sp in S.ALL:
  if sys.argv[1:] and sp['id'] not in sys.argv[1:]: continue
  fr=M.build(sp); r=M.report(fr, skip=sp.get('skip', [])); out={}
  for i,rr in enumerate(fr):
    for j,m in rr['_mode'].items():
      if m in ('fist','knee'):
        b=[x for x in M.fk(rr) if x[0]==j][0]; out.setdefault(j,[]).append(round(float(M.low(b[1],b[2],b[3])),2))
  print(sp['id'], 'step %.1f@%s'%(r['step'],r['stepAt']), 'big',r['big'][:5], 'below',len(r['below']), r['below'][:2], 'splay',r['splay'],r['splayAt'],
        'contact', {j:(min(v),max(v)) for j,v in out.items()}, 'drift', {l:[(a,b,c,d) for a,b,c,d in v if c>.01 or d>.01] for l,v in r['drift'].items()})
