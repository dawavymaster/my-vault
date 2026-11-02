from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit
import hashlib,json,re,collections,yaml
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
errors=[];links=0;body_hashes=collections.defaultdict(list);verified=0
for p in L.glob('*.md'):
 t=p.read_text(encoding='utf-8-sig');m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S)
 try:d=yaml.safe_load(m[1]) if m else {}
 except Exception as e:d={};errors.append([p.name,'YAML parse',str(e)])
 for k in ['title','tags','date']:
  if not d.get(k):errors.append([p.name,'metadata missing',k])
 if not isinstance(d.get('tags'),list):errors.append([p.name,'tags not list'])
 if not re.search(r'^Related:',t,re.M):errors.append([p.name,'Related missing'])
 if '[[' in t:errors.append([p.name,'wikilink'])
 for raw in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',t):
  u=urlsplit(raw.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1
  if ' ' in raw:errors.append([p.name,'unencoded local space',raw])
  if not (p.parent/unquote(u.path)).resolve().exists():errors.append([p.name,'missing local target',raw])
 body=t[m.end():] if m else t;body_hashes[hashlib.sha256(body.encode()).hexdigest()].append(p.name)
duplicates=[v for v in body_hashes.values() if len(v)>1]
manifest=json.loads((L/'manifest.json').read_text(encoding='utf-8'))
for e in manifest['entries']:
 if hashlib.sha256((L/e['path']).read_bytes()).hexdigest()!=e['sha256']:errors.append(['manifest hash',e['path']])
 else:verified+=1
media=json.loads((R/'session003-media-receipt.json').read_text(encoding='utf-8'))
for e in media['media_files']:
 p=L/e['path']
 if hashlib.sha256(p.read_bytes()).hexdigest()!=e['sha256'] or p.stat().st_size!=e['bytes']:errors.append(['media hash or bytes',e['path']])
 else:verified+=1
cards=json.loads((R/'session003-direction-questions.json').read_text(encoding='utf-8'))
for c in cards['cards']:
 if not (R/c['study']).resolve().exists():errors.append(['review card missing destination',c['study']])
samples=json.loads((R/'session003-video-samples.json').read_text(encoding='utf-8'));ts=[t for s in samples for t in s['times_seconds']]
if len(ts)!=media['sample_slots'] or len(set(ts))!=media['distinct_source_timestamps']:errors.append(['sample count mismatch'])
math=json.loads((R/'session003-contact-math.json').read_text(encoding='utf-8'))
if not math['passed'] or math['max_corrected_error']>=1e-12:errors.append(['offline math check failed'])
if not math['camera_projection_check']['passed'] or math['camera_projection_check']['world_anchor_displacement']!=0:errors.append(['offline projection check failed'])
snapshot=json.loads((R/'session002-manifest-snapshot.json').read_text(encoding='utf-8'));changed=[]
for e in snapshot['entries']:
 if e['path']=='INDEX.md':continue
 if hashlib.sha256((L/e['path']).read_bytes()).hexdigest()!=e['sha256']:changed.append(e['path'])
if changed:errors.append(['prior prose changed',changed])
result=dict(audit_utc=datetime.now(timezone.utc).isoformat(),scope='Independent YAML, relative links, exact body duplicates, manifest/media hashes, byte lengths, sample counts, offline-math receipt, review card targets and prior-prose preservation. Does not prove artistic quality or live-runtime behavior.',markdown_files=len(manifest['entries']),local_link_occurrences=links,verified_hashes=verified,review_cards=len(cards['cards']),sample_slots=len(ts),distinct_source_timestamps=len(set(ts)),prior_prose_changed=changed,exact_duplicate_markdown_bodies=duplicates,errors=errors,passed=not(errors or duplicates))
(R/'session003-independent-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
