from pathlib import Path
import json,re
from urllib.parse import quote
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
p=next(L.glob('57 *.md'));t=p.read_text(encoding='utf-8');plan=json.loads((R/'session006-note-plan.json').read_text(encoding='utf-8'))
if not any(n['n']==57 for n in plan):plan.append(dict(n=57,title=p.stem[3:],body=re.split(r'^## Sources and local evidence$',re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S),flags=re.M)[0],sources=['S48'],peers=[1,14,25,51,52],sheets=[]))
(R/'session006-note-plan.json').write_text(json.dumps(plan,indent=2),encoding='utf-8')
p=L/'INDEX.md';t=p.read_text(encoding='utf-8');t=t.replace('Seven studies add Netflix','Eight studies add Netflix')
link=f'- [A fight earns its duration through changing character decisions]({quote("57 A fight earns its duration through changing character decisions.md")})\n'
if link not in t:t+=link
p.write_text(t,encoding='utf-8')
base=(R/'session005_finalize.py').read_text(encoding='utf-8').replace('session005','session006').replace('session004-manifest-snapshot','session005-manifest-snapshot').replace("session='005'","session='006'").replace("=='005'","=='006'")
base=re.sub(r'# Connect only these new studies.*?(?=samples=json.loads)', '',base,flags=re.S)
base=base.replace("v['source_type']='Creator preproduction reel' if v['id']=='jRwfcPj_-qs' else 'Official finished gameplay guide or cinematic teaser'", "v['source_type']='Official production featurette with live reference, boards and finished excerpts' if v['id']=='EjTIWhJ7gEE' else 'Official finished gameplay/cinematic reveal trailer'")
evidence='''---
title: "Session 006 filmed reference and contact-assumption evidence"
date: 2026-10-25
tags: [smash-universe, cinematics, research-evidence]
---

# Session 006 filmed reference and contact-assumption evidence

Eight studies add a layered stunt-to-animation comparison, restrained character direction, movement-reference selection, early rig-demand tests, a social character entrance, graphic strike hierarchy, rigid-leg contact assumptions and meaningful dramatic duration. Cutscene direction remains the dominant subject. Historical studio testimony, inspected images, original proposed authoring procedures and executed mathematical experiments are separate evidence classes.

Two new video-only references were collected: Netflix's Blue Eye Samurai Making of a Warrior featurette and Arc System Works America's Slayer announcement trailer. All nine generated contact sheets were visually inspected. The featurette contains live performers, drawings, work-in-progress layout and finished excerpts; these must not all be labeled finished animation. No continuous playback or source audio was reviewed. The selected stills do not provide a complete choreography reconstruction or measured attack timings.

## Evidence records

- [Study assignments and drafting records](Records/session006-note-plan.json)
- [Primary sources and unavailable pages](Records/session006-sources.json)
- [Video provenance, streams, bytes and hashes](Records/session006-media-receipt.json)
- [Prior discovery and binary duplicate audit](Records/session006-dedup.json)
- [Exact sample times, image hashes and sheets](Records/session006-video-samples.json)
- [Claim review and specific follow-up tasks](Records/session006-evidence-review.json)
- [Rigid-box support cases](Records/session006-support-lab.json)
- [Contact-selector angle sweep](Records/session006-contact-switch-lab.json)
- [Independent metadata, media and experiment audit](Records/session006-independent-audit.json)
- [Actual work interval and final totals](Records/session006-receipt.json)

## What the isolated experiments establish

The first static proxy uses a rigid box at five angles and compares two contact assumptions. Pinning the underside center allows a corner to penetrate the floor at the nonzero tested angles. Translating the lowest corner to ground removes that penetration but creates edge contact. The second experiment sweeps sixty-one angles and demonstrates that selecting a different lowest corner while forcing it to a fixed world point can create a sudden required root translation. A separate horizontal-center comparison avoids that selector discontinuity but permits contact migration.

These results are analytical geometry, not a live R6 rig, mass/balance simulation, authored animation, Motor6D test or Eclipse export. The diagrams were visually inspected. The actual game was not read or modified for these experiments, so the mechanism is not asserted as the cause of its current footwork. Study56 explains what an implementation investigation would need to verify.

## Important access and source limits

The separate Netflix Behind the Animation video format returned HTTP403; no saved video or visual claims come from that unavailable source. A Guilty Gear character page also returned403, and a distributor page timed out. The study instead uses the inspected official trailer and keeps its historical nature explicit. The Kung Fu Panda 2 interview was read as primary participant testimony; no Shen footage was watched in this session.

All new video IDs were checked against vault Markdown/JSON before download. The final audit also checks old common-extension videos of the same byte size before hashing any candidates. Differently encoded copies are not ruled out by binary equality. No raw asset packs, forced upscaling, installations or live-game changes occurred.

## Next authoring questions

Can a real approved R6 kick name and maintain its support state through interpolation? Can a two-actor scene preserve the same event across rehearsal, board, rough rig and final camera? Does restrained acting contain an actual attention decision? Does a proposed coat or accessory have a demonstrated action requirement? Does a graphic accent improve the contact's readability instead of hiding it? These require actual authored exports and, where relevant, listening and runtime checks; the current records do not imply those tests passed.

Related:

- [Lane index](INDEX.md)
- [Layered reference comparison](50%20Blue%20Eye%20Samurai%20aligns%20filmed%20action%20boards%20and%20final%20shots.md)
- [Character movement vocabulary](52%20Lord%20Shen%20borrows%20coordination%20instead%20of%20a%20generic%20attack%20list.md)
- [Rigid-leg contact assumptions](56%20A%20rigid%20leg%20needs%20an%20explicit%20ground%20contact%20assumption.md)
- [Meaningful fight duration](57%20A%20fight%20earns%20its%20duration%20through%20changing%20character%20decisions.md)
'''
base=re.sub(r"evidence='''.*?'''",lambda m:"evidence="+repr(evidence),base,flags=re.S)
base=base.replace("(L/'Session 005 evidence.md')","(L/'Session 006 evidence.md')")
review=dict(scope='Manual claim and evidence-class review; proposed cinematic acceptance not run',claims=[dict(study=50,check='Featurette visibly pairs live action with rendered imagery and boards with renders.',limit='No all-frame synchronization or complete choreography claim.',next='Map one continuous reference event to an actual rough R6 export.'),dict(study=51,check='Character-restraint direction comes from the publisher article; image claims remain at named samples.',limit='No inference that all fighters should be restrained or no new rig for female heroes.',next='Compare patient and impulsive responses to the same visible cue.'),dict(study=52,check='Choreographer identifies movement-reference combination.',limit='No Shen footage or invented canonical move list.',next='Develop approach/response/exit using one character-specific movement sentence.'),dict(study=53,check='Interview supports early action tests to expose rig requirements.',limit='No claim that Shen rig features are available in R6.',next='Demonstrate three accessory extremes and one rough interval before polishing.'),dict(study=54,check='Trailer samples establish social tableau and composed close presentation.',limit='No continuous transformation or audio account.',next='Show one relationship and connect it to the first motivated action.'),dict(study=55,check='Wide action, bright accents and close presentation are visibly distinct.',limit='No source hitstop, shader, hitbox or damage values inferred.',next='Compare body-only, primary-accent and full effect exports.'),dict(study=56,check='Static geometric assertions executed and both diagrams inspected.',limit='No live-rig diagnosis, animation test, time axis or balance proof.',next='Inspect actual rig geometry and contact ownership through a continuous authored interval.'),dict(study=57,check='Tone/story emphasis comes from participant testimony.',limit='Historical productivity is not an AI schedule promise.',next='Review each beat for a changed tactic or situation.')],source_summary_policy='Brief factual anchors; repeated Guenoden anchors across52,53,57 remain below200words combined. Original authoring proposals are not source assertions.',remaining_gaps=['Continuous source playback','Audio listening','Actual approved R6 pose/animation export','Contact behavior under real rig conventions and interpolation','Eclipse/Forge handoff and lifecycle execution','Character candidates not approved roster additions'])
base=re.sub(r'review=dict\(reviewed_utc=.*?\nsave\(R/\x27session006-evidence-review.json\x27,review\)',lambda m:'review='+repr(review)+"\nreview['reviewed_utc']=stamp\nsave(R/'session006-evidence-review.json',review)",base,flags=re.S)
base=base.replace("start_utc='2026-10-25T11:30:33Z'","start_utc='2026-10-25T12:01:09Z'")
base=base.replace("if n in [46,47,48]", "if n in [52,53,57]")
base=base.replace("e.update(original_study_words=wc(prose)","if n==56: evidence='Two isolated static mathematical contact experiments executed; not a live R6 rig, animation or implementation test'\n        e.update(original_study_words=wc(prose)")
base=base.replace('fresh_video_sources=4,new_video_id_discoveries=3,previously_discovered_lead_newly_downloaded=1','fresh_video_sources=2,new_video_id_discoveries=2,previously_discovered_lead_newly_downloaded=0').replace('reused_written_source_bodies=1','reused_written_source_bodies=0')
base=base.replace("implementation_test=False,prior_markdown_preserved_except_index", "implementation_test=False,isolated_mathematical_experiments=2,prior_markdown_preserved_except_index")
base=base.replace("ledger['session006_limits']='Four new sampled video sources: one creator preproduction reel and three official finished guides/teaser. Two new primary written bodies and one reused creator post. No continuous/audio review or implementation test. Unavailable Vimeo401 and bridge sources contribute no visual evidence.'", "ledger['session006_limits']='Two newly collected official video-only sources, two primary written bodies; sampled images only. Two original isolated static geometry experiments, no live R6 rig or animation test. No continuous or audio review. Unavailable sources supply no claims.'")
# Add original diagrams to new-media accounting without pretending they are downloaded videos.
needle="save(R/'session006-media-receipt.json',media)"
insert="""media['original_experiment_media']=[dict(path=str(p.relative_to(L)).replace('\\\\','/'),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted((L/'Media').glob('session006-*-proxy.png'))]
media['summary']['original_experiment_image_bytes']=sum(p['bytes'] for p in media['original_experiment_media'])
media['summary']['new_media_bytes']+=media['summary']['original_experiment_image_bytes']
"""
base=base.replace(needle,insert+needle)
(R/'session006_finalize.py').write_text(base,encoding='utf-8')
print('Prepared session006 finalizer; no old study edits intended')
