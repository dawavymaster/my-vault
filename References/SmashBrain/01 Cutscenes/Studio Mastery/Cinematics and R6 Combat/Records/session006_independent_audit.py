from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit
from collections import defaultdict
from PIL import Image
import hashlib,json,re,yaml,math
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
errors=[];verified=0;links=0;body_hashes=defaultdict(list);graph={}
manifest=read(L/'manifest.json')
for p in L.glob('*.md'):
 text=p.read_text(encoding='utf-8');m=re.match(r'^---\s*\n(.*?)\n---\s*\n',text,re.S)
 try:meta=yaml.safe_load(m[1]) if m else {}
 except Exception as ex:meta={};errors.append([p.name,'YAML',str(ex)])
 if not all(meta.get(k) for k in ['title','date','tags']):errors.append([p.name,'missing metadata'])
 if not isinstance(meta.get('tags'),list):errors.append([p.name,'tags list'])
 if not re.search(r'^Related:',text,re.M):errors.append([p.name,'missing Related'])
 if '[[' in text:errors.append([p.name,'wikilink'])
 body=text[m.end():] if m else text;body_hashes[hashlib.sha256(body.encode()).hexdigest()].append(p.name);graph[p.name]=[]
 for dest in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',text):
  u=urlsplit(dest.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1;target=(p.parent/unquote(u.path)).resolve()
  if ' ' in dest:errors.append([p.name,'unencoded space',dest])
  if not target.exists():errors.append([p.name,'missing local target',dest])
  if target.parent==L.resolve() and target.suffix=='.md':graph[p.name].append(target.name)
for entry in manifest['entries']:
 if sha(L/entry['path'])!=entry['sha256']:errors.append(['manifest hash',entry['path']])
 else:verified+=1
seen=set();todo=['INDEX.md']
while todo:
 x=todo.pop()
 if x in seen:continue
 seen.add(x);todo+=graph.get(x,[])
if len(seen)!=len(manifest['entries']):errors.append(['reachability mismatch',len(seen),len(manifest['entries'])])
duplicates=[v for v in body_hashes.values() if len(v)>1]
if duplicates:errors.append(['exact duplicate bodies',duplicates])
samples=read(R/'session006-video-samples.json');media=read(R/'session006-media-receipt.json');vmap={v['id']:v for v in media['records']};count=defaultdict(lambda:dict(times=set(),pixels=set(),slots=0));hash_verified_files=set();pixel_checks=0
for s in samples:
 v=vmap[s['id']];p=L/s['sheet']
 if sha(p)!=s['sheet_sha256']:errors.append(['contact sheet hash',str(p)])
 for frame in s['frames']:
  t=frame['requested_seconds'];p=L/frame['path'];d=count[s['id']];d['slots']+=1;d['times'].add(t);d['pixels'].add(frame['decoded_pixels_sha256'])
  if not 0<=t<v['duration']:errors.append(['sample outside metadata duration',s['id'],t])
  if sha(p)!=frame['sha256']:errors.append(['frame file hash',str(p)])
  im=Image.open(p).convert('RGB');digest=hashlib.sha256(im.tobytes()).hexdigest();pixel_checks+=1
  if digest!=frame['decoded_pixels_sha256']:errors.append(['decoded JPEG pixel hash',str(p)])
  if im.size!=(480,270):errors.append(['unexpected sample size',str(p),im.size])
for v in media['records']:
 d=count[v['id']]
 if v['sample_slots']!=d['slots'] or v['distinct_requested_source_times']!=len(d['times']) or v['distinct_decoded_resized_pixel_hashes']!=len(d['pixels']):errors.append(['per-source count mismatch',v['id']])
 if v['probe_has_audio_stream']:errors.append(['unexpected audio stream',v['id']])
 for f in v['media_files']:
  p=L/f['path']
  if p.stat().st_size!=f['bytes'] or sha(p)!=f['sha256']:errors.append(['media bytes/hash',f['path']])
  else:hash_verified_files.add(f['path'])
for f in media.get('original_experiment_media',[]):
 p=L/f['path']
 if p.stat().st_size!=f['bytes'] or sha(p)!=f['sha256']:errors.append(['original experiment media hash',f['path']])
 else:hash_verified_files.add(f['path'])
lab=read(R/'session006-support-lab.json');switch=read(R/'session006-contact-switch-lab.json')
experiment_numeric_checks=0
for row in lab['rows']:
 expected=-0.5*abs(math.sin(math.radians(row['degrees'])))
 if abs(row['sole_center_lock']['minimum_height']-expected)>1e-10:errors.append(['support analytic minimum mismatch',row['degrees']])
 if abs(row['lowest_corner_lock']['minimum_height'])>1e-10:errors.append(['corner clearance mismatch',row['degrees']])
 experiment_numeric_checks+=2
expected_jump=.5+.5*math.cos(math.radians(.5))-2*math.sin(math.radians(.5))
if abs(switch['maximum_adjacent_horizontal_jump']['distance']-expected_jump)>1e-10:errors.append(['selector jump analytic mismatch'])
if switch['samples']!=61 or len(switch['rows'])!=61:errors.append(['selector sample count'])
experiment_numeric_checks+=2
snapshot=read(R/'session005-manifest-snapshot.json');changed=[]
for e in snapshot['entries']:
 if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']:changed.append(e['path'])
if changed:errors.append(['prior Markdown changed',changed])
result=dict(audit_utc=datetime.now(timezone.utc).isoformat(),scope='Independent metadata, link/graph, exact body duplicate, manifest hash, all session006 media bytes/hashes, all decoded JPEG pixels, source-relative sample range/count, stream metadata, and prior prose preservation audit. No artistic or runtime acceptance claim.',markdown_count=len(manifest['entries']),study_count=manifest['studies'],index_reachable=len(seen),local_link_occurrences=links,manifest_hashes_verified=verified,new_media_files_hashed=len(hash_verified_files),sample_pixel_hashes_verified=pixel_checks,contact_sheets=len(samples),sample_slots=sum(d['slots'] for d in count.values()),distinct_requested_source_times=sum(len(d['times']) for d in count.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in count.values()),exact_duplicate_bodies=duplicates,prior_prose_changed=changed,errors=errors,passed=not errors)
result['isolated_math_experiments']=2;result['independent_numeric_checks']=experiment_numeric_checks;result['experimental_limits']='Static rigid-box geometry only; no live R6 rig, simulation, animation or engine integration.'
(R/'session006-independent-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
