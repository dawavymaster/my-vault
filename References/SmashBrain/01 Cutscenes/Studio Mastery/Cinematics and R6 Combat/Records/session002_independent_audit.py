from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit
import hashlib,json,re,collections,yaml
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
R=L/'Records';errors=[];links=0;hashes=collections.defaultdict(list)
for p in L.glob('*.md'):
 t=p.read_text(encoding='utf-8-sig');m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S)
 try:d=yaml.safe_load(m[1]) if m else {}
 except Exception as e:d={};errors.append([p.name,'YAML parse',str(e)])
 for k in ['title','tags','date']:
  if not d.get(k):errors.append([p.name,'metadata missing',k])
 if not isinstance(d.get('tags'),list):errors.append([p.name,'tags not list'])
 if not re.search(r'^Related:',t,re.M):errors.append([p.name,'Related missing'])
 for raw in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',t):
  u=urlsplit(raw.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1;target=(p.parent/unquote(u.path)).resolve()
  if not target.exists():errors.append([p.name,'local target',raw])
 body=t[m.end():] if m else t
 hashes[hashlib.sha256(body.encode()).hexdigest()].append(p.name)
dupes=[v for v in hashes.values() if len(v)>1]
cards=json.loads((R/'session002-shot-review-cards.json').read_text(encoding='utf-8'))
for c in cards['cards']:
 if not (R/c['study']).resolve().exists():errors.append(['review card','missing study',c['study']])
manifest=json.loads((L/'manifest.json').read_text(encoding='utf-8'));verified=0
for e in manifest['entries']:
 if hashlib.sha256((L/e['path']).read_bytes()).hexdigest()!=e['sha256']:errors.append(['manifest hash',e['path']])
 else:verified+=1
media=json.loads((R/'session002-media-receipt.json').read_text(encoding='utf-8'))
p=L/media['path']
if hashlib.sha256(p.read_bytes()).hexdigest()!=media['sha256']:errors.append(['media hash',p.name])
else:verified+=1
samples=json.loads((R/'session002-video-samples.json').read_text(encoding='utf-8'))
for s in samples:
 if hashlib.sha256((L/s['sheet']).read_bytes()).hexdigest()!=s['sha256']:errors.append(['sheet hash',s['sheet']])
 else:verified+=1
sample_times=[t for s in samples for t in s['times_seconds']]
result={'audit_utc':datetime.now(timezone.utc).isoformat(),'scope':'Owned lane only; parsed YAML, Markdown targets, review card destinations, exact body duplicates, current manifest/video/contact-sheet hashes. External source bodies were manually read; this audit does not blanket-test external availability.','markdown_files':len(manifest['entries']),'local_link_occurrences':links,'review_cards':len(cards['cards']),'timestamped_video_samples':len(sample_times),'unique_source_timestamps':len(set(sample_times)),'verified_hashes':verified,'exact_duplicate_markdown_bodies':dupes,'errors':errors,'passed':not(errors or dupes)}
(R/'session002-independent-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
