from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote,urlsplit
import hashlib,json,re

L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
R=L/'Records'
def read(p):return p.read_text(encoding='utf-8')
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def wc(t):return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",t))
now=datetime.now(timezone.utc).isoformat()

p=L/'17 Three actor eyelines and attention ownership.md'
t=read(p).replace('The embedded performance was not watched.','No continuous performance review was performed; later sampled frames are documented in study 26.')
if '26%20Sampled' not in t:t+='- [Sampled Rock and Twig staging study](26%20Sampled%20staging%20study%20of%20Seymour%20Rock%20and%20Twig.md)\n'
p.write_text(t,encoding='utf-8')

p=L/'INDEX.md';t=read(p)
if '26%20Sampled' not in t:
 t+='- [Sampled Rock and Twig staging study](26%20Sampled%20staging%20study%20of%20Seymour%20Rock%20and%20Twig.md) — targeted official tutorial frames and an original attention-isolation exercise.\n'
 t=t.replace('Nine additional original studies address','Ten additional original studies address')
 t=t.replace('These are proposed procedures and exercises, not tested animation or live-game changes.','These are proposed procedures and exercises, not tested animation or live-game changes. The Session 002 section below adds ten further studies and fresh sampled evidence.')
p.write_text(t,encoding='utf-8')

p=L/'Session 002 evidence.md';t=read(p)
t=t.replace('This pass adds nine original production studies, numbered 17–25.','This pass adds ten original production studies, numbered 17–26.')
t=t.replace('No linked video was continuously watched, no audio was reviewed, and no proposed runtime or animation experiment was executed.','One official Animation Mentor tutorial was subsequently downloaded as a 36,906,332-byte video-only reference; 48 frames were extracted and visually inspected, including 24 one-second samples of the displayed finished render. No linked video was continuously watched, no audio was reviewed, and no proposed runtime or animation experiment was executed.')
if '## Targeted video inspection' not in t:
 t+='''

## Targeted video inspection

S23 is the official [Animated Character Staging video](https://www.youtube.com/watch?v=8zpYyH0EmxY), linked by S19. The full file was downloaded to make sampling reliable; download duration is not viewing duration. Four sheets include presentation slides, late tutorial views and a targeted displayed-render interval. Source-video timestamps and image hashes are recorded in the sample receipt. Sampling does not establish continuous timing, smoothness, or the audience's actual attention.

The first partial-download attempt failed because yt-dlp did not recognize the provided FFmpeg executable for that operation. The executable was present and later worked for frame extraction. This was a tool-path/recognition failure, not evidence that FFmpeg was absent. A direct video-only download succeeded without installation. Both attempt receipts are preserved.

- [Sampled study and exact review limits](26%20Sampled%20staging%20study%20of%20Seymour%20Rock%20and%20Twig.md)
- [Source-video download receipt](Records/session002-media-receipt.json)
- [Frame sampling receipt](Records/session002-video-samples.json)
'''
p.write_text(t,encoding='utf-8')

source={'id':'S23','title':'Animation Mentor — Animated Character Staging, Nathaniel Seymour','url':'https://www.youtube.com/watch?v=8zpYyH0EmxY','state':'official creator-channel video metadata verified; video-only download; 48 sampled frames visually inspected; no continuous viewing or audio','scope':'source times 0–80 presentation, 1274–1406 broad late sampling, 1355–1378 targeted one-second samples; exact lists in Records/session002-video-samples.json','anchor':'Sampled visible staging observations appear only in study 26; temporal interpolation and gaze behavior are not claimed.','derived_word_budget':200}
ledger=json.loads(read(L/'source-ledger.json'))
if not any(s['id']=='S23' for s in ledger['sources']):ledger['sources'].append(source)
ledger['session002_limits']='Eight fresh text sources; two source stills; one official video-only reference with 48 sampled frames. No continuous video, audio or implementation testing.'
save(L/'source-ledger.json',ledger)
samples=json.loads(read(R/'session002-video-samples.json'))
for s in samples:s['review']='visually inspected as contact sheet; no continuous playback';s['reviewed_utc']=now
save(R/'session002-video-samples.json',samples)
media=json.loads(read(R/'session002-media-receipt.json'))
media['state']='downloaded; 48 sample slots visually inspected, representing 46 distinct source timestamps'
media['sample_slots']=48
media['distinct_source_timestamps']=46
media['sample_receipt']='Records/session002-video-samples.json'
media['partial_attempt_note']='yt-dlp did not recognize configured FFmpeg for partial download; same existing executable later extracted frames successfully. No installation occurred.'
save(R/'session002-media-receipt.json',media)

manifest=json.loads(read(L/'manifest.json'));old={e['path']:e for e in manifest['entries']}
entries=[];errors=[];edges={}
for p in sorted(L.glob('*.md')):
 t=read(p);body=t.split('---',2)[-1];entry=dict(old.get(p.name,{}))
 isstudy=bool(re.match(r'^\d\d ',p.name))
 prose=re.split(r'^## Sources(?: and local evidence)?\s*$',body,flags=re.M)[0]
 prose=re.sub(r'^\s*# [^\n]+\n','',prose,count=1).strip()
 entry.update(path=p.name,sha256=sha(p),body_words=wc(body),kind='study' if isstudy else 'support')
 if isstudy and int(p.name[:2])>=17:
  entry.update(original_study_words=wc(prose),session='002')
 if p.name.startswith('26 '):entry.update(source_ids=['S19','S23'],evidence='48 sampled video frames inspected; original proposed comparison; no continuous playback, audio or implementation')
 entries.append(entry)
 if not all(re.search('^'+field+':',t,re.M) for field in ['title','date','tags']):errors.append({'file':p.name,'error':'metadata'})
 if not re.search(r'^Related:',t,re.M):errors.append({'file':p.name,'error':'Related missing'})
 if '[[' in t:errors.append({'file':p.name,'error':'wikilink'})
 edges[p.name]=[]
 for dest in re.findall(r'\[[^\]]*\]\(([^)]+)\)',t):
  if urlsplit(dest).scheme or dest.startswith('#'):continue
  if ' ' in dest:errors.append({'file':p.name,'error':'unencoded space','target':dest})
  target=(p.parent/unquote(dest.split('#')[0].strip('<>'))).resolve()
  if not target.exists():errors.append({'file':p.name,'error':'missing target','target':dest})
  if target.parent==L.resolve() and target.suffix=='.md':edges[p.name].append(target.name)
seen=set();pending=['INDEX.md']
while pending:
 x=pending.pop()
 if x in seen:continue
 seen.add(x);pending.extend(edges.get(x,[]))
for p in L.glob('*.md'):
 if p.name not in seen:errors.append({'file':p.name,'error':'unreachable'})
snapshot=json.loads(read(R/'session001-manifest-snapshot.json'))
priorchanges=[e['path'] for e in snapshot['entries'] if e['path']!='INDEX.md' and sha(L/e['path'])!=e['sha256']]
if priorchanges:errors.append({'error':'prior prose changed','files':priorchanges})
for e in entries:
 if e['sha256']!=sha(L/e['path']):errors.append({'file':e['path'],'error':'hash mismatch'})
new=[e for e in entries if e.get('session')=='002' and e['kind']=='study']
manifest.update(generated_utc=now,studies=sum(e['kind']=='study' for e in entries),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e.get('original_study_words',0) for e in entries),entries=entries)
manifest['session002']={'new_studies':len(new),'new_original_study_words':sum(e['original_study_words'] for e in new),'fresh_text_sources':8,'fresh_video_source':1,'new_stills':2,'sampled_video_frames':46,'contact_sheet_sample_slots':48,'video_bytes':36906332,'continuous_viewing':False,'audio_review':False,'prior_markdown_preserved_except_index':not priorchanges}
save(L/'manifest.json',manifest)
validation={'generated_utc':now,'markdown_count':len(entries),'studies':manifest['studies'],'all_local_links_resolve':not any(e['error']=='missing target' for e in errors),'metadata_and_related_valid':not any(e['error'] in ['metadata','Related missing'] for e in errors),'index_reachability':len(seen),'prior_prose_changed':priorchanges,'independent_hash_check':not any(e['error']=='hash mismatch' for e in errors),'errors':errors}
save(L/'validation.json',validation);save(R/'session002-validation.json',validation)
receipt=json.loads(read(R/'session002-sources.json'))
if not any(s['id']=='S23' for s in receipt['sources']):receipt['sources'].append(source)
receipt.update(receipt_generated_utc=now,new_studies=[{k:e[k] for k in ['path','sha256','original_study_words','source_ids']} for e in new],validation=validation,video_receipt='Records/session002-media-receipt.json',sample_receipt='Records/session002-video-samples.json')
save(R/'session002-sources.json',receipt)
print(json.dumps({'new_studies':len(new),'new_words':sum(e['original_study_words'] for e in new),'studies':manifest['studies'],'total_prose_words':manifest['original_study_words'],'markdown_count':len(entries),'errors':errors,'prior_changes':priorchanges},indent=2))
