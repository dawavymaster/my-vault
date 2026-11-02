"""Offline research validator, NOT a Roblox exporter or visual-quality judge.

The contract deliberately permits only cosmetic particle bursts. It checks a
small authored brief before a future engine adapter could consume it.
"""
from pathlib import Path
import json, math, copy, datetime

def number(x):
 if type(x) not in (int,float):return False
 try:return math.isfinite(x)
 except (OverflowError,ValueError):return False
def integer(x):return type(x) is int

def validate(m):
 e=[]
 def need(ok,msg):
  if not ok:e.append(msg)
 if not isinstance(m,dict):return ['manifest must be an object']
 need(m.get('schema')=='smash-vfx-brief-0.1','unsupported schema')
 need(m.get('scope')=='cosmetic-only','scope must be cosmetic-only')
 need(m.get('units')=={'time':'seconds','distance':'studs'},'explicit seconds/studs units required')
 need(m.get('gameplayMutations')==[],'cosmetic brief must contain no gameplay mutations')
 need(integer(m.get('seed')) and 0<=m.get('seed',-1)<2**31,'seed must be an integer in range')
 cleanup=m.get('cleanupSeconds');need(number(cleanup) and 0<cleanup<=10,'cleanup must be finite, positive and <=10s for this exercise')
 if not number(cleanup) or cleanup<=0:return e
 budget=m.get('declaredParticleBudget');need(integer(budget) and 0<budget<=256,'exercise particle budget must be 1..256')
 attachments=m.get('attachments')
 if not isinstance(attachments,list) or not all(isinstance(x,str) and x for x in attachments):
  e.append('attachments must be nonempty names');attachments=[]
 need(bool(attachments) and len(attachments)==len(set(attachments)),'unique attachment names required')
 layers=m.get('layers')
 if not isinstance(layers,list) or not layers:return e+['nonempty layer array required']
 need(len(layers)<=8,'exercise permits at most eight layers')
 names=[];total=0
 for i,l in enumerate(layers):
  prefix=f'layer {i}: '
  if not isinstance(l,dict):e.append(prefix+'must be an object');continue
  name=l.get('name');need(isinstance(name,str) and bool(name),prefix+'name required');names.append(str(name))
  need(l.get('kind')=='particle-burst',prefix+'only particle-burst is implemented by this validator')
  need(l.get('attachment') in attachments,prefix+'attachment is undeclared')
  need(l.get('space') in ('world','attachment-local'),prefix+'space must be explicit')
  t=l.get('emitSeconds');life=l.get('lifetimeSeconds');count=l.get('count')
  need(number(t) and t>=0,prefix+'emitSeconds must be finite and nonnegative')
  need(number(life) and life>0,prefix+'lifetimeSeconds must be finite and positive')
  # Permit only insignificant floating-point boundary error in seconds.
  if number(t) and number(life):need(t+life<=cleanup+1e-9,prefix+'particle lifetime outlasts cleanup')
  need(integer(count) and count>0,prefix+'count must be positive integer')
  if integer(count) and count>0:total+=count
  curve=l.get('opacity')
  if not isinstance(curve,list) or len(curve)<2:e.append(prefix+'opacity needs at least two samples');continue
  good=all(isinstance(p,list) and len(p)==2 and all(number(v) for v in p) for p in curve)
  need(good,prefix+'opacity samples must be finite [normalizedAge, opacity] pairs')
  if not good:continue
  need(curve[0][0]==0 and curve[-1][0]==1,prefix+'opacity must cover normalized ages zero through one')
  need(all(0<=t<=1 and 0<=a<=1 for t,a in curve),prefix+'opacity values out of range')
  need(all(a[0]<b[0] for a,b in zip(curve,curve[1:])),prefix+'opacity ages must strictly increase')
  need(curve[-1][1]==0,prefix+'exercise requires transparent final state')
 need(len(names)==len(set(names)),'layer names must be unique')
 if integer(budget):need(total<=budget,'sum of burst counts exceeds declared budget')
 return e

BASE={
 'schema':'smash-vfx-brief-0.1','scope':'cosmetic-only',
 'units':{'time':'seconds','distance':'studs'},'gameplayMutations':[],
 'seed':7341,'cleanupSeconds':1.5,'declaredParticleBudget':32,
 'attachments':['PalmOrigin'],
 'layers':[
  {'name':'commit-mark','kind':'particle-burst','attachment':'PalmOrigin','space':'attachment-local','emitSeconds':0.0,'lifetimeSeconds':0.3,'count':1,'opacity':[[0,0],[0.2,0.8],[1,0]]},
  {'name':'release-accent','kind':'particle-burst','attachment':'PalmOrigin','space':'world','emitSeconds':0.22,'lifetimeSeconds':0.18,'count':1,'opacity':[[0,1],[0.4,0.6],[1,0]]},
  {'name':'secondary-motes','kind':'particle-burst','attachment':'PalmOrigin','space':'world','emitSeconds':0.25,'lifetimeSeconds':0.8,'count':12,'opacity':[[0,0.8],[0.5,0.3],[1,0]]}
 ]}

def experiments():
 rows=[]
 def case(name,fn,expected):
  m=copy.deepcopy(BASE);fn(m);errors=validate(m)
  passed=(not errors) if expected is None else any(expected in s for s in errors)
  rows.append({'case':name,'passed':passed,'expectedErrorContains':expected,'errors':errors})
 case('baseline brief',lambda m:None,None)
 case('undeclared attachment',lambda m:m['layers'][1].update(attachment='MissingHand'),'attachment is undeclared')
 case('lifetime beyond cleanup',lambda m:m['layers'][2].update(lifetimeSeconds=3),'outlasts cleanup')
 case('out of order opacity',lambda m:m['layers'][0].update(opacity=[[0,0],[0.8,1],[0.3,0.4],[1,0]]),'strictly increase')
 case('non-finite time',lambda m:m['layers'][0].update(emitSeconds=float('nan')),'finite and nonnegative')
 case('boolean count',lambda m:m['layers'][0].update(count=True),'positive integer')
 case('negative count',lambda m:m['layers'][0].update(count=-1),'positive integer')
 case('excessive total particles',lambda m:m['layers'][2].update(count=200),'exceeds declared budget')
 case('incorrect units',lambda m:m['units'].update(time='frames'),'seconds/studs')
 case('gameplay mutation',lambda m:m['gameplayMutations'].append('AnchorTarget'),'no gameplay mutations')
 case('unbounded effect',lambda m:m.update(cleanupSeconds=float('inf')),'cleanup must be finite')
 case('missing endpoint fade',lambda m:m['layers'][2].update(opacity=[[0,0],[0.5,1],[1,1]]),'transparent final state')
 case('duplicate layer identity',lambda m:m['layers'][1].update(name='commit-mark'),'layer names must be unique')
 case('unsupported geometry claim',lambda m:m['layers'][0].update(kind='gaussian-field'),'only particle-burst')
 case('missing space',lambda m:m['layers'][0].pop('space'),'space must be explicit')
 case('huge cleanup integer',lambda m:m.update(cleanupSeconds=10**400),'cleanup must be finite')
 case('huge emission integer',lambda m:m['layers'][0].update(emitSeconds=10**400),'finite and nonnegative')
 case('huge lifetime integer',lambda m:m['layers'][0].update(lifetimeSeconds=10**400),'finite and positive')
 case('huge opacity age',lambda m:m['layers'][0].update(opacity=[[0,0],[10**400,1],[1,0]]),'finite [normalizedAge')
 case('huge opacity amplitude',lambda m:m['layers'][0].update(opacity=[[0,0],[0.5,10**400],[1,0]]),'finite [normalizedAge')
 def decimal_boundary(m):
  m['cleanupSeconds']=0.3;m['layers']=m['layers'][:1]
  m['layers'][0].update(emitSeconds=0.1,lifetimeSeconds=0.2)
 case('decimal cleanup boundary',decimal_boundary,None)
 case('meaningful cleanup overrun',lambda m:m['layers'][0].update(emitSeconds=1.3,lifetimeSeconds=0.2001),'outlasts cleanup')
 return rows

if __name__=='__main__':
 dest=Path(__file__).parent
 (dest/'ai-vfx-example-brief.json').write_text(json.dumps(BASE,indent=2),encoding='utf-8')
 rows=experiments()
 report={'executedUTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'offline Python declaration validation only; no rendering/export/engine test','cases':rows,'passed':sum(r['passed'] for r in rows),'total':len(rows),'limitations':['Not an exhaustive schema or security boundary','Does not prove actual attachment existence','No texture files, asset IDs, visual quality or GPU cost tested','Burst count sum is a conservative declaration check, not overdraw measurement','Example timings and budgets are exercise choices, not Roblox limits']}
 (dest/'ai-vfx-lab-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print(json.dumps(report,indent=2))
 if report['passed']!=report['total']:raise SystemExit(1)
