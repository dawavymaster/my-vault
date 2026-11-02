from pathlib import Path
from urllib.parse import quote,unquote
from datetime import datetime,timezone
import json,re,hashlib
R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
write=lambda p,o:p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat();start='2026-10-25T13:01:40+00:00'
old=read(D/'manifest.json');ledger=read(D/'source-ledger.json')
if not (R/'manifest-session007-snapshot.json').exists():write(R/'manifest-session007-snapshot.json',old)
base=read(R/'manifest-session007-snapshot.json')
new_sources=[
('S64','Vincent Wang Motive — How Dead Space Taps into PS5 Haptics and Adaptive Triggers','2023-01-25','https://blog.playstation.com/2023/01/25/how-dead-space-taps-into-ps5-haptics-and-adaptive-triggers-for-immersive-horror/','Main body read. Platform-specific historical feature account; linked demonstrations, audio, haptics and controller use not reviewed. No Roblox capability equivalence.','primary-studio-feature-account-text-read'),
('S65','Mila Pavlin Santa Monica — God of War Ragnarok Accessibility Features Revealed','2022-05-19','https://blog.playstation.com/?p=364812','Previously used in the earlier player-production accessibility study; main article body reread, including subtitles, captions, remapping, navigation and audio cues. One official caption-settings still newly inspected. No settings operated, audio heard or linked footage watched.','reused-primary-account-reread-and-one-new-still-reviewed'),
('S66','Grace Orlady Santa Monica — God of War Ragnarok Brings New Features to PC','2024-09-18','https://blog.playstation.com/2024/09/18/god-of-war-ragnarok-brings-a-host-of-new-features-to-pc-available-tomorrow/','Main feature body read, focused on reduced puzzle hints and cinematic audio description. No demonstration, gameplay, audio or fan-kit media reviewed. Historical account, not current account requirements or measured player outcomes.','primary-studio-feature-account-text-read'),
('S67','Motive — Dead Space Audio Developer Livestream','exact publication date not exposed in fetched body','https://www.ea.com/ea-studios/motive/news/focus-on-deadspace-audio-design','Full short announcement body read. Names exertion/heart/breath/dialogue system, environmental occlusion and weapon-audio updates. The livestream itself was not watched or heard; no implementation breakdown inferred from the announcement.','primary-studio-announcement-text-read-only'),
('S68','Worlds Edge — Age of Empires IV Embarks on a New Journey to PlayStation 5','2025-10-22','https://www.ageofempires.com/news/age-of-empires-iv-embarks-on-a-new-journey-to-playstation-5-starting-november-4th/','Main production and feature body read. Two official console interface stills directly inspected, including villager-priority configuration. No control operation, allocation algorithm, gameplay or ease-of-use claim independently verified.','primary-studio-production-account-and-two-stills-reviewed'),
('S69','Anita Mortaloni Xbox — New Accessibility Updates','2023-10-17','https://news.xbox.com/en-us/2023/10/17/xbox-new-accessibility-updates/','Focused Sea of Thieves feature section read, covering directional, pitch and lock-on audio cues. Other nearby platform context accessed but not used as a technical implementation source. No demonstration watched or listened to, current client behavior verified or player trial conducted.','official-platform-feature-account-focused-text-read'),
('S70','Ashley Tsao Riot — VALORANT Patch Notes 10.07','2025-04-15','https://playvalorant.com/en-gb/news/valorant-patch-notes-10-07/','Full main patch-note body read, including invalid-action/interface-context, observer-duration and lingering-audio records. Historical defects and changes, not independently reproduced outcomes or current client assertions. Images and gameplay not reviewed.','primary-studio-patch-record-text-read'),
]
write(R/'session008-new-sources.json',new_sources)
summaries={
63:'Assign haptic feedback a truthful event meaning and a fallback when hardware or a channel is unavailable.',
64:'Preserve the fact, audience, precision and lifecycle of accessible information across changing states.',
65:'Retire stale hints and preserve discovery agency while offering requested assistance with explicit knowledge state.',
66:'Separate character exertion performance from gameplay authority and define queued-line and recovery ownership.',
67:'Preserve subject, action, target and commitment when complex controller command modes change.',
68:'Recover from invalid actions while retaining context, focus and the correct request identity.',
69:'Hand off current permitted presentation to spectators without replaying stale history or leaking private facts.',
70:'Expose delegated policy, authority, exceptions, override and stop behavior instead of promising automatic success.',
}
entries=[read(p) for p in sorted(R.glob('[0-9][0-9].json'))];byid={e['id']:e for e in entries}
for e in entries:
 if e['id']<63:continue
 p=D/e['file'];t=p.read_text(encoding='utf-8')
 links=['[Track index](INDEX.md)','[Source ledger](SOURCES.md)']+[f"[{byid[i]['title']}]({quote(byid[i]['file'])})" for i in e['peer_ids']]
 t=re.sub(r'^Related:.*$', 'Related: '+', '.join(links),t,flags=re.M)
 if e['id'] in (64,67,70):
  t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: primary-text-and-official-static-image-review-with-original-exercise')
  e.update(still_images_viewed=1,evidence='primary article text and one official still directly reviewed; original exercise proposed; no audio, motion or runtime test')
 p.write_text(t,encoding='utf-8');write(R/f"{e['id']:02d}.json",e)
for sid,title,published,url,scope,status in new_sources:
 row=dict(id=sid,title=title,published=published,url=url,accessed_date='2026-10-25',status=status,scope=scope,studies=[e['id'] for e in entries if sid in e['source_ids']],source_kind='primary',still_images_viewed=2 if sid=='S68' else 1 if sid=='S65' else 0,sampled_frames_viewed=0,continuous_footage_viewed=False,footage_viewed=False,audio_reviewed=False,implementation_tested=False,prior_vault_reused_source=sid=='S65')
 ledger['read_sources']=[x for x in ledger['read_sources'] if x['id']!=sid]+[row]
blocked=dict(id='B08',title='Rare — Disability Pride Month 2024',url='https://www.seaofthieves.com/news/disability-pride-month-2024',status='metadata-discovery-only',failure='Official body fetch returned HTTP 403. Search snippet not used as substantive evidence. The separately read official Xbox feature account is S69; it is not a claim of reading this Rare article.')
ledger['discovery_only']=[x for x in ledger['discovery_only'] if x['id']!='B08']+[blocked];ledger['updated_utc']=now
write(D/'source-ledger.json',ledger)
sources=(D/'SOURCES.md').read_text(encoding='utf-8')
sources=re.sub(r'\n## S64 —[\s\S]*?(?=\n## Discovery-only records)','',sources)
addition=''
for sid,title,published,url,scope,status in new_sources:
 users=', '.join(str(e['id']) for e in entries if sid in e['source_ids'])
 addition+=f'\n## {sid} — {title}\n\n[Primary source]({url}) · Published {published}.\n\n{scope}\n\nEvidence mode: **{status}**. Used in studies {users}.\n'
sources=sources.replace('\n## Discovery-only records',addition+'\n## Discovery-only records')
sources=re.sub(r'^- \*\*B08.*\n','',sources,flags=re.M)
sources=sources.replace('\nRelated:',f"\n- **B08 — [{blocked['title']}]({blocked['url']})**: {blocked['failure']}\n\nRelated:")
(D/'SOURCES.md').write_text(sources,encoding='utf-8')
index=(D/'INDEX.md').read_text(encoding='utf-8')
index=index.replace('sixty-two original applied studies across seven active research sessions','seventy original applied studies across eight active research sessions').replace('twenty-three directly inspected official still images','twenty-six directly inspected official still images')
index=re.sub(r'^- \[(?:6[3-9]|70) —.*\n','',index,flags=re.M)
insert=''.join(f"- [{n:02d} — {byid[n]['title']}]({quote(byid[n]['file'])}): {summaries[n]}\n" for n in range(63,71))
index=index.replace('\nUse the [review packet]', '\n'+insert+'\nUse the [review packet]')
new_evidence='''Seventy primary source entries have relevant body text or presentation sections read. Session 008 adds seven primary entries and three directly inspected official UI stills, bringing the track to twenty-six stills plus one GIF frame. Three community reports remain unverified. Eight failed candidates remain discovery-only. No continuous footage, audio, live player session or runtime implementation was reviewed. The earlier large Guerrilla presentation container was discarded after retaining small evidence extracts and a download receipt. The eight new [feedback-truth review tasks](SESSION008_FEEDBACK_TRUTH_LAB.md) are unattempted and unscored; no model, player or runtime test ran in this session. Prior local synthetic checks remain bounded invented-data exercises.\n\n'''
index=re.sub(r'(## Evidence and next work\n\n)[\s\S]*?(?=Related:)',lambda m:m.group(1)+new_evidence,index)
routes='- **Feedback or controls become untruthful after a transition:** use 63 for haptic fallbacks, 64 for information entitlement, 65 for hint expiry, 66 for exertion ownership, 67 for command intent, 68 for invalid-action recovery, 69 for spectator handoffs and 70 for delegated policy.\n'
if routes not in index:index=index.replace('## Current project constraints',routes+'\n## Current project constraints')
(D/'INDEX.md').write_text(index,encoding='utf-8')
gaps=(D/'GAPS.md').read_text(encoding='utf-8')
gap='| 2 | Feedback truth across changing context | Actual cancellation, hint-state, command-target, invalid-action, spectator and automation-override evidence | Verify fact, audience, authority and lifetime separately; do not infer behavior from static menus or audio quality from articles |\n'
if gap not in gaps:gaps=gaps.replace('\nThree community reports','\n'+gap+'\nThree community reports')
(D/'GAPS.md').write_text(gaps,encoding='utf-8')
def words(t):
 t=re.sub(r'^---\n.*?\n---\n','',t,flags=re.S);t=re.sub(r'\[([^\]]+)\]\([^\)]+\)',r'\1',t);t=re.sub(r'^Related:.*$','',t,flags=re.M)
 return len(re.findall(r"\b[\w]+(?:[’'\-][\w]+)*\b",t))
for e in entries:
 p=D/e['file'];e.update(words=words(p.read_text(encoding='utf-8')),sha256=hashfile(p),summary=summaries.get(e['id'],next((x['summary'] for x in base['studies'] if x['id']==e['id']),'')))
media=[
('AgeIV-Console-UI-Official.webp','S68','https://cdn.ageofempires.com/aoe/wp-content/uploads/2025/10/UI_Console_Players_AgeIV_PS5-1080x608.webp','official controller interface still','one still directly viewed at 1080x608; no control operation or gameplay inspected'),
('AgeIV-Villager-Priority-Official.webp','S68','https://cdn.ageofempires.com/aoe/wp-content/uploads/2025/10/VPS-1080x608.webp','official policy configuration still','one still directly viewed at 1080x608; no allocation algorithm or worker behavior verified'),
('God-of-War-Caption-Options-Official.jpg','S65','https://live.staticflickr.com/65535/52080600448_a763ceddf6_h.jpg','officially embedded caption settings still','one still directly viewed; no settings operated, audio heard or footage played'),
]
write(R/'session008-reference-records.json',media)
refs=list(base['reference_media'])
for name,sid,url,kind,inspection in media:
 p=R/'References'/name
 refs.append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashfile(p),storage_origin='retained-local-reference',added_session='session008'))
errors=[];link_count=0
for p in sorted(D.glob('*.md')):
 t=p.read_text(encoding='utf-8')
 for key in ('title:','date:','tags:','Related:'):
  if key not in t:errors.append(f'{p.name}: missing {key}')
 for label,target in re.findall(r'\[([^\]]+)\]\(([^\)]+)\)',t):
  if re.match(r'^[a-z]+:',target):continue
  target=target.split('#')[0]
  if not target:continue
  link_count+=1
  if not (p.parent/unquote(target)).resolve().exists():errors.append(f'{p.name}: broken {target}')
 if p.name!='INDEX.md' and quote(p.name) not in index:errors.append(f'{p.name}: not indexed')
for e in entries:
 if e['words']<500:errors.append(f"study{e['id']} below500words")
 if any(sid not in {s['id'] for s in ledger['read_sources']} for sid in e['source_ids']):errors.append('unknown source')
elapsed=round((datetime.fromisoformat(now)-datetime.fromisoformat(start)).total_seconds()/60,2)
session=dict(session_id='session008',session_start_utc=start,session_end_utc=now,session_elapsed_minutes=elapsed,added_study_ids=list(range(63,71)),added_study_words=sum(e['words'] for e in entries if e['id']>=63),new_to_track_primary_source_ids=[f'S{i}' for i in range(64,71)],new_primary_source_ids=[f'S{i}' for i in range(64,71)],reread_prior_vault_source_ids=[],source_novelty_limit='Seven newly entered primary sources in this track; global novelty not assumed. Exact source URL comparison recorded separately.',new_community_source_ids=[],new_distinct_article_pages_read=7,new_presentations_text_read=0,new_still_images_viewed=3,new_sampled_frames_viewed=0,new_primary_presentations_downloaded=0,new_primary_presentation_containers_retained=0,claude_evaluation_runs=0,new_reference_bytes_retained=sum(x['bytes'] for x in refs if x.get('added_session')=='session008'),footage_viewed=0,continuous_footage_viewed=0,audio_reviewed=0,runtime_tested=0,validation_errors=errors,concrete_outputs=['Eight studies63–70 on feedback truth, hint expiry, exertion, controller intent, invalid actions, spectators and delegated policy','Seven primary article entries with exact source scopes','Three meaningful official UI stills directly inspected','Eight proposed unattempted review tasks; no new synthetic test or model/player trial','Own source ledger, routing, gaps, hashes and links updated'],time_accounting='Observed child start13:01:40UTC. Rootstart12:59:29 is not child work. Parent must not add parallel helper time.')
session['new_primary_source_ids']=[sid for sid in session['new_primary_source_ids'] if sid!='S65']
session['reread_prior_vault_source_ids']=['S65']
session['source_novelty_limit']='Seven new entries to this track; S65 is a known prior-vault anchor reread with a newly inspected image. Six other exact URLs were absent from 99 files in four prior owned collections; this is not an exhaustive global novelty claim.'
write(R/'session008-audit.json',session)
m=dict(base);m.update(session_start_utc=start,session_end_utc=now,updated_utc=now,session_elapsed_minutes=elapsed,session_id='session008',study_count=len(entries),study_words=sum(e['words'] for e in entries),markdown_count=len(list(D.glob('*.md'))),source_bodies_or_focused_presentations_read=70,community_sources_read=3,discovery_only_sources=8,media_viewed=27,still_images_viewed=26,sampled_frames_viewed=1,studies=entries,reference_media=refs,sessions=base['sessions']+[session])
m['support_files']=[dict(file=p.name,words=words(p.read_text(encoding='utf-8')),sha256=hashfile(p)) for p in sorted(D.glob('*.md')) if not p.name[:2].isdigit()]
m['child_active_minutes_across_sessions']=round(sum(s['session_elapsed_minutes'] for s in m['sessions']),2)
m['media_count_definition']='Twenty-six directly inspected official still images plus one sampled GIF frame. PDF/GIF containers are not extra visual reviews. No continuous footage or audio reviewed.'
write(D/'manifest.json',m)
write(R/'media-validation.json',dict(updated_utc=now,files=refs,all_present=all((D/x['file']).exists() for x in refs),notes='Three new official UI stills viewed. Historical container and sampled-frame distinctions preserved; no motion or listening.'))
validation=dict(updated_utc=now,study_count=len(entries),study_words=m['study_words'],min_study_words=min(e['words'] for e in entries),max_study_words=max(e['words'] for e in entries),markdown_count=m['markdown_count'],local_links_checked=link_count,errors=errors,pass_all=not errors,checks=['title/date/tags/Related','local target existence','index reachability','source IDs','SHA256','body word counts'])
write(D/'validation.json',validation)
print(json.dumps(validation,indent=2));print('New word counts:',[(e['id'],e['words']) for e in entries if e['id']>=63])
