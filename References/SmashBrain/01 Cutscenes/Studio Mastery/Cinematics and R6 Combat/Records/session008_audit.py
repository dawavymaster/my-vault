from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit
from collections import defaultdict
from PIL import Image
import json,re,hashlib,subprocess,yaml
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';V=L.parents[2]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
errors=[];links=0;graph={};bodyhash=defaultdict(list);manifest=read(L/'manifest.json')
for p in L.glob('*.md'):
 text=p.read_text(encoding='utf-8');m=re.match(r'^---\s*\n(.*?)\n---\s*\n',text,re.S);meta=yaml.safe_load(m[1]) if m else {}
 if not all(meta.get(k) for k in ['title','date','tags']) or not isinstance(meta.get('tags'),list):errors.append([p.name,'metadata'])
 if not re.search(r'^Related:',text,re.M) or '[[' in text:errors.append([p.name,'Related/wikilink'])
 body=text[m.end():] if m else text;bodyhash[hashlib.sha256(body.encode()).hexdigest()].append(p.name);graph[p.name]=[]
 for dest in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',text):
  u=urlsplit(dest.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1;target=(p.parent/unquote(u.path)).resolve()
  if ' ' in dest or not target.exists():errors.append([p.name,'link',dest])
  if target.parent==L.resolve() and target.suffix=='.md':graph[p.name].append(target.name)
for e in manifest['entries']:
 if sha(L/e['path'])!=e['sha256']:errors.append(['manifest hash',e['path']])
seen=set();todo=['INDEX.md']
while todo:
 x=todo.pop()
 if x in seen:continue
 seen.add(x);todo+=graph.get(x,[])
if len(seen)!=len(manifest['entries']):errors.append(['reachability'])
dupes=[x for x in bodyhash.values() if len(x)>1]
if dupes:errors.append(['duplicate bodies',dupes])
media=read(R/'session008-media-receipt.json');vmap={v['id']:v for v in media['records']};samples=read(R/'session008-video-samples.json');counts=defaultdict(lambda:dict(times=set(),pixels=set(),slots=0));pixelchecks=0
for s in samples:
 if sha(L/s['sheet'])!=s['sheet_sha256']:errors.append(['sheet hash',s['sheet']])
 for f in s['frames']:
  t=f['requested_seconds'];v=vmap[s['id']];d=counts[s['id']];d['times'].add(t);d['slots']+=1;d['pixels'].add(f['decoded_pixels_sha256'])
  if not 0<=t<v['duration']:errors.append(['time range',s['id'],t])
  if sha(L/f['path'])!=f['sha256']:errors.append(['frame hash',f['path']])
  im=Image.open(L/f['path']).convert('RGB');pixelchecks+=1
  if im.size!=(480,270) or hashlib.sha256(im.tobytes()).hexdigest()!=f['decoded_pixels_sha256']:errors.append(['pixel check',f['path']])
for v in media['records']:
 d=counts[v['id']]
 if v['sample_slots']!=d['slots'] or v['distinct_requested_source_times']!=len(d['times']) or v['distinct_decoded_resized_pixel_hashes']!=len(d['pixels']):errors.append(['sample totals',v['id']])
 if not v.get('reused_existing_download') and v['probe_has_audio_stream']:errors.append(['new video audio stream',v['id']])
for f in media['new_files']:
 if (L/f['path']).stat().st_size!=f['bytes'] or sha(L/f['path'])!=f['sha256']:errors.append(['new media hash',f['path']])
prior=read(R/'session007-manifest-snapshot.json');changed=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if changed:errors.append(['prior Markdown changed',changed])
audit=dict(audit_utc=datetime.now(timezone.utc).isoformat(),scope='Independent mandatory metadata, encoded local links, graph reachability, exact body duplication, manifest hashes, new media bytes/hashes, decoded image pixels, sample range/count and prior prose preservation. No artistic or runtime acceptance.',markdown_count=len(manifest['entries']),studies=manifest['studies'],index_reachable=len(seen),local_link_occurrences=links,manifest_hashes_verified=len(manifest['entries']),new_media_files_hashed=len(media['new_files']),sample_pixel_hashes_verified=pixelchecks,contact_sheets=len(samples),sample_slots=sum(d['slots'] for d in counts.values()),distinct_requested_source_times=sum(len(d['times']) for d in counts.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in counts.values()),prior_prose_changed=changed,exact_duplicate_bodies=dupes,errors=errors,passed=not errors)
save(R/'session008-independent-audit.json',audit)

# Efficient dedup: prior ID evidence plus equal-sized older video files only.
newvid=[v for v in media['records'] if not v.get('reused_existing_download')];sizes={v['bytes'] for v in newvid};own={str((L/v['path']).resolve()).casefold() for v in newvid};candidates=[];scanned=0
for p in V.rglob('*'):
 if p.is_file() and p.suffix.lower() in ['.mp4','.mkv','.webm','.mov','.avi','.m4v']:
  scanned+=1
  if p.stat().st_size in sizes and str(p.resolve()).casefold() not in own:candidates.append(dict(path=p.relative_to(V).as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
records=[]
for v in media['records']:
 proc=subprocess.run(['rg','-l','--glob','*.md','--glob','*.json','--fixed-strings','--',v['id'],str(V)],capture_output=True,text=True,encoding='utf-8');assert proc.returncode in [0,1]
 hits=[]
 for line in proc.stdout.splitlines():
  p=Path(line)
  if L in p.parents and ('session008' in p.name or p.name in ['manifest.json','source-ledger.json','INDEX.md','Session 008 evidence.md'] or p.name[:2] in [str(n) for n in range(66,75)]):continue
  hits.append(p.relative_to(V).as_posix())
 records.append(dict(id=v['id'],preexisting_text_mentions=hits,same_stream_candidates=[c for c in candidates if c['sha256']==v['sha256']],classification='Existing downloaded finished film reused without copy' if v.get('reused_existing_download') else 'New official publisher source ID/file; related character subjects may overlap semantically',new_download_bytes=v['new_download_bytes']))
dedup=dict(checked_utc=datetime.now(timezone.utc).isoformat(),scanned_common_video_files=scanned,equal_size_old_candidates=candidates,records=records,new_video_bytes=sum(v['new_download_bytes'] for v in media['records']),new_downloads=3,existing_downloads_reused=0,new_finished_showcase_or_trailer_files=2,new_official_guide_files=1,limitations='ID search covers MD/JSON; binary comparison only same-size old videos. The two Rashid sources share character and moves. Alternate uploads and all-frame perceptual dedup are not exhaustively checked.')
save(R/'session008-dedup.json',dedup)
print(json.dumps(dict(audit=audit,dedup=dict(scanned=scanned,candidates=len(candidates),prior_new_id_mentions={x['id']:len(x['preexisting_text_mentions']) for x in records},new_bytes=dedup['new_video_bytes'])),indent=2))
