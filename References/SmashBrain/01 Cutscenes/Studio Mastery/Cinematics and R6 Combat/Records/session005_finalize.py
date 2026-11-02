from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote, unquote, urlsplit
from collections import defaultdict
import hashlib, json, re, yaml, subprocess, os
import imageio_ffmpeg

L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat'); R=L/'Records'
V=L.parents[2]
def rd(p): return p.read_text(encoding='utf-8')
def save(p,o): p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def wc(t): return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",t))
stamp=datetime.now(timezone.utc).isoformat()
plan=json.loads(rd(R/'session005-note-plan.json'))
for item in plan:
    current=rd(next(L.glob(f"{item['n']:02d} *.md")))
    item['final_body_prose']=re.split(r'^## Sources(?: and local evidence)?\s*$',re.sub(r'^---\s*\n.*?\n---\s*\n','',current,flags=re.S),flags=re.M)[0]
    item['final_body_receipt_utc']=stamp
save(R/'session005-note-plan.json',plan)

# Connect only these new studies to relevant existing production chapters.
extra={45:[('Existing Battle Beast paired-contact chapter — historical specification, verify current implementation',V/'04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/chapters/C3 Opponent and two-actor contact.md')],47:[('Existing Battle Beast audio chapter — proposed mix, not listening approval',V/'04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/chapters/C5 Audio music and voice.md'),('Audio production library',V/'12 Audio and Voice/Development Studies/Audio/INDEX.md')],48:[('Existing Battle Beast audio chapter and its no-listening limitation',V/'04 Characters and Pop Culture/SMASH Roster/Battle Beast Ultimate 324/chapters/C5 Audio music and voice.md')]}
for n,items in extra.items():
    p=next(L.glob(f'{n:02d} *.md')); t=rd(p)
    for label,target in items:
        assert target.exists(),target
        rel=quote(os.path.relpath(target,L).replace('\\','/'),safe='/')
        if rel not in t: t+='\n- ['+label+']('+rel+')\n'
    p.write_text(t,encoding='utf-8')

samples=json.loads(rd(R/'session005-video-samples.json')); media=json.loads(rd(R/'session005-media-receipt.json'))
per=defaultdict(lambda:dict(slots=0,times=set(),pixels=set(),sheets=[]))
for s in samples:
    s['state']='Contact sheet visually inspected; source-claim checks performed'
    s['review']='Selected stills only; no continuous playback or audio'
    s['reviewed_by']='studio_art_vfx_audio'; s['review_receipt_utc']=stamp
    d=per[s['id']]; d['slots']+=len(s['times_seconds']); d['times'].update(s['times_seconds']); d['sheets'].append(s['sheet'])
    for f in s['frames']: d['pixels'].add(f['decoded_pixels_sha256'])
save(R/'session005-video-samples.json',samples)
for v in media['records']:
    d=per[v['id']]
    v.update(state='Downloaded and selected sampled stills visually reviewed; full source not watched',sample_slots=d['slots'],distinct_requested_source_times=len(d['times']),distinct_decoded_resized_pixel_hashes=len(d['pixels']),sample_times=sorted(d['times']),contact_sheets=d['sheets'],decoder_pts_recorded=False)
    v['source_type']='Creator preproduction reel' if v['id']=='jRwfcPj_-qs' else 'Official finished gameplay guide or cinematic teaser'
    probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(L/v['path'])],capture_output=True,text=True).stderr
    v['probe']=probe; v['probe_has_audio_stream']='Audio:' in probe
    files=sorted((L/'Media').glob(v['id']+'-*'))
    v['media_files']=[dict(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in files]
media['summary']=dict(video_count=len(media['records']),video_bytes=sum(v['bytes'] for v in media['records']),sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(sum(f['bytes'] for f in v['media_files']) for v in media['records']),continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
save(R/'session005-media-receipt.json',media)

evidence='''---
title: "Session 005 character staging and sound direction evidence"
date: 2026-10-25
tags: [smash-universe, cinematics, research-evidence]
---

# Session 005 character staging and sound direction evidence

Seven new studies examine action ownership in rough boards, heavy-character reach and support, paired throw contact, authored entrances, character sound palettes, playback-context review, and environmental staging in a teaser. The first-person animator account and sound-designer interview provide production testimony; the proposed SMASH procedures and acceptance exercises are original applications.

Four video-only references were collected: Jin Kum's Nimona storyboard-plus reel and Capcom's Marisa guide, Manon guide and Akuma teaser. The Nimona reel is preproduction material and may contain ideas absent from the released film. The three Capcom references show finished presentation, but their historical guide captions are not current balance evidence. Ten contact sheets were visually inspected. Five targeted sheets were rechecked against the final claims.

The records contain 120 sample slots and 110 distinct requested source timestamps, deduplicated within each source. Requested times are not measured animation event times. Held images may recur at different times; decoded image hashes are recorded separately. Decoder presentation timestamps were not captured. The full video files were downloaded, but no full-source continuous viewing or audio listening is claimed. The source formats contain video only.

## Evidence and reproducibility

- [Study assignments and drafting record](Records/session005-note-plan.json)
- [Primary source receipts and unavailable references](Records/session005-sources.json)
- [Video provenance, streams, bytes and hashes](Records/session005-media-receipt.json)
- [Prior discovery and video duplicate audit](Records/session005-dedup.json)
- [Exact requested samples, images and contact sheets](Records/session005-video-samples.json)
- [Claim critique and proposed production checks](Records/session005-evidence-review.json)
- [Independent metadata, links and media audit](Records/session005-independent-audit.json)
- [Actual session interval and output totals](Records/session005-receipt.json)

The Manon animator's creator page was read. Its first Vimeo embed returned HTTP401 and was not accessed further. Therefore the text-based authorship note does not pretend to analyze that reel's acting. Two proposed bridge clips were unavailable and supply no evidence. Jin Kum's written production post was already read in the previous session; it is reused context, not counted as a new written-source read. The linked creator reel was newly collected and sampled.

## Specific next investigations

For Nimona, compare a short continuous interval against its board drawing changes before inferring rhythm, then find an authorized final-film interval if the question is which ideas survived production. For Marisa, identify a continuous attack interval and separate the support-foot route from camera tracking; the current stills do not measure startup or recovery. For Manon, author one isolated two-rig contact exercise and examine it from a diagnostic angle before accepting the intended camera. Do not copy another game's hold durations into the current combat rules.

For sound, perform an actual controlled listening test before approving timbre, loudness, synchronization or comfort. The interview explains why these questions matter but is not an audition of the user's mix. The linked Battle Beast audio chapter also explicitly says its prior measurements were not listening. Preserve that distinction when Claude retrieves both notes.

For Akuma-inspired environmental direction, test a new body-and-set-only animatic with a visible before and after state. Add the proposed nonmesh energy treatment only after the event remains legible. A static composition study does not prove that an R6 export, camera transition or Forge cleanup works. Current rig, catalog-hair, approved locomotion, UI and dated combat constraints remain unchanged; candidate references do not change the roster.

Related:

- [Lane index](INDEX.md)
- [Rough-board action ownership](43%20Nimona%20rough%20fight%20boards%20assign%20action%20before%20detail.md)
- [Paired throws and shared space](45%20Manon%20paired%20throws%20require%20one%20shared%20spatial%20plan.md)
- [Character sonic materials](47%20Give%20combatants%20different%20sonic%20materials.md)
- [Playback-context review](48%20Judge%20sound%20scale%20in%20the%20actual%20playback%20context.md)
- [Environment as witness](49%20Akuma%20teaser%20makes%20the%20environment%20a%20witness.md)
'''
(L/'Session 005 evidence.md').write_text(evidence,encoding='utf-8')
review=dict(reviewed_utc=stamp,scope='Manual critique of bounded source claims and proposed acceptance exercises; not implementation or artistic sign-off',claims=[
dict(study=43,check='Rough drawings visibly assign threats, sword directions and pink animal forms; creator post identifies preproduction status.',limit='No final-film equivalence or continuous timing claimed.',experiment='Review a two-hero rough scene anonymously and identify who creates and uses each opening.'),
dict(study=44,check='Targeted samples show different support and extension configurations and a cinematic ending.',limit='No source startup/recovery/contact onset or exact force claimed.',experiment='Compare body-only diagnostic wide views with intended cinematic coverage; preserve current combat state rules.'),
dict(study=45,check='Samples show paired grasp, shared close framing and an inverted recipient.',limit='No recovered engine constraint system or exact grip timing claimed.',experiment='Author both actors against one contact ledger, test multiple target scales and interruption outcomes.'),
dict(study=46,check='First-person animator account supports capture plus authored attitude distinction.',limit='Creator Vimeo visual review unavailable; no source facial performance analysis claimed.',experiment='Compare two independently authored rigid-R6 entrances with the same walk route and different acknowledgment timing.'),
dict(study=47,check='Sound-designer interview discusses character palettes and revisions of tone.',limit='No audio source or game mix listened to; all sound choices remain proposed.',experiment='Audition role-specific cue palettes with matched conditions and identify the exact objectionable layer.'),
dict(study=48,check='Interview recounts playback-context misjudgment.',limit='No universal mix target or assumption that film5.1 is Roblox behavior.',experiment='Use a controlled same-segment A/B and record source, gain, playback hardware, competing cues and listener judgment.'),
dict(study=49,check='Targeted frames show environmental scale, red fist treatment and fragments.',limit='No exact impact rhythm, destruction causality or audio review.',experiment='Review body/set animatic first, then effects; ask what changed and which shot communicated it.')],source_summary_policy='Each source has short bounded anchors; no copied transcripts or verbatim quotes. Repeated sound-interview anchors across47and48 remain below200words combined. Original proposed procedures are not represented as source claims.',rules_reused=['Rigid R6 for every hero including female heroes; no invented joints','Catalog/UGC matching hair only; approved movement/fliers and UI unchanged','Current dated combat exceptions retained; launch knockback not silently relabeled knockdown','Nonmesh ordinary energy; physical props/sets and explicit construct allowance separate','Eclipse animation/camera and Forge effect handoff preserved'],remaining_gaps=['Continuous source review','Actual audio review','Exact contact, support and event timing','Isolated authored R6 acceptance exercise','Eclipse/Forge exported timing and lifecycle verification','New candidates remain references, not roster approvals'])
save(R/'session005-evidence-review.json',review)
save(R/'session005-independent-audit.json',dict(pending=True));save(R/'session005-receipt.json',dict(status='Finalization pending',start_utc='2026-10-25T11:30:33Z'))

oldmanifest=json.loads(rd(L/'manifest.json')); old={e['path']:e for e in oldmanifest['entries']}; plans={n['n']:n for n in plan}
entries=[]; errors=[]; edges={}; links=0
for p in sorted(L.glob('*.md')):
    t=rd(p); m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S)
    try: meta=yaml.safe_load(m[1]) if m else {}
    except Exception as ex: meta={};errors.append(dict(file=p.name,error='YAML',detail=str(ex)))
    if not all(meta.get(k) for k in ['title','date','tags']):errors.append(dict(file=p.name,error='mandatory metadata'))
    if not isinstance(meta.get('tags'),list):errors.append(dict(file=p.name,error='tags not list'))
    if not re.search(r'^Related:',t,re.M):errors.append(dict(file=p.name,error='Related missing'))
    if '[[' in t:errors.append(dict(file=p.name,error='wikilink'))
    body=t[m.end():] if m else t;is_study=bool(re.match(r'^\d\d ',p.name));e=dict(old.get(p.name,{}));e.update(path=p.name,sha256=sha(p),body_words=wc(body),kind='study' if is_study else 'support')
    if is_study and int(p.name[:2]) in plans:
        n=int(p.name[:2]);prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0];prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip()
        evidence='Bounded primary participant written account; original proposed exercise, no audio or implementation test' if n in [46,47,48] else 'Sampled creator/official visual source; original proposed production exercise, no continuous/audio or implementation test'
        e.update(original_study_words=wc(prose),source_ids=plans[n]['sources'],session='005',evidence=evidence)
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
prior=json.loads(rd(R/'session004-manifest-snapshot.json'));prior_changes=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if prior_changes:errors.append(dict(error='prior Markdown changed',files=prior_changes))
new=[e for e in entries if e.get('session')=='005'];summary=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),fresh_video_sources=4,new_video_id_discoveries=3,previously_discovered_lead_newly_downloaded=1,preexisting_downloads_reused=0,new_written_source_bodies=2,reused_written_source_bodies=1,**media['summary'],implementation_test=False,prior_markdown_preserved_except_index=not prior_changes)
oldmanifest.update(generated_utc=stamp,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries,session005=summary)
save(L/'manifest.json',oldmanifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=oldmanifest['studies'],local_links=links,index_reachability=len(seen),prior_prose_changed=prior_changes,errors=errors,passed=not errors)
save(L/'validation.json',validation);save(R/'session005-validation.json',validation)
sources=json.loads(rd(R/'session005-sources.json'));sources.update(receipt_generated_utc=stamp,summary=summary,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new],validation=validation,remaining_gaps=review['remaining_gaps'])
save(R/'session005-sources.json',sources)
ledger=json.loads(rd(L/'source-ledger.json'));ledger['session005_limits']='Four new sampled video sources: one creator preproduction reel and three official finished guides/teaser. Two new primary written bodies and one reused creator post. No continuous/audio review or implementation test. Unavailable Vimeo401 and bridge sources contribute no visual evidence.';save(L/'source-ledger.json',ledger)
print(json.dumps(dict(summary=summary,total_studies=oldmanifest['studies'],markdown=oldmanifest['markdown_count'],prose_words=oldmanifest['original_study_words'],errors=errors),indent=2))
