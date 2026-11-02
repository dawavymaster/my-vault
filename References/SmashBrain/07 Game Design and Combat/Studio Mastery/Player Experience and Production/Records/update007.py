from pathlib import Path
import json,re
R=Path(__file__).resolve().parent;D=R.parent
p=R/'finalize.py';t=p.read_text(encoding='utf-8')
(R/'finalize-session006-snapshot.py').write_text(t,encoding='utf-8')
t=t.replace("START='2026-10-25T12:03:25+00:00'","START='2026-10-25T12:31:21+00:00'").replace("SESSION_ID='session006'","SESSION_ID='session007'")
sources=[
 ('S58','Joe Lansford and Brian Yam Riot — Controlled Ruptures Making Fracture','2021-10-07','https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/','Full main article body read. Two official images directly inspected: early layout and side-section concept. The latter is not the separately discussed dollhouse image. No gameplay, rotation timings or map collision tested.','primary-studio-article-and-two-images-reviewed'),
 ('S59','Joe Simas Riot — Deep Dive Into Icebox 4.04 Changes','2022-03-02','https://playvalorant.com/en-us/news/game-updates/deep-dive-into-icebox-4-04-changes/','Full main article body read. Two official approach stills directly inspected; different viewpoints, not a verified matched before/after pair. No gameplay, distances, collision or utility behavior tested.','primary-studio-article-and-two-stills-reviewed'),
 ('S60','Mikael Hedberg Frictional — Writer','2014-03-07; page also displays 2023-10-10','https://frictionalgames.com/2014-03-mikael-hedberg-writer/','Main autobiographical and production body read, focused on What do I do and functional narrative dependencies. Illustrations, performances and linked media not reviewed. Historical workflow testimony.','primary-practitioner-production-account-text-read'),
 ('S61','Ana Barbuta Guerrilla — Horizon Zero Dawn An Open World QA Case Study','2018-03-23','https://www.guerrilla-games.com/read/horizon-zero-dawn-an-open-world-qa-case-study','Official abstract and all extracted text of the 40-slide linked presentation read; selected speaker notes for slides 21,22,27,28,32–37 read. One embedded charter screenshot directly inspected. An extracted Decima logo was seen but excluded from substantive image totals. Embedded videos not viewed. The 661093284-byte original PPTX was discarded after small text/image evidence extracts and its receipt were retained; no unreviewed bulk counted as footage.','primary-presentation-text-focused-notes-and-one-embedded-still-reviewed'),
 ('S62','Thomas Grip — Planning The Core Reason Why Gameplay Feels Good','2017-05-17; page date verification limited to fetched publication metadata','https://frictionalgames.com/2017-05-planning-the-core-reason-why-gameplay-feels-good/','Focused game-design retrospective section read, including Amnesia/SOMA comparison and interconnected puzzles. Earlier planning discussion also accessed; evolutionary and psychological assertions were not independently checked and are not adopted as scientific findings. Embedded images and media not reviewed.','primary-developer-essay-focused-text-read'),
]
# Exact day is not needed when page metadata was not independently checked.
sources[-1]=tuple('2017-05; exact day not independently verified' if i==2 else v for i,v in enumerate(sources[-1]))
t=t.replace('\n]\nblocked=[','\n'+''.join(repr(s)+',\n' for s in sources)+']\nblocked=[',1)
summaries={55:'Review multi-front pressure through detection, commitment, retreat and re-entry without rewriting approved movement.',56:'Preserve regional identity across player-height views, reverse approaches and reduced color information.',57:'Sequence newly exposed and continuing angle checks rather than counting decorative geometry.',58:'Evaluate ability influence, visible boundaries and environmental openings as one location-specific contract.',59:'Connect required action clues to world meaning and maintain knowledge dependencies when routes change.',60:'Interpret spatial coverage by revision, opportunity and state rather than path density alone.',61:'Turn encounter uncertainty into a bounded exploratory charter with scoped results and an owned follow-up.',62:'Make exploration support coherent plan revision instead of assuming compulsory room clearing is engaging.'}
needle="54:'Make commitment, completion, optional continuation and departure understandable without pressure.',"
t=t.replace(needle,needle+'\n'+''.join(f'{k}:{v!r},\n' for k,v in summaries.items()))
t=t.replace('(13,16,21,23,26,32,33,36,38,39,40,42,43,47,53):','(13,16,21,23,26,32,33,36,38,39,40,42,43,47,53,55,56,57,61):')
t=t.replace("e['id'] in (36,38,42) else 1","e['id'] in (36,38,42,57) else 1")
needle="    if e['id']==26:"
new="""    if e['id'] in (55,56,57,61):
        e['evidence']='primary production text read and directly inspected official static image evidence; original experiment proposed; no motion or runtime test'
        e['still_images_viewed']=2 if e['id']==57 else 1
        t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-official-static-image-review-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
"""
t=t.replace(needle,new+needle,1)
t=t.replace('fifty-four original applied studies across six active research sessions','sixty-two original applied studies across seven active research sessions').replace('eighteen directly inspected official still images','twenty-three directly inspected official still images')
t=t.replace('- **Claude needs a fair capability check:**','- **Map pressure or exploration is unclear:** use 55 for regrouping, 56 for regional identity, 57 for angle-check sequences, 58 for ability/environment compatibility, 59 for action clues and 62 for revisable plans.\n- **Spatial testing looks complete too early:** use 60 for opportunity/state coverage and 61 for bounded exploratory charters.\n- **Claude needs a fair capability check:**')
a=t.index('Fifty-seven primary source entries');b=t.index('\n\nRelated: [Source ledger]',a)
t=t[:a]+'''Sixty-two primary source entries have relevant body text or presentation sections read. Session 007 adds five primary entries covering four studio/developer articles plus a Guerrilla presentation account and its linked deck. Five meaningful official static images were inspected this session, bringing the track to twenty-three stills plus one GIF frame. Three community reports remain unverified. Seven failed candidates remain discovery-only. No continuous footage, audio, live player session or runtime implementation was reviewed. The large Guerrilla presentation container included unreviewed video; it was discarded after retaining small evidence extracts and a download receipt. Eight proposed review tasks are unattempted. Four new local synthetic coverage checks passed, but they test invented data interpretation rather than Roblox, players or Claude.''' +t[b:]
t=t.replace('No player or model evaluation ran.\\n\\n## Evidence','The [session 007 environment evidence lab](SESSION007_ENVIRONMENT_EVIDENCE_LAB.md) adds eight proposed review tasks and four executed local synthetic coverage checks. No player or model evaluation ran.\\n\\n## Evidence')
t=t.replace("2 if sid in ('S36','S38','S41') else 1 if sid in ('S11','S14','S21','S22','S25','S32','S33','S39','S40','S42','S49','S55')","2 if sid in ('S36','S38','S41','S58','S59') else 1 if sid in ('S11','S14','S21','S22','S25','S32','S33','S39','S40','S42','S49','S55','S61')")
t=t.replace('| 2 | Environment review capability |','| 2 | Spatial coverage and clue dependencies | Versioned location/state/opportunity records, real player views, and route-change information dependencies | Distinguish missing exposure from absence of defects; test the next inference or commitment rather than path density |\n| 2 | Environment review capability |')
t=t.replace("'SESSION006_GENRE_LAB.md')","'SESSION006_GENRE_LAB.md','SESSION007_ENVIRONMENT_EVIDENCE_LAB.md')")
t=t.replace("manifest['still_images_viewed']=18","manifest['still_images_viewed']=23").replace("manifest['media_viewed']=19","manifest['media_viewed']=24")
t=t.replace("added_session=SESSION_ID))\nprevious=","added_session='session006'))\nprevious=",1)
media=[
 ('Fracture-Iteration-Official.jpg','S58','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/eb94525c307196cd4a0ade6f85f9e57ce90a9b62-1920x1040.jpg','early map layout still','one still viewed at 1920x1040; no travel, collision or combat timing inferred'),
 ('Fracture-Section-Official.jpg','S58','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/756d05113c443bd9a95b8eba2e909a859789f5ef-1920x866.jpg','official side-section concept','one still viewed at 1920x866; distinct from the article dollhouse image'),
 ('Icebox-Green-A-Official.jpg','S59','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/e4137ec1aa1ddf8813058a6cce9a27504c7b9ea6-2560x1400.jpg','official historical approach still','2560x1400 original viewed at 2048x1120; not a matched before/after comparison'),
 ('Icebox-Green-B-Official.jpg','S59','https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/b47439a6fc27eafad3eed2c7d94c7d3f002ebd01-2560x1400.jpg','official historical approach still','2560x1400 original viewed at 2048x1120; different viewpoint from A'),
 ('Guerrilla-Session-Charter-Embedded.png','S61','https://www.guerrilla-games.com/media/News/Files/GDC_2018_Ana_Barbuta_Testing_Horizon_Zero_Dawn_V5.pptx','embedded static charter screenshot','extracted image54.png from slide21 relationship and viewed at1486x1139; not a rendered slide or live tracker'),
]
(R/'session007-reference-records.json').write_text(json.dumps(media,indent=2),encoding='utf-8')
block="""for name,sid,url,kind,inspection in json.loads((R/'session007-reference-records.json').read_text(encoding='utf-8')):
    p=R/'References'/name
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session=SESSION_ID))
"""
t=t.replace('previous=[',block+'previous=[',1)
t=t.replace("('session001','session002','session003','session004','session005')]","('session001','session002','session003','session004','session005','session006')]")
a=t.index('session=dict(session_id=SESSION_ID');b=t.index("\n(R/f'{SESSION_ID}-audit.json')",a)
t=t[:a]+"""session=dict(session_id=SESSION_ID,session_start_utc=START,session_end_utc=NOW,session_elapsed_minutes=manifest['session_elapsed_minutes'],added_study_ids=[e['id'] for e in entries if e['id']>=55],added_study_words=sum(e['words'] for e in entries if e['id']>=55),new_to_track_primary_source_ids=[f'S{i:02d}' for i in range(58,63)],new_primary_source_ids=[f'S{i:02d}' for i in range(58,63)],reread_prior_vault_source_ids=[],source_novelty_limit='Five new entries to this track; no exhaustive global novelty claim. Guerrilla landing page and linked deck form one evidence entry.',new_community_source_ids=[],new_distinct_article_pages_read=5,new_presentations_text_read=1,new_still_images_viewed=5,new_sampled_frames_viewed=0,new_primary_presentations_downloaded=1,new_primary_presentation_containers_retained=0,claude_evaluation_runs=0,new_reference_bytes_retained=sum(x['bytes'] for x in manifest['reference_media'] if x.get('added_session')==SESSION_ID),footage_viewed=0,continuous_footage_viewed=0,audio_reviewed=0,runtime_tested=0,validation_errors=errors,concrete_outputs=['Eight studies 55–62 on multi-front pressure, regional identity, angle sequencing, ability/environment contracts, action clues, spatial coverage, exploratory QA and plan revision','Five new primary source entries; full relevant article bodies or focused presentation text and notes read','Five meaningful official static images inspected, no motion or audio','Eight proposed review tasks and four executed local synthetic spatial-interpretation checks','Own routing, sources, gaps, hashes and local-link checks refreshed'],time_accounting='Actual child start observed at12:31:21UTC; root start12:29:29 not counted as child work. Parent must not add concurrent helper time.')"""+t[b:]
t=t.replace('eighteen still images (including three rendered PDF pages)','twenty-three still images (including three rendered PDF pages and one extracted presentation image)')
p.write_text(t,encoding='utf-8')
# Correct a discovery filename after actually viewing the image.
old=R/'References/Fracture-Dollhouse-Official.jpg';new=R/'References/Fracture-Section-Official.jpg'
if old.exists():old.rename(new)
for f in [D/next(json.loads(q.read_text(encoding='utf-8'))['file'] for q in [R/'56.json'])]:
 s=f.read_text(encoding='utf-8').replace('Fracture-Dollhouse-Official.jpg','Fracture-Section-Official.jpg')
 s=s.replace(' The retained filename says Dollhouse, but the visible image is a side-section concept; it is not being treated as the separately mentioned dollhouse illustration.',' This is a side-section concept, not the separately mentioned dollhouse illustration.')
 f.write_text(s,encoding='utf-8')
logo=R/'References/Guerrilla-Tools-Embedded.png'
if logo.exists():logo.unlink() # Discovered to be only a Decima logo, excluded from substantive study.
(R/'session007-new-sources.json').write_text(json.dumps(sources,indent=2),encoding='utf-8')
q=R/'quality_audit.py';s=q.read_text(encoding='utf-8').replace('Eighteen official stills inspected','Twenty-three official stills inspected').replace('four event-ledger cases executed','four event-ledger cases and four spatial-interpretation cases executed');q.write_text(s,encoding='utf-8')
