from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote,urlsplit,quote
import hashlib,json,re,subprocess
import imageio_ffmpeg,yaml
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def read(p):return p.read_text(encoding='utf-8')
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wc(t):return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",t))
now=datetime.now(timezone.utc);stamp=now.isoformat()
newfiles=sorted(p for p in L.glob('[0-9][0-9] *.md') if 27<=int(p.name[:2])<=34)
for p in newfiles:
 t=read(p);t=re.sub(r'(^# [^\n]+)\n(?=## )',r'\1\n\n',t,flags=re.M);p.write_text(t,encoding='utf-8')
# Attribute the publisher-written companion accurately rather than claiming the tutorial text was authored by Wong.
p=L/'29 Translate flexible reference poses into rigid R6.md';t=read(p).replace('Anthony Wong\'s Animation Mentor pose tutorial discusses','Animation Mentor\'s written companion to Anthony Wong\'s pose tutorial discusses').replace('primary animator article body read; embedded video not viewed','creator-hosted tutorial companion read; embedded video not viewed');p.write_text(t,encoding='utf-8')
p=L/'INDEX.md';t=read(p).replace('Seven new studies connect primary creator accounts','Eight new studies connect primary creator accounts').replace('No continuous video or audio review and no implementation test occurred.','No continuous video or audio review and no game implementation test occurred; one isolated mathematical experiment is separately labeled.')
if '34%20Diagnose' not in t:t+='- [Diagnose foot sliding in the correct reference frame](34%20Diagnose%20foot%20sliding%20in%20the%20correct%20reference%20frame.md)\n'
p.write_text(t,encoding='utf-8')
sources=json.loads(read(R/'session003-sources.json'))
newsource=dict(id='S31',title='Roblox CFrame datatype reference',url='https://create.roblox.com/docs/reference/engine/datatypes/CFrame',scope='Relevant object/world point/vector conversion method signatures and multiplication signatures',state='official API signatures checked; no Studio execution',session='003',derived_word_budget=200,summary_policy='Brief API anchor only; numerical experiment is original and separately scoped')
if not any(s['id']=='S31' for s in sources['sources']):sources['sources'].append(newsource)
for s in sources['sources']:
 if s['id']=='S26':s['state']='creator-hosted written tutorial companion read; embedded video not viewed'
ledger=json.loads(read(L/'source-ledger.json'))
for s in sources['sources']:
 ledger['sources']=[v for v in ledger['sources'] if v['id']!=s['id']]+[s]
ledger['session003_limits']='Six fresh written primary sources, one official creator video, one API-signature check; 48 inspected sample slots / 43 distinct timestamps. One isolated rigid-point algebra experiment; no continuous/audio review or game/animation implementation test.'
save(L/'source-ledger.json',ledger)
samples=json.loads(read(R/'session003-video-samples.json'))
for s in samples:s['review']='Visually inspected contact sheet; no continuous playback or audio';s['reviewed_utc']=stamp
save(R/'session003-video-samples.json',samples)
video=L/'Media/T6wnbfVDmVE-video-only.mp4';alltimes=[v for s in samples for v in s['times_seconds']]
probe=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-i',str(video)],capture_output=True,text=True).stderr
media=dict(id='T6wnbfVDmVE',source_url='https://www.youtube.com/watch?v=T6wnbfVDmVE',channel='Eric Jacobus',channel_id='UCQINCBT70eomwMIPR1BnjLg',upload_date='2016-02-29',duration_seconds_metadata=130,path=str(video.relative_to(L)).replace('\\','/'),bytes=video.stat().st_size,sha256=sha(video),video_only=True,continuous_viewing=False,audio_review=False,sample_slots=len(alltimes),distinct_source_timestamps=len(set(alltimes)),dedup_check='Prior to download, rg found no matching source ID in vault Markdown/JSON/CSV; file hashes recorded for later exact duplicate checks.',probe=probe,sample_receipt='Records/session003-video-samples.json',media_files=[dict(path=str(p.relative_to(L)).replace('\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted((L/'Media').glob('T6wnbfVDmVE-*'))])
save(R/'session003-media-receipt.json',media)
cards=[
 (27,'What visible decision changes the cadence?','Compare identical action/camera/duration across baseline, intentional holds and overheld pass.','Unmotivated stutter or a camera cut that hides missing acting.'),
 (28,'Can a reviewer name three major events with secondary layers hidden?','Export primary actors alone, then add subordinate layers one at a time.','Tentacles, trails or props compete with the aimed contact.'),
 (29,'Which reference function survives using only rigid R6 controls?','Compare intention, support and silhouette separately from source anatomy.','Extra knee/elbow geometry or a flattering camera hiding impossible support.'),
 (30,'Which source interval is uninterrupted, and what contact remains unseen?','Inspect exact sampled times and edits; request continuous review before copying spacing.','Velocity estimated across a cut or a landing inferred from another move.'),
 (31,'Is the defect route, spacing or orientation?','Lock two variables and alter only the third; compare side and beauty exports.','Correct endpoints with a backwards spin or occluded apex between them.'),
 (32,'What question does this transition raise and what shot answers it?','Compare direct cut, brief pause and stopdown with fixed shot order.','Decorative pause without a new inference or proof of gameplay.'),
 (33,'Can the effect origin, route, target and release be identified?','Compare route spacing and lifetime independently at equal element count.','Density hides hands or a trail bridges a reset.'),
 (34,'What should stay attached to what, and in which coordinate frame?','Separate screen-space appearance from support-relative attachment measurement.','A one-point mathematical pass mistaken for a full rig/collision solution.')]
save(R/'session003-direction-questions.json',dict(scope='Original review instructions; not acceptance results',cards=[dict(study='../'+next(p.name for p in newfiles if p.name.startswith(str(n)+' ')),question=q,exercise=e,failure=f) for n,q,e,f in cards]))
manifest=json.loads(read(L/'manifest.json'));old={e['path']:e for e in manifest['entries']};plan={n['n']:n for n in json.loads(read(R/'session003-note-plan.json'))}
entries=[];errors=[];edges={};local_links=0
for p in sorted(L.glob('*.md')):
 t=read(p);m=re.match(r'^---\s*\n(.*?)\n---\s*\n',t,re.S)
 try:meta=yaml.safe_load(m[1]) if m else {}
 except Exception as ex:meta={};errors.append(dict(file=p.name,error='YAML',detail=str(ex)))
 if not all(meta.get(k) for k in ['title','date','tags']):errors.append(dict(file=p.name,error='metadata'))
 if not isinstance(meta.get('tags'),list):errors.append(dict(file=p.name,error='tags type'))
 if not re.search(r'^Related:',t,re.M):errors.append(dict(file=p.name,error='Related missing'))
 if '[[' in t:errors.append(dict(file=p.name,error='wikilink'))
 body=t[m.end():] if m else t;study=bool(re.match(r'^\d\d ',p.name));e=dict(old.get(p.name,{}))
 prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0];prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip()
 e.update(path=p.name,sha256=sha(p),body_words=wc(body),kind='study' if study else 'support')
 if study and int(p.name[:2])>=27:
  n=int(p.name[:2]);e.update(original_study_words=wc(prose),session='003',source_ids=plan[n]['sources'] if n in plan else ['S31'],evidence='source reading and original proposed exercise; no game implementation')
  if n==30:e['evidence']='48 sample slots / 43 distinct timestamps visually inspected; no continuous playback or audio'
  if n==34:e['evidence']='Official API signatures checked; offline Python rigid-point algebra executed; no rig, runtime or animation test'
 entries.append(e);edges[p.name]=[]
 for dest in re.findall(r'!?\[[^\]]*\]\(([^\n]*?)\)',t):
  u=urlsplit(dest.strip('<>'))
  if u.scheme or not u.path:continue
  local_links+=1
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
snapshot=json.loads(read(R/'session002-manifest-snapshot.json'))
prior_changes=[e['path'] for e in snapshot['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if prior_changes:errors.append(dict(error='prior prose changed',files=prior_changes))
new=[e for e in entries if e.get('session')=='003']
summary=dict(new_studies=len(new),new_original_study_words=sum(e['original_study_words'] for e in new),fresh_written_sources=6,api_signature_sources=1,fresh_video_sources=1,sample_slots=len(alltimes),distinct_timestamps=len(set(alltimes)),video_bytes=media['bytes'],new_media_bytes=sum(e['bytes'] for e in media['media_files']),offline_math_cases=8,continuous_viewing=False,audio_review=False,game_implementation_test=False,prior_markdown_preserved_except_index=not prior_changes)
manifest.update(generated_utc=stamp,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries,session003=summary)
save(L/'manifest.json',manifest)
validation=dict(generated_utc=stamp,markdown_count=len(entries),studies=manifest['studies'],local_links=local_links,index_reachability=len(seen),prior_prose_changed=prior_changes,errors=errors,passed=not errors)
# This audit file is independently refreshed by the separate audit script next.
save(R/'session003-independent-audit.json',dict(pending=True))
save(L/'validation.json',validation);save(R/'session003-validation.json',validation)
sources.update(receipt_generated_utc=stamp,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids','evidence']} for e in new],summary=summary,validation=validation,unavailable_candidates=[dict(url='https://research.dreamworks.com/wp-content/uploads/2018/07/PussInBoots_Beanstalk_DWA_2012.pdf',result='Redirected to generic research page; source body not accepted'),dict(url='https://www.youtube.com/watch?v=XY-XgQ25fKM',result='Unavailable'),dict(url='https://www.youtube.com/watch?v=xgZLXyqbYOc',result='Unavailable; legacy Universal host page also redirected'),dict(url='https://www.youtube.com/watch?v=RqrXhwS33yc',result='Unavailable'),dict(url='https://www.youtube.com/watch?v=XDEvN4UeAZw',result='Unavailable')],tool_failures=['Initial Jin metadata console output encoding failed; retry succeeded','Initial shell quoting of sample edit failed; file patch and extraction succeeded'],remaining_gaps=['Continuous source interval and audio review','Complete uninterrupted landing study','Actual rigid R6 authoring comparison','Installed Eclipse/Forge export and interruption tests','Viewer review of proposed trailer and cadence variants'])
save(R/'session003-sources.json',sources)
print(json.dumps(dict(summary=summary,total_studies=manifest['studies'],total_prose_words=manifest['original_study_words'],markdown=len(entries),errors=errors),indent=2))
