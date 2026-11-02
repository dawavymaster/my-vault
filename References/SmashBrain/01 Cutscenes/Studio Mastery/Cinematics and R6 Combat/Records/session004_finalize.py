from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import quote,unquote,urlsplit
from collections import defaultdict
import hashlib,json,re,yaml,subprocess
import imageio_ffmpeg

L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def rd(p):return p.read_text(encoding='utf-8')
def save(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wc(t):return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",t))
stamp=datetime.now(timezone.utc).isoformat()
plan=json.loads(rd(R/'session004-note-plan.json'))
replacements={35:("The production opportunity is specific: a waiting character can be introduced through a task and its surrounding objects before their combat skill becomes the subject. The repeated food setup supplies an ordinary concern against which an interruption can be judged. That is an interpretation of the selected images, not a claim about an unseen acting transition or a director's stated intent.","The original exercise below tests whether a small task can make a fighter's later decision more legible. It does not claim that the film's director used this exact method."),37:("The useful visual distinction is not simply that the background is bright. The threats have different visible reach and directions. A chain can cross a broad area; a short blade commits near the body; a long weapon projects a clear line. The following exercise applies that reading to original cinematic blocking rather than reproducing the source choreography.","The original exercise below gives each threat a different reach and screen direction. It transfers a staging problem into new blocking rather than reproducing the source choreography.")}
for n in plan:
 p=next(L.glob(f"{n['n']:02d} *.md"))
 if n['n'] in replacements:
  before,after=replacements[n['n']];t=rd(p).replace(before,after);p.write_text(t,encoding='utf-8');n['body']=n['body'].replace(before,after)
save(R/'session004-note-plan.json',plan)
samples=json.loads(rd(R/'session004-video-samples.json'));videos=json.loads(rd(R/'session004-media-receipt.json'))
per=defaultdict(lambda:dict(slots=0,times=set(),pixels=set(),sheets=[]))
for s in samples:
 s['review']='Contact sheet visually inspected, including targeted source-claim recheck; no continuous playback or audio'
 s['reviewed_by']='studio_art_vfx_audio';s['review_receipt_utc']=stamp
 d=per[s['id']];d['slots']+=len(s['times_seconds']);d['times'].update(s['times_seconds']);d['sheets'].append(s['sheet'])
 for f in s['frames']:d['pixels'].add(f['decoded_pixels_sha256'])
save(R/'session004-video-samples.json',samples)
for v in videos['records']:
 d=per[v['id']];v.update(status='Downloaded and selected sampled stills visually reviewed; complete source not watched',sample_slots=d['slots'],distinct_requested_source_times=len(d['times']),distinct_decoded_resized_pixel_hashes=len(d['pixels']),sample_times=sorted(d['times']),contact_sheets=d['sheets'],decoder_pts_recorded=False)
 probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(L/v['path'])],capture_output=True,text=True).stderr
 v['probe']=probe;v['probe_has_audio_stream']='Audio:' in probe
 files=sorted((L/'Media').glob(v['id']+'-*'));v['media_files']=[dict(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in files]
videos['summary']=dict(video_count=len(videos['records']),video_bytes=sum(v['bytes'] for v in videos['records']),sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(sum(p['bytes'] for p in v['media_files']) for v in videos['records']),continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
save(R/'session004-media-receipt.json',videos)
evidence='''---
title: "Session 004 finished action evidence and direction studies"
date: 2026-10-25
tags: [smash-universe, cinematics, research-evidence]
---

# Session 004 finished action evidence and direction studies

Eight studies add source-specific cinematic problems: a character entrance through a physical task, lone-fighter versus group geography, differentiated weapon threats, a changing prop/environment constraint, contrasting attack intentions, bounded comic graphics, candidate tactical identities, and animation-led graphic transitions.

Four official video-only sources were downloaded at native available 720p formats. Selected stills were inspected through twelve contact sheets. The exact sample records distinguish requested source times from decoded-image hashes. Repeated requested times in overlapping sheets count once within their source. Different requested times can still decode to the same held image; these are not claimed as distinct animation poses. Decoder presentation timestamps were not collected.

This is sampled visual review, not continuous viewing, audio review, frame-perfect contact analysis or a tested R6 implementation. Downloading the full source file does not mean watching it. The short written companion sources establish limited identity or mechanic context; they do not authorize importing another game's balancing values.

## Review and retrieval

- [Eight studies and their source assignments](Records/session004-note-plan.json)
- [Source receipts and limitations](Records/session004-sources.json)
- [Video provenance, bytes and hashes](Records/session004-media-receipt.json)
- [Requested times, frames and contact sheets](Records/session004-video-samples.json)
- [Claim audit and production review questions](Records/session004-evidence-review.json)
- [Independent metadata, links and media audit](Records/session004-independent-audit.json)
- [Actual session interval and final totals](Records/session004-receipt.json)

## Focused next questions

Review continuous source intervals and their audio before drawing conclusions about rhythm, anticipation length or sound synchronization. The Samurai Jack compilation contains edits and repeated graphic poses; source timestamps alone do not identify a continuous movement interval. The Yoruichi trailer's labels explain intended categories, not measured active frames. Deadpool's official mechanics make some obstruction intentional, but a proposed SMASH overlay still requires its own visibility and cleanup specification.

For authoring, test one scene with body/weapon only before adding effects. Confirm rigid R6 support and contact from an independent angle. Then review the intended camera and actual export with Eclipse/Forge timing. These are next experiments, not work already performed. Candidate character studies do not change the roster, and all current locomotion, UI, combat and rig constraints remain in force.

Related:

- [Lane index](INDEX.md)
- [Reunion group geography](36%20Reunion%20maps%20a%20lone%20fighter%20against%20an%20armed%20group.md)
- [Chain and environment study](38%20Samurai%20Jack%20turns%20a%20chain%20into%20a%20changing%20spatial%20problem.md)
- [Attack intention study](39%20Yoruichi%20presents%20different%20attack%20intentions%20with%20one%20identity.md)
- [Bounded graphic comedy](40%20Deadpool%20graphic%20comedy%20needs%20an%20explicit%20visibility%20contract.md)
'''
(L/'Session 004 evidence.md').write_text(evidence,encoding='utf-8')
p=L/'INDEX.md';t=rd(p)
if 'Session%20004%20evidence.md' not in t:t+='\n- [Session 004 evidence and limitations](Session%20004%20evidence.md)\n'
p.write_text(t,encoding='utf-8')
review=dict(scope='Manual evidence critique; proposed acceptance exercises are not results',reviewed_utc=stamp,claims=[
dict(study=35,check='Object and location observations are restricted to named samples.',limit='No source sound trigger or continuous pause length inferred.',next='Compare entrance variants with fixed action and one insert removed.'),
dict(study=36,check='Wide, reverse, overhead and close coverage visibly appear in the sheets.',limit='Shooting order and exact timing remain unknown; historical equipment context only.',next='Ask a viewer to sketch three threats and the hero route from a rough cut.'),
dict(study=37,check='Weapon directions and pale/dark separation are visible.',limit='Attackers not assigned unverified names; no full attack order asserted.',next='Review each threat silhouette and motivation without VFX.'),
dict(study=38,check='Dense samples show weapon hand, Jack front, raised arm and chain; tree relationship appears later.',limit='No exact contact onset or continuous-motion claim; physical prop allowance does not authorize mesh energy.',next='Draw constraint-state cards before a rigid-R6 approximation.'),
dict(study=39,check='Official captions distinguish action categories; sampled compositions support the bounded observation.',limit='No hitbox, active-frame, balance or universal canon claim.',next='Blind-review approach versus response with labels and VFX disabled.'),
dict(study=40,check='Observed graphics plus official text support distinguishing intended vision obstruction from clutter.',limit='No audio or runtime behavior reviewed; no automatic permission for a playable obstruction.',next='Compare body-only, accents and full-gag versions and record where essential information fails.'),
dict(study=41,check='Three tactical sketches are explicitly original candidate exercises.',limit='No roster approval, canonical move list or finished capability claim.',next='Use one arena and opponent count to expose whether decisions differ.')],source_summary_policy='Short factual anchors are concentrated in source studies; candidate design and acceptance tasks are original proposals. No full transcripts or source text copied.',rules_reused=['Rigid R6, including female heroes; catalog/UGC hair only','Approved locomotion/fliers and Theme089/Inked Steel UI unchanged','Current dated combat exceptions override old G-only shorthand','Ordinary energy nonmesh; physical props and allowed constructs separately scoped'],remaining_gaps=['Continuous interval review','Audio review','Exact contact and animation timing','Actual isolated R6 authoring','Eclipse/Forge export and runtime cleanup','Candidate lore depth and approved roster status'])
save(R/'session004-evidence-review.json',review)
save(R/'session004-independent-audit.json',dict(pending=True));save(R/'session004-receipt.json',dict(status='Finalization pending',start_utc='2026-10-25T10:59:27Z'))
oldmanifest=json.loads(rd(L/'manifest.json'));old={e['path']:e for e in oldmanifest['entries']};plans={n['n']:n for n in plan}
entries=[];errors=[];edges={};links=0
for p in sorted(L.glob('*.md')):
 t=rd(p);m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S)
 try:meta=yaml.safe_load(m[1]) if m else {}
 except Exception as ex:meta={};errors.append(dict(file=p.name,error='YAML',detail=str(ex)))
 if not all(meta.get(k) for k in ['title','date','tags']):errors.append(dict(file=p.name,error='mandatory metadata'))
 if not isinstance(meta.get('tags'),list):errors.append(dict(file=p.name,error='tags not list'))
 if not re.search(r'^Related:',t,re.M):errors.append(dict(file=p.name,error='Related missing'))
 if '[[' in t:errors.append(dict(file=p.name,error='wikilink'))
 body=t[m.end():] if m else t;is_study=bool(re.match(r'^\d\d ',p.name));e=dict(old.get(p.name,{}));e.update(path=p.name,sha256=sha(p),body_words=wc(body),kind='study' if is_study else 'support')
 if is_study and int(p.name[:2]) in plans:
  n=int(p.name[:2]);prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0];prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip();e.update(original_study_words=wc(prose),source_ids=plans[n]['sources'],session='004',evidence='Sampled official visual sources and bounded primary text; original proposed production exercise, no implementation test')
 entries.append(e);edges[p.name]=[]
 for dest in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',t):
  u=urlsplit(dest.strip('<>'))
  if u.scheme or not u.path:continue
  links+=1
  if ' ' in dest:errors.append(dict(file=p.name,error='unencoded space',target=dest))
  target=(p.parent/unquote(u.path)).resolve()
  if not target.exists():errors.append(dict(file=p.name,error='missing target',target=dest))
  if target.parent==L.resolve() and target.suffix=='.md':edges[p.name].append(target.name)
seen=set();todo=['INDEX.md']
while todo:
 n=todo.pop()
 if n in seen:continue
 seen.add(n);todo.extend(edges.get(n,[]))
for e in entries:
 if e['path'] not in seen:errors.append(dict(file=e['path'],error='unreachable'))
prior=json.loads(rd(R/'session003-manifest-snapshot.json'));prior_changes=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if prior_changes:errors.append(dict(error='prior Markdown changed',files=prior_changes))
new=[e for e in entries if e.get('session')=='004'];summary=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),fresh_video_sources=4,fresh_written_sources=3,**videos['summary'],implementation_test=False,prior_markdown_preserved_except_index=not prior_changes)
oldmanifest.update(generated_utc=stamp,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries,session004=summary)
save(L/'manifest.json',oldmanifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=oldmanifest['studies'],local_links=links,index_reachability=len(seen),prior_prose_changed=prior_changes,errors=errors,passed=not errors)
save(L/'validation.json',validation);save(R/'session004-validation.json',validation)
sources=json.loads(rd(R/'session004-sources.json'));sources.update(receipt_generated_utc=stamp,summary=summary,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new],validation=validation,unused_or_unavailable=[dict(id='oJ09xdxzIJQ',reason='Overwatch Dragons already deeply studied in prior vault; not downloaded again'),dict(id='ZHhqwBwmRkI',reason='Still Here already deeply studied; not downloaded again'),dict(id='1_u0FybE8dQ',reason='Unavailable source; not used as evidence'),dict(topic='Toji versus Dagon',reason='Search surfaced fan edits; not used as primary visual evidence')],remaining_gaps=review['remaining_gaps'])
save(R/'session004-sources.json',sources)
ledger=json.loads(rd(L/'source-ledger.json'));ledger['session004_limits']='Four official videos, three bounded written primary sources; sampled stills only. Requested source times deduplicated within source; decoder PTS absent. No audio, continuous review or implementation test.';save(L/'source-ledger.json',ledger)
print(json.dumps(dict(summary=summary,total_studies=oldmanifest['studies'],markdown=oldmanifest['markdown_count'],prose_words=oldmanifest['original_study_words'],errors=errors),indent=2))
