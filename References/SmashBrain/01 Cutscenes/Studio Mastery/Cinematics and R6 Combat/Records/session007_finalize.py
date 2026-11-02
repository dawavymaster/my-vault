from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit
from collections import defaultdict
from PIL import Image
import json,re,hashlib,subprocess,yaml,imageio_ffmpeg
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records';V=L.parents[2]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wc(s):return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",s))
stamp=datetime.now(timezone.utc).isoformat();plan=read(R/'session007-note-plan.json');samples=read(R/'session007-video-samples.json');media=read(R/'session007-media-receipt.json')
for n in plan:
 t=next(L.glob(f"{n['n']:02d} *.md")).read_text(encoding='utf-8');t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S);n['final_body_prose']=re.split(r'^## Sources(?: and local evidence)?\s*$',t,flags=re.M)[0];n['final_body_receipt_utc']=stamp
save(R/'session007-note-plan.json',plan)
if isinstance(media,dict):media=media['records']
media=[m for m in media if m['id']!='6McCtGP5wiY']
oldpath=V/'90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/Media/6McCtGP5wiY.mp4';info=read(oldpath.with_suffix('.info.json'))
reuse={k:info.get(k) for k in ['id','title','channel','channel_id','duration','upload_date','webpage_url','width','height','fps']}
reuse.update(path='../../Cinematic VFX Atlas 2026-10-15/Media/6McCtGP5wiY.mp4',bytes=oldpath.stat().st_size,sha256=sha(oldpath),reused_existing_download=True,new_download_bytes=0)
media.append(reuse)
per=defaultdict(lambda:dict(slots=0,times=set(),pixels=set(),sheets=[]));newfiles=set()
for s in samples:
 s.update(state='Contact sheet visually inspected',review='Selected stills only; no continuous playback or audio review',reviewed_by='studio_art_vfx_audio',reviewed_utc=stamp)
 d=per[s['id']];d['slots']+=len(s['times_seconds']);d['times'].update(s['times_seconds']);d['sheets'].append(s['sheet']);newfiles.add(s['sheet'])
 for f in s['frames']:d['pixels'].add(f['decoded_pixels_sha256']);newfiles.add(f['path'])
for m in media:
 d=per[m['id']];m.update(state='Selected sampled stills reviewed',sample_slots=d['slots'],distinct_requested_source_times=len(d['times']),distinct_decoded_resized_pixel_hashes=len(d['pixels']),sample_times=sorted(d['times']),contact_sheets=d['sheets'],continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
 if not m.get('reused_existing_download'):newfiles.add(m['path']);m['new_download_bytes']=m['bytes']
 probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(L/m['path'])],capture_output=True,text=True).stderr
 m['probe_has_audio_stream']='Audio:' in probe;m['probe']=probe
save(R/'session007-video-samples.json',samples)
files=[dict(path=f,bytes=(L/f).stat().st_size,sha256=sha(L/f)) for f in sorted(newfiles)]
oldtimes=read(V/'90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/Records/cumulative-sampled-timestamps.json')['videos']['6McCtGP5wiY']
repeats=sorted(set(oldtimes)&per['6McCtGP5wiY']['times'])
summary=dict(new_video_downloads=2,new_creator_breakdown_video_bytes=sum(m['new_download_bytes'] for m in media),reused_existing_finished_video_sources=1,new_finished_film_downloads=0,video_source_records=3,sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(f['bytes'] for f in files),new_media_files=len(files),reused_source_new_requested_times=36,reused_source_previously_sampled_times=repeats,continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
save(R/'session007-media-receipt.json',dict(records=media,new_files=files,summary=summary,semantic_overlap='The two creator breakdowns contain stage versions and finished excerpts from the reused Hex film. They are new breakdown files, not two new independent finished scenes.'))

evidence='''---
title: "Session 007 relationship-led cinematic evidence"
date: 2026-10-25
tags: [smash-universe, cinematics, research-evidence]
---

# Session 007 relationship-led cinematic evidence

Eight studies extend character relationship direction, rigid R6 attention, comparison across production stages, surrounding-camera staging, contextual inserts, unresolved aftermath, ensemble trailers and performance-effect dependencies. Each study separates a bounded primary-source anchor from an original proposed production exercise. No animation or runtime implementation was executed in this session.

Two new THE LINE creator breakdown files were downloaded at an available native720p video-only format. They cover Quincy/Amir acting and Aoi's staged action. Their published timelines repeat production versions; they must not be treated as uninterrupted fictional events. Both contain final excerpts from The Hex, so these files are not counted as two independent new finished films.

The finished PlayWarframe Hex prologue was already present in the older Cinematic VFX Atlas. Its existing file was reused without copying or downloading it again. Thirty-six requested positions were selected outside that atlas's recorded timestamp set. These are new sampled positions in existing footage, not new footage. All seven generated contact sheets were inspected. No source audio or continuous playback was reviewed, and source decoder presentation timestamps were not captured.

Three primary written page bodies were read: THE LINE's director article, its project overview and focused historical production accounts from cinematic producer Angelique Cecere. Two creator video descriptions were read separately. An ArtStation search lead returned a login shell when opened; no image or substantive claim from that lead is used.

## Records and validation

- [Study prose and source assignments](Records/session007-note-plan.json)
- [Primary source and access receipt](Records/session007-sources.json)
- [Downloaded versus reused media and bytes](Records/session007-media-receipt.json)
- [Exact requested samples and image hashes](Records/session007-video-samples.json)
- [Two cross-upload composition correspondences](Records/session007-stage-correspondence.json)
- [Prior ID and equal-size duplicate checks](Records/session007-dedup.json)
- [Evidence claim review and source budgets](Records/session007-evidence-review.json)
- [Independent metadata, links and media audit](Records/session007-independent-audit.json)
- [Actual session interval and deltas](Records/session007-receipt.json)
- [Next questions that require actual authoring](Records/session007-gap-queue.json)

## Scope and unresolved work

The source images do not establish a complete choreography, exact hold duration, smooth camera path, audio mix or viewer comprehension. The new procedures still need actual R6 exports and intended-camera review. A static face or rigid limb must be respected during adaptation; copying source anatomy is not the objective. Approved locomotion, current combat timings and named exceptions remain intact. No character addition, live project mutation, installation or raw asset collection occurred.

Related:

- [Lane index](INDEX.md)
- [Relationship direction](58%20Direct%20the%20relationship%20before%20assigning%20the%20combat%20archetype.md)
- [Stage comparison](60%20Compare%20one%20shot%20across%20production%20stages%20without%20confusing%20their%20timelines.md)
- [Production dependencies](65%20Performance%20effects%20need%20shot%20dependencies%20before%20final%20animation%20approval.md)
'''
(L/'Session 007 evidence.md').write_text(evidence,encoding='utf-8')
for f in ['session007-dedup.json','session007-evidence-review.json','session007-independent-audit.json','session007-receipt.json','session007-gap-queue.json']:
 if not (R/f).exists():save(R/f,dict(status='Pending final audit'))

oldmanifest=read(L/'manifest.json');old={e['path']:e for e in oldmanifest['entries']};plans={n['n']:n for n in plan};entries=[];errors=[];graph={};links=0
for p in sorted(L.glob('*.md')):
 t=p.read_text(encoding='utf-8');m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S);meta=yaml.safe_load(m[1]) if m else {}
 if not all(meta.get(k) for k in ['title','date','tags']):errors.append([p.name,'metadata'])
 if not isinstance(meta.get('tags'),list):errors.append([p.name,'tags list'])
 if not re.search(r'^Related:',t,re.M):errors.append([p.name,'Related'])
 if '[[' in t:errors.append([p.name,'wikilink'])
 body=t[m.end():] if m else t;study=bool(re.match(r'^\d\d ',p.name));e=dict(old.get(p.name,{}));e.update(path=p.name,sha256=sha(p),body_words=wc(body),kind='study' if study else 'support')
 if study and int(p.name[:2]) in plans:
  n=int(p.name[:2]);prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0];prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip();e.update(session='007',source_ids=plans[n]['sources'],original_study_words=wc(prose),evidence='Bounded primary source and/or sampled image anchor; original proposed authoring exercise; no continuous/audio or implementation test')
 entries.append(e);graph[p.name]=[]
 for dest in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',t):
  u=urlsplit(dest.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1;target=(p.parent/unquote(u.path)).resolve()
  if ' ' in dest:errors.append([p.name,'unencoded space',dest])
  if not target.exists():errors.append([p.name,'missing local target',dest])
  if target.parent==L.resolve() and target.suffix=='.md':graph[p.name].append(target.name)
seen=set();todo=['INDEX.md']
while todo:
 x=todo.pop()
 if x in seen:continue
 seen.add(x);todo+=graph.get(x,[])
if len(seen)!=len(entries):errors.append(['reachability',len(seen),len(entries)])
prior=read(R/'session006-manifest-snapshot.json');changes=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if changes:errors.append(['prior Markdown changed',changes])
new=[e for e in entries if e.get('session')=='007'];delta=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),new_primary_written_bodies=3,creator_descriptions_read=2,isolated_experiments=0,implementation_tests=0,**summary)
oldmanifest.update(generated_utc=stamp,entries=entries,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),session007=delta)
save(L/'manifest.json',oldmanifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=oldmanifest['studies'],local_links=links,index_reachability=len(seen),prior_prose_changed=changes,errors=errors,passed=not errors)
save(L/'validation.json',validation);save(R/'session007-validation.json',validation)
source=read(R/'session007-sources.json');source.update(delta=delta,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new]);save(R/'session007-sources.json',source)
print(json.dumps(dict(delta=delta,studies=oldmanifest['studies'],markdown=oldmanifest['markdown_count'],prose=oldmanifest['original_study_words'],validation=validation),indent=2))
