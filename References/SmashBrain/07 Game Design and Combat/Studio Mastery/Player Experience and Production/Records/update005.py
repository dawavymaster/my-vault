from pathlib import Path
R=Path(__file__).resolve().parent
p=R/'finalize.py';s=p.read_text(encoding='utf-8')
s=s.replace("START='2026-10-25T11:00:26+00:00'","START='2026-10-25T11:31:29+00:00'").replace("SESSION_ID='session004'","SESSION_ID='session005'")
sources="""('S39','StrangePan and Lou Wube — Friday Facts 412','2024-05-24','https://www.factorio.com/blog/post/fff-412','Full main body read, including undo scope and latency-related one-time effects. One official undo tooltip still inspected; embedded demonstrations not played or heard.','primary-production-text-and-one-ui-still-reviewed'),
('S40','kovarex and Klonan Wube — Friday Facts 400','2024-03-01','https://www.factorio.com/blog/post/fff-400','Full main body read on search, pins and alert overview. One official alert-overview still inspected; embedded video not viewed and interface not operated.','primary-production-text-and-one-ui-still-reviewed'),
('S41','Jakob Schmid — COCOON Game Audio Playthrough','2023-11-23','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','Web fetch timed out; direct presenter-hosted download succeeded. All extracted text of 24 slides read; pages 12 and 22 rendered and inspected. No linked demo, talk or audio listened to; no synthesis system tested.','primary-presentation-text-and-two-slides-reviewed'),
('S42','Obsidian Entertainment — Pentiment Features and Accessibility','undated official page accessed 2026-10-25','https://pentiment.obsidian.net/','Relevant main feature/accessibility body read, including platform narration caveat. Official Easy Read Fonts settings still inspected. No settings operated, narration heard or platform implementation tested.','official-feature-text-and-one-ui-still-reviewed'),
('S43','Matthew Davis Subset Games — Into the Breach Design Postmortem','2019','https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf','Direct PDF download returned 403; web extraction exposed the 49-page deck text, which was read with focus on combat and UI constraints. Screenshot request did not deliver visible pixels for analysis. No slide image, talk or gameplay reviewed; no local PDF retained.','primary-presentation-text-read-only'),
('S44','Ella van Dyck — Unpacking Foley Portfolio Account','undated portfolio accessed 2026-10-25','https://ellavandyck.com/portfolio/unpacking/','Full project account body read. First-person description of Foley recording and editing; linked trailers and audio not played.','primary-practitioner-account-text-read'),
('S45','Emily Hummel Witch Beam — Unpacking Sound and Design','2022-07-28','https://witchbeam.com.au/2022/07/28/taking-a-deep-dive-into-unpackings-sound-design/','Full main studio post read. Linked YouTube, TikTok, podcast and demonstrations remain metadata discovery only; no audio or footage reviewed.','primary-studio-post-text-read'),
('S46','Justin Ma interview — Road to the IGF Into the Breach','2018-02-23','https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-','Main developer interview questions and answers read through closing response. Direct developer testimony hosted by an outlet; not treated as measured player outcomes. Images and footage not reviewed.','primary-developer-interview-text-read'),
('C02','r/factorio — Enlarged UI clips production information','displayed three months ago on 2026-10-25; exact timestamp not verified','https://www.reddit.com/r/factorio/comments/1unr0bc/using_ui_at_175_cuts_off_building_production/','Original post and selected visible replies read. Unverified self-reported impairment, clipping and suggested fixes; image, client, version and fixes not independently inspected. Used only as a concrete investigation scenario.','community-report-and-selected-comments-read-unverified'),
"""
s=s.replace(']\nblocked=[',sources+']\nblocked=[',1)
s=s.replace("]\nentries=[", "dict(id='B06',title='Jeff van Dyck Audiokinetic Unpacking Foley article',url='https://www.audiokinetic.com/en/blog/unpacking-the-fun-behind-the-foley/',status='metadata-discovery-only',failure='Body returned 403; no substantive claims drawn from it. Separate practitioner and studio accounts are S44/S45.'),\n]\nentries=[",1)
summaries="""39:'Specify reversal scope, side effects, previews and changed-context conflicts before adding undo.',
40:'Separate incident state, notification, acknowledgement and resolution while preserving actionable context.',
41:'Distinguish duplicate acceptance, duplicate presentation and overlapping ownership before smoothing feedback.',
42:'Give puzzle cues stable meanings and preserve thinking time; separate listening needs from synthesis ambition.',
43:'Separate literal text, speaker identity and expressive treatment across reading alternatives.',
44:'State forecast assumptions and distinguish intent, conditional consequence and committed outcome.',
45:'Build tactile Foley families around meaningful object, action and surface distinctions with bounded variation.',
46:'Review combined access settings through complete actions, application, cancellation and restoration.',
"""
s=s.replace("}\n\nfor e in entries:",summaries+"}\n\nfor e in entries:",1)
s=s.replace('(13,16,21,23,26,32,33,36,38)', '(13,16,21,23,26,32,33,36,38,39,40,42,43)')
s=s.replace("2 if e['id'] in (36,38) else 1","2 if e['id'] in (36,38,42) else 1")
needle="    if e['id']==34:\n"
extra="""    if e['id']==42:
        e['evidence']='all primary slide text read and two rendered presentation pages inspected; no audio or playback reviewed'
        t=t.replace('evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment','evidence: primary-text-and-two-rendered-slide-stills-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    if e['id']==46:
        e['community_source_read']=True
        e['community_evidence_status']='unverified clipping report and suggested fixes; no client, image, version or fix inspected'
        e['evidence']='official feature text and unverified community report read; original combined-settings review proposed'
        t=t.replace('evidence: primary-text-study-and-original-proposed-experiment','evidence: official-text-and-unverified-community-report-with-original-exercise')
        (R/f"{e['id']:02d}.json").write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
"""
s=s.replace(needle,extra+needle,1)
s=s.replace('thirty-eight original applied studies across four','forty-six original applied studies across five').replace('eleven directly inspected','sixteen directly inspected').replace('One community report is explicitly unverified and used only to frame a diagnostic question.','Two community reports are explicitly unverified and used only to frame investigation questions.')
old='Thirty-eight primary sources have relevant body text or presentation sections read.'
start=s.index(old);end=s.index('See the source ledger for exact scopes.',start)+len('See the source ledger for exact scopes.')
s=s[:start]+'''Forty-six primary sources have relevant body text or presentation sections read. Session 005 adds eight primary entries and one unverified community report. The earlier Tsushima anchor was deliberately reread; counts describe source entries in this track, not globally novel discoveries. Sixteen official stills and one GIF frame were inspected, including an existing vault image reused without duplicating storage. Two Reddit reports and selected replies were read as unverified community evidence; no causal finding is adopted. Six additional candidates remain discovery-only after failed fetches. No continuous footage, audio, live player session or runtime implementation was reviewed. The executed exercises are local synthetic arithmetic, graph and event-ledger checks, not game or Claude evaluations. See the source ledger for exact scopes.'''+s[end:]
s=s.replace('adds five evidence-sensitive review tasks','adds six evidence-sensitive review tasks')
s=s.replace('No player or model evaluation ran.\\n\\n## Evidence and next work', 'The [session 005 feedback lab](SESSION005_FEEDBACK_LAB.md) adds six proposed tasks and four executed synthetic event-ledger cases. No player or model evaluation ran.\\n\\n## Evidence and next work')
s=s.replace('- **Claude needs a fair capability check:**','- **Management feedback loses context:** use 39 for reversible actions and 40 for incident meaning.\n- **Feedback looks twitchy or sounds doubled:** use 41 to distinguish event and ownership causes before altering animation.\n- **A quieter genre needs precise polish:** use 42 for thinking-time music, 44 for tactical forecasts and 45 for tactile Foley.\n- **Readable information disappears under settings:** use 43 for meaning and 46 for combined-state review.\n- **Claude needs a fair capability check:**')
s=s.replace("sid in ('S36','S38')", "sid in ('S36','S38','S41')")
s=s.replace("('S11','S14','S21','S22','S25','S32','S33')", "('S11','S14','S21','S22','S25','S32','S33','S39','S40','S42')")
s=s.replace("'SESSION004_ENVIRONMENT_LAB.md')", "'SESSION004_ENVIRONMENT_LAB.md','SESSION005_FEEDBACK_LAB.md')")
s=s.replace("manifest['still_images_viewed']=11", "manifest['still_images_viewed']=16").replace("manifest['media_viewed']=12", "manifest['media_viewed']=17")
s=s.replace("added_session=SESSION_ID))", "added_session='session004'))")
marker="previous=[json.loads"
media="""for name,sid,url,kind,inspection in [
('Factorio-Undo-Tooltip.png','S39','https://cdn.factorio.com/assets/blog-sync/fff-412-undo-tooltip.png','official UI still','directly inspected; no interaction or motion reviewed'),
('Factorio-Alert-Overview.png','S40','https://cdn.factorio.com/assets/blog-sync/fff-400-alerts-gui.png','official UI still','directly inspected; no interaction or motion reviewed'),
('Pentiment-Easy-Fonts.jpg','S42','https://media.obsidian.net/images/pentiment/v1/menus/easy-fonts.jpg','official settings still','directly inspected; no configuration operated or narration heard'),
('Cocoon-Game-Audio-Playthrough.pdf','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','primary presenter PDF','24-page text extracted and read; only pages 12 and 22 visually inspected as local renders; no audio or demo playback'),
('Cocoon-Slide-12.png','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','local PDF page rendering','page 12 viewed at 1080x608; authoring graph and instrument interface, no audio judged'),
('Cocoon-Slide-22.png','S41','https://www.schmid.dk/talks/2023-11-23-gap/schmid-game_audio_playthrough-cocoon-2023.pdf','local PDF page rendering','page 22 viewed at 1080x608; paired gameplay stills only, no temporal or audio inference'),
]:
    p=R/'References'/name
    manifest['reference_media'].append(dict(file=p.relative_to(D).as_posix(),source_id=sid,source_url=url,kind=kind,inspection=inspection,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),storage_origin='retained-local-reference',added_session=SESSION_ID))
"""
s=s.replace(marker,media+marker,1)
s=s.replace("for sid in ('session001','session002','session003')]","for sid in ('session001','session002','session003','session004')]")
start=s.index('session=dict(session_id=SESSION_ID');end=s.index("\n(R/f'{SESSION_ID}-audit.json')",start)
s=s[:start]+"""session=dict(session_id=SESSION_ID,session_start_utc=START,session_end_utc=NOW,session_elapsed_minutes=manifest['session_elapsed_minutes'],added_study_ids=[e['id'] for e in entries if e['id']>=39],added_study_words=sum(e['words'] for e in entries if e['id']>=39),new_to_track_primary_source_ids=[f'S{i:02d}' for i in range(39,47)],new_primary_source_ids=[f'S{i:02d}' for i in range(39,47)],reread_prior_vault_source_ids=[],source_novelty_limit='New to this track; focused exact-URL searches in two prior research collections found no matches. Not an exhaustive whole-vault novelty claim.',new_community_source_ids=['C02'],new_still_images_viewed=5,new_sampled_frames_viewed=0,new_primary_pdfs_downloaded=1,local_synthetic_event_cases_checked=4,known_bad_comparator_exposed=True,claude_evaluation_runs=0,new_reference_bytes_retained=sum(x['bytes'] for x in manifest['reference_media'] if x.get('added_session')==SESSION_ID),footage_viewed=0,continuous_footage_viewed=0,audio_reviewed=0,runtime_tested=0,validation_errors=errors,concrete_outputs=['Eight studies 39–46 on reversible actions, alerts, duplicate feedback, puzzle music, expressive text, tactical forecasts, tactile Foley and combined settings','Eight primary source entries and one explicitly unverified community report','Three official UI stills and two rendered presentation slides inspected; no audio or continuous footage','Six proposed feedback review tasks plus four executed synthetic event cases and one bad comparator','Own routing, source ledger, gaps, hashes and local-link checks refreshed'],time_accounting='Actual child active interval; parent must not add concurrent helper time to campaign duration.')"""+s[end:]
s=s.replace('counts eleven still images','counts sixteen still images')
s=s.replace('PDF metadata verified as 80 pages.','PDF metadata verified as 80 pages for Bungie and 24 pages for COCOON.')
s=s.replace('| 2 | Environment review capability |','| 2 | Reversal and incident semantics | Actual before/after/reversed states and concurrent issue updates | Verify scope, acknowledgement and resolution without assuming screenshots prove behavior |\n| 2 | Puzzle and tactile audio | Actual listened cue families in repeated interactions and thinking pauses | Separate acknowledgement, progress, completion and material identity; log listening context |\n| 2 | Combined settings and tactical forecasts | Delivered interaction sequences and explicit information contracts | Check restoration, focus, current assumptions and truthful preview updates |\n| 2 | Environment review capability |')
s=s.replace('One community thread supplied a concrete drop-off report and competing suggestions, without verified telemetry or causal evidence.','Two community threads supplied concrete drop-off and enlarged-UI clipping reports with suggestions, without independently verified telemetry, client state, fixes or causal evidence.')
p.write_text(s,encoding='utf-8')
p=R/'quality_audit.py';s=p.read_text(encoding='utf-8').replace('(13,16,21,23,26,36)', '(13,16,21,23,26,36,42)')
s=s.replace('Eleven official stills inspected','Sixteen official stills inspected')
s=s.replace('One Reddit report read; game, telemetry and proposed cause remain unverified','Two Reddit reports read; game, telemetry, settings fixes and proposed causes remain unverified')
s=s.replace('Three local synthetic arithmetic cases and three graph cases executed','Three local synthetic arithmetic cases, three graph cases and four event-ledger cases executed')
p.write_text(s,encoding='utf-8')
