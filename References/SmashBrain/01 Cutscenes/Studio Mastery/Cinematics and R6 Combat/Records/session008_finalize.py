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
stamp=datetime.now(timezone.utc).isoformat();plan=read(R/'session008-note-plan.json');samples=read(R/'session008-video-samples.json');media=read(R/'session008-media-receipt.json')
for n in plan:
 t=next(L.glob(f"{n['n']:02d} *.md")).read_text(encoding='utf-8');t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S);n['final_body_prose']=re.split(r'^## Sources(?: and local evidence)?\s*$',t,flags=re.M)[0];n['final_body_receipt_utc']=stamp
save(R/'session008-note-plan.json',plan)
if isinstance(media,dict):media=media['records']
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
save(R/'session008-video-samples.json',samples)
files=[dict(path=f,bytes=(L/f).stat().st_size,sha256=sha(L/f)) for f in sorted(newfiles)]
summary=dict(new_video_downloads=3,new_video_download_bytes=sum(m['new_download_bytes'] for m in media),new_finished_showcase_or_trailer_downloads=2,new_official_guide_downloads=1,reused_existing_finished_video_sources=0,video_source_records=3,sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(f['bytes'] for f in files),new_media_files=len(files),continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
save(R/'session008-media-receipt.json',dict(records=media,new_files=files,summary=summary,semantic_overlap='Rashid reveal and guide demonstrate the same character and related moves. Three new source files do not establish that every scene is creatively unique; alternate uploads and all-frame perceptual overlap were not exhaustively checked.'))

evidence='---\ntitle: "Session 008 publisher action and receiver evidence"\ndate: 2026-10-25\ntags: [smash-universe, cinematics, research-evidence]\n---\n\n# Session 008 publisher action and receiver evidence\n\nNine studies examine character movement identity, exchange of ground support, paired aerial staging, character-owned camera framing, fighting distance, receiver direction, recovery, a paired graphic climax and readable move-variant demonstrations. Most prose is original proposed R6 production guidance. Bounded primary-source anchors are separated from those proposals.\n\nThree official Street Fighter video-only references were downloaded at available native 720p: Rashid\'s gameplay reveal, the Yor and Chun-Li collaboration anime, and Rashid\'s character guide. Fourteen contact sheets were visually inspected. The guide\'s selected on-screen explanatory text was also read. No continuous playback or audio was reviewed. Requested sample positions are deduplicated within each source; source decoder presentation timestamps were not captured. A 60fps stream does not establish the anime\'s drawing cadence.\n\nThree primary written page bodies were read. The PlayStation Blog and Capcom News Rashid posts substantially overlap, so this is two distinct written accounts, including Capcom\'s collaboration announcement crediting WIT Studio. Three publisher video descriptions were read. These historical sources explain published design and presentation, not current balance or approval to change SMASH mechanics.\n\nThe two Rashid files share character and move subject matter. Their new IDs and files do not imply all footage is semantically unique. Alternate uploads of the collaboration were not downloaded. Prior-vault ID searches were made before transfer; the final duplicate audit uses ID mentions and same-size older video hashes rather than rehashing the entire archive.\n\n## Records and validation\n\n- [Study text and source assignments](Records/session008-note-plan.json)\n- [Primary sources and access receipts](Records/session008-sources.json)\n- [New media, bytes and stream details](Records/session008-media-receipt.json)\n- [Requested samples and image hashes](Records/session008-video-samples.json)\n- [Prior IDs and equal-size duplicate checks](Records/session008-dedup.json)\n- [Evidence claim and source-budget review](Records/session008-evidence-review.json)\n- [Independent metadata, links and media audit](Records/session008-independent-audit.json)\n- [Actual session interval and deltas](Records/session008-receipt.json)\n- [Unresolved authoring questions](Records/session008-gap-queue.json)\n\n## Limits that matter for production\n\nSelected images cannot prove smooth motion, a complete support transfer, exact contact, physical forces, frame data or the duration of a held drawing. The low-support Rashid sample includes a title-to-gameplay transition. The anime is promotional animation, not evidence of in-game mechanics. Contact and variant studies still require continuous exports on the real rigid R6, with current approved locomotion and combat behavior intact.\n\nNo live game, animation rig, effects export, viewer test or isolated physics experiment was executed. Catalog hair, same blocky rig for both genders, current named ability exceptions and ordinary non-mesh energy remain constraints. No roster additions, installations or raw asset collection occurred.\n\nRelated:\n\n- [Lane index](INDEX.md)\n- [Support exchange](67%20A%20low%20inverted%20attack%20needs%20a%20planned%20exchange%20of%20support.md)\n- [Receiver direction](71%20The%20receiver%20completes%20the%20visual%20explanation%20of%20a%20strike.md)\n- [Variant demonstration](74%20A%20move%20guide%20should%20expose%20branch%20outcomes%20instead%20of%20only%20a%20highlight%20montage.md)\n'
(L/'Session 008 evidence.md').write_text(evidence,encoding='utf-8')
for f in ['session008-dedup.json','session008-evidence-review.json','session008-independent-audit.json','session008-receipt.json','session008-gap-queue.json']:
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
  n=int(p.name[:2]);prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0];prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip();e.update(session='008',source_ids=plans[n]['sources'],original_study_words=wc(prose),evidence='Bounded primary source and/or sampled image anchor; original proposed authoring exercise; no continuous/audio or implementation test')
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
prior=read(R/'session007-manifest-snapshot.json');changes=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if changes:errors.append(['prior Markdown changed',changes])
new=[e for e in entries if e.get('session')=='008'];delta=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),new_primary_written_bodies=3,creator_descriptions_read=3,substantially_distinct_written_accounts=2,isolated_experiments=0,implementation_tests=0,**summary)
oldmanifest.update(generated_utc=stamp,entries=entries,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),session008=delta)
save(L/'manifest.json',oldmanifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=oldmanifest['studies'],local_links=links,index_reachability=len(seen),prior_prose_changed=changes,errors=errors,passed=not errors)
save(L/'validation.json',validation);save(R/'session008-validation.json',validation)
source=read(R/'session008-sources.json');source.update(delta=delta,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new]);save(R/'session008-sources.json',source)
print(json.dumps(dict(delta=delta,studies=oldmanifest['studies'],markdown=oldmanifest['markdown_count'],prose=oldmanifest['original_study_words'],validation=validation),indent=2))
