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
plan=json.loads(rd(R/'session006-note-plan.json'))
for item in plan:
    current=rd(next(L.glob(f"{item['n']:02d} *.md")))
    item['final_body_prose']=re.split(r'^## Sources(?: and local evidence)?\s*$',re.sub(r'^---\s*\n.*?\n---\s*\n','',current,flags=re.S),flags=re.M)[0]
    item['final_body_receipt_utc']=stamp
save(R/'session006-note-plan.json',plan)

samples=json.loads(rd(R/'session006-video-samples.json')); media=json.loads(rd(R/'session006-media-receipt.json'))
per=defaultdict(lambda:dict(slots=0,times=set(),pixels=set(),sheets=[]))
for s in samples:
    s['state']='Contact sheet visually inspected; source-claim checks performed'
    s['review']='Selected stills only; no continuous playback or audio'
    s['reviewed_by']='studio_art_vfx_audio'; s['review_receipt_utc']=stamp
    d=per[s['id']]; d['slots']+=len(s['times_seconds']); d['times'].update(s['times_seconds']); d['sheets'].append(s['sheet'])
    for f in s['frames']: d['pixels'].add(f['decoded_pixels_sha256'])
save(R/'session006-video-samples.json',samples)
for v in media['records']:
    d=per[v['id']]
    v.update(state='Downloaded and selected sampled stills visually reviewed; full source not watched',sample_slots=d['slots'],distinct_requested_source_times=len(d['times']),distinct_decoded_resized_pixel_hashes=len(d['pixels']),sample_times=sorted(d['times']),contact_sheets=d['sheets'],decoder_pts_recorded=False)
    v['source_type']='Official production featurette with live reference, boards and finished excerpts' if v['id']=='EjTIWhJ7gEE' else 'Official finished gameplay/cinematic reveal trailer'
    probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(L/v['path'])],capture_output=True,text=True).stderr
    v['probe']=probe; v['probe_has_audio_stream']='Audio:' in probe
    files=sorted((L/'Media').glob(v['id']+'-*'))
    v['media_files']=[dict(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in files]
media['summary']=dict(video_count=len(media['records']),video_bytes=sum(v['bytes'] for v in media['records']),sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(sum(f['bytes'] for f in v['media_files']) for v in media['records']),continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
media['original_experiment_media']=[dict(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted((L/'Media').glob('session006-*-proxy.png'))]
media['summary']['original_experiment_image_bytes']=sum(p['bytes'] for p in media['original_experiment_media'])
media['summary']['new_media_bytes']+=media['summary']['original_experiment_image_bytes']
save(R/'session006-media-receipt.json',media)

evidence='---\ntitle: "Session 006 filmed reference and contact-assumption evidence"\ndate: 2026-10-25\ntags: [smash-universe, cinematics, research-evidence]\n---\n\n# Session 006 filmed reference and contact-assumption evidence\n\nEight studies add a layered stunt-to-animation comparison, restrained character direction, movement-reference selection, early rig-demand tests, a social character entrance, graphic strike hierarchy, rigid-leg contact assumptions and meaningful dramatic duration. Cutscene direction remains the dominant subject. Historical studio testimony, inspected images, original proposed authoring procedures and executed mathematical experiments are separate evidence classes.\n\nTwo new video-only references were collected: Netflix\'s Blue Eye Samurai Making of a Warrior featurette and Arc System Works America\'s Slayer announcement trailer. All nine generated contact sheets were visually inspected. The featurette contains live performers, drawings, work-in-progress layout and finished excerpts; these must not all be labeled finished animation. No continuous playback or source audio was reviewed. The selected stills do not provide a complete choreography reconstruction or measured attack timings.\n\n## Evidence records\n\n- [Study assignments and drafting records](Records/session006-note-plan.json)\n- [Primary sources and unavailable pages](Records/session006-sources.json)\n- [Video provenance, streams, bytes and hashes](Records/session006-media-receipt.json)\n- [Prior discovery and binary duplicate audit](Records/session006-dedup.json)\n- [Exact sample times, image hashes and sheets](Records/session006-video-samples.json)\n- [Claim review and specific follow-up tasks](Records/session006-evidence-review.json)\n- [Rigid-box support cases](Records/session006-support-lab.json)\n- [Contact-selector angle sweep](Records/session006-contact-switch-lab.json)\n- [Independent metadata, media and experiment audit](Records/session006-independent-audit.json)\n- [Actual work interval and final totals](Records/session006-receipt.json)\n\n## What the isolated experiments establish\n\nThe first static proxy uses a rigid box at five angles and compares two contact assumptions. Pinning the underside center allows a corner to penetrate the floor at the nonzero tested angles. Translating the lowest corner to ground removes that penetration but creates edge contact. The second experiment sweeps sixty-one angles and demonstrates that selecting a different lowest corner while forcing it to a fixed world point can create a sudden required root translation. A separate horizontal-center comparison avoids that selector discontinuity but permits contact migration.\n\nThese results are analytical geometry, not a live R6 rig, mass/balance simulation, authored animation, Motor6D test or Eclipse export. The diagrams were visually inspected. The actual game was not read or modified for these experiments, so the mechanism is not asserted as the cause of its current footwork. Study56 explains what an implementation investigation would need to verify.\n\n## Important access and source limits\n\nThe separate Netflix Behind the Animation video format returned HTTP403; no saved video or visual claims come from that unavailable source. A Guilty Gear character page also returned403, and a distributor page timed out. The study instead uses the inspected official trailer and keeps its historical nature explicit. The Kung Fu Panda 2 interview was read as primary participant testimony; no Shen footage was watched in this session.\n\nAll new video IDs were checked against vault Markdown/JSON before download. The final audit also checks old common-extension videos of the same byte size before hashing any candidates. Differently encoded copies are not ruled out by binary equality. No raw asset packs, forced upscaling, installations or live-game changes occurred.\n\n## Next authoring questions\n\nCan a real approved R6 kick name and maintain its support state through interpolation? Can a two-actor scene preserve the same event across rehearsal, board, rough rig and final camera? Does restrained acting contain an actual attention decision? Does a proposed coat or accessory have a demonstrated action requirement? Does a graphic accent improve the contact\'s readability instead of hiding it? These require actual authored exports and, where relevant, listening and runtime checks; the current records do not imply those tests passed.\n\nRelated:\n\n- [Lane index](INDEX.md)\n- [Layered reference comparison](50%20Blue%20Eye%20Samurai%20aligns%20filmed%20action%20boards%20and%20final%20shots.md)\n- [Character movement vocabulary](52%20Lord%20Shen%20borrows%20coordination%20instead%20of%20a%20generic%20attack%20list.md)\n- [Rigid-leg contact assumptions](56%20A%20rigid%20leg%20needs%20an%20explicit%20ground%20contact%20assumption.md)\n- [Meaningful fight duration](57%20A%20fight%20earns%20its%20duration%20through%20changing%20character%20decisions.md)\n'
(L/'Session 006 evidence.md').write_text(evidence,encoding='utf-8')
review={'scope': 'Manual claim and evidence-class review; proposed cinematic acceptance not run', 'claims': [{'study': 50, 'check': 'Featurette visibly pairs live action with rendered imagery and boards with renders.', 'limit': 'No all-frame synchronization or complete choreography claim.', 'next': 'Map one continuous reference event to an actual rough R6 export.'}, {'study': 51, 'check': 'Character-restraint direction comes from the publisher article; image claims remain at named samples.', 'limit': 'No inference that all fighters should be restrained or no new rig for female heroes.', 'next': 'Compare patient and impulsive responses to the same visible cue.'}, {'study': 52, 'check': 'Choreographer identifies movement-reference combination.', 'limit': 'No Shen footage or invented canonical move list.', 'next': 'Develop approach/response/exit using one character-specific movement sentence.'}, {'study': 53, 'check': 'Interview supports early action tests to expose rig requirements.', 'limit': 'No claim that Shen rig features are available in R6.', 'next': 'Demonstrate three accessory extremes and one rough interval before polishing.'}, {'study': 54, 'check': 'Trailer samples establish social tableau and composed close presentation.', 'limit': 'No continuous transformation or audio account.', 'next': 'Show one relationship and connect it to the first motivated action.'}, {'study': 55, 'check': 'Wide action, bright accents and close presentation are visibly distinct.', 'limit': 'No source hitstop, shader, hitbox or damage values inferred.', 'next': 'Compare body-only, primary-accent and full effect exports.'}, {'study': 56, 'check': 'Static geometric assertions executed and both diagrams inspected.', 'limit': 'No live-rig diagnosis, animation test, time axis or balance proof.', 'next': 'Inspect actual rig geometry and contact ownership through a continuous authored interval.'}, {'study': 57, 'check': 'Tone/story emphasis comes from participant testimony.', 'limit': 'Historical productivity is not an AI schedule promise.', 'next': 'Review each beat for a changed tactic or situation.'}], 'source_summary_policy': 'Brief factual anchors; repeated Guenoden anchors across52,53,57 remain below200words combined. Original authoring proposals are not source assertions.', 'remaining_gaps': ['Continuous source playback', 'Audio listening', 'Actual approved R6 pose/animation export', 'Contact behavior under real rig conventions and interpolation', 'Eclipse/Forge handoff and lifecycle execution', 'Character candidates not approved roster additions']}
review['reviewed_utc']=stamp
save(R/'session006-evidence-review.json',review)
save(R/'session006-independent-audit.json',dict(pending=True));save(R/'session006-receipt.json',dict(status='Finalization pending',start_utc='2026-10-25T12:01:09Z'))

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
        evidence='Bounded primary participant written account; original proposed exercise, no audio or implementation test' if n in [52,53,57] else 'Sampled creator/official visual source; original proposed production exercise, no continuous/audio or implementation test'
        if n==56: evidence='Two isolated static mathematical contact experiments executed; not a live R6 rig, animation or implementation test'
        e.update(original_study_words=wc(prose),source_ids=plans[n]['sources'],session='006',evidence=evidence)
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
prior=json.loads(rd(R/'session005-manifest-snapshot.json'));prior_changes=[e['path'] for e in prior['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if prior_changes:errors.append(dict(error='prior Markdown changed',files=prior_changes))
new=[e for e in entries if e.get('session')=='006'];summary=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),fresh_video_sources=2,new_video_id_discoveries=2,previously_discovered_lead_newly_downloaded=0,preexisting_downloads_reused=0,new_written_source_bodies=2,reused_written_source_bodies=0,**media['summary'],implementation_test=False,isolated_mathematical_experiments=2,prior_markdown_preserved_except_index=not prior_changes)
oldmanifest.update(generated_utc=stamp,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries,session006=summary)
save(L/'manifest.json',oldmanifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=oldmanifest['studies'],local_links=links,index_reachability=len(seen),prior_prose_changed=prior_changes,errors=errors,passed=not errors)
save(L/'validation.json',validation);save(R/'session006-validation.json',validation)
sources=json.loads(rd(R/'session006-sources.json'));sources.update(receipt_generated_utc=stamp,summary=summary,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new],validation=validation,remaining_gaps=review['remaining_gaps'])
save(R/'session006-sources.json',sources)
ledger=json.loads(rd(L/'source-ledger.json'));ledger['session006_limits']='Two newly collected official video-only sources, two primary written bodies; sampled images only. Two original isolated static geometry experiments, no live R6 rig or animation test. No continuous or audio review. Unavailable sources supply no claims.';save(L/'source-ledger.json',ledger)
print(json.dumps(dict(summary=summary,total_studies=oldmanifest['studies'],markdown=oldmanifest['markdown_count'],prose_words=oldmanifest['original_study_words'],errors=errors),indent=2))
