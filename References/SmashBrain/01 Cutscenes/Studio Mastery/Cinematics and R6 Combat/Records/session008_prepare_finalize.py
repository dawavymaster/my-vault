from pathlib import Path
R=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/Records')
t=(R/'session007_finalize.py').read_text(encoding='utf-8').replace('session007','session008').replace("session='007'","session='008'").replace("=='007'","=='008'").replace('Session 007','Session 008').replace('session006-manifest-snapshot','session007-manifest-snapshot')
a=t.index("media=[m for m in media if");b=t.index("per=defaultdict",a);t=t[:a]+t[b:]
a=t.index('oldtimes=read');b=t.index("save(R/'session008-media-receipt.json'",a)
t=t[:a]+'''summary=dict(new_video_downloads=3,new_video_download_bytes=sum(m['new_download_bytes'] for m in media),new_finished_showcase_or_trailer_downloads=2,new_official_guide_downloads=1,reused_existing_finished_video_sources=0,video_source_records=3,sample_slots=sum(d['slots'] for d in per.values()),distinct_requested_source_times=sum(len(d['times']) for d in per.values()),distinct_decoded_resized_pixel_hashes=sum(len(d['pixels']) for d in per.values()),contact_sheets=len(samples),new_media_bytes=sum(f['bytes'] for f in files),new_media_files=len(files),continuous_viewing=False,audio_review=False,decoder_pts_recorded=False)
'''+t[b:]
t=t.replace("semantic_overlap='The two creator breakdowns contain stage versions and finished excerpts from the reused Hex film. They are new breakdown files, not two new independent finished scenes.'","semantic_overlap='Rashid reveal and guide demonstrate the same character and related moves. Three new source files do not establish that every scene is creatively unique; alternate uploads and all-frame perceptual overlap were not exhaustively checked.'")
a=t.index("evidence='''");b=t.index("(L/'Session 008 evidence.md')",a)
evidence='''---
title: "Session 008 publisher action and receiver evidence"
date: 2026-10-25
tags: [smash-universe, cinematics, research-evidence]
---

# Session 008 publisher action and receiver evidence

Nine studies examine character movement identity, exchange of ground support, paired aerial staging, character-owned camera framing, fighting distance, receiver direction, recovery, a paired graphic climax and readable move-variant demonstrations. Most prose is original proposed R6 production guidance. Bounded primary-source anchors are separated from those proposals.

Three official Street Fighter video-only references were downloaded at available native 720p: Rashid's gameplay reveal, the Yor and Chun-Li collaboration anime, and Rashid's character guide. Fourteen contact sheets were visually inspected. The guide's selected on-screen explanatory text was also read. No continuous playback or audio was reviewed. Requested sample positions are deduplicated within each source; source decoder presentation timestamps were not captured. A 60fps stream does not establish the anime's drawing cadence.

Three primary written page bodies were read. The PlayStation Blog and Capcom News Rashid posts substantially overlap, so this is two distinct written accounts, including Capcom's collaboration announcement crediting WIT Studio. Three publisher video descriptions were read. These historical sources explain published design and presentation, not current balance or approval to change SMASH mechanics.

The two Rashid files share character and move subject matter. Their new IDs and files do not imply all footage is semantically unique. Alternate uploads of the collaboration were not downloaded. Prior-vault ID searches were made before transfer; the final duplicate audit uses ID mentions and same-size older video hashes rather than rehashing the entire archive.

## Records and validation

- [Study text and source assignments](Records/session008-note-plan.json)
- [Primary sources and access receipts](Records/session008-sources.json)
- [New media, bytes and stream details](Records/session008-media-receipt.json)
- [Requested samples and image hashes](Records/session008-video-samples.json)
- [Prior IDs and equal-size duplicate checks](Records/session008-dedup.json)
- [Evidence claim and source-budget review](Records/session008-evidence-review.json)
- [Independent metadata, links and media audit](Records/session008-independent-audit.json)
- [Actual session interval and deltas](Records/session008-receipt.json)
- [Unresolved authoring questions](Records/session008-gap-queue.json)

## Limits that matter for production

Selected images cannot prove smooth motion, a complete support transfer, exact contact, physical forces, frame data or the duration of a held drawing. The low-support Rashid sample includes a title-to-gameplay transition. The anime is promotional animation, not evidence of in-game mechanics. Contact and variant studies still require continuous exports on the real rigid R6, with current approved locomotion and combat behavior intact.

No live game, animation rig, effects export, viewer test or isolated physics experiment was executed. Catalog hair, same blocky rig for both genders, current named ability exceptions and ordinary non-mesh energy remain constraints. No roster additions, installations or raw asset collection occurred.

Related:

- [Lane index](INDEX.md)
- [Support exchange](67%20A%20low%20inverted%20attack%20needs%20a%20planned%20exchange%20of%20support.md)
- [Receiver direction](71%20The%20receiver%20completes%20the%20visual%20explanation%20of%20a%20strike.md)
- [Variant demonstration](74%20A%20move%20guide%20should%20expose%20branch%20outcomes%20instead%20of%20only%20a%20highlight%20montage.md)
'''
t=t[:a]+"evidence="+repr(evidence)+"\n"+t[b:]
t=t.replace('creator_descriptions_read=2','creator_descriptions_read=3,substantially_distinct_written_accounts=2')
(R/'session008_finalize.py').write_text(t,encoding='utf-8')
t=(R/'session007_audit.py').read_text(encoding='utf-8').replace('session007','session008').replace('session006-manifest-snapshot','session007-manifest-snapshot').replace('Session 007','Session 008').replace('range(58,66)','range(66,75)')
t=t.replace("'--fixed-strings',v['id']","'--fixed-strings','--',v['id']")
t=t.replace("'New creator breakdown ID/file; final excerpts overlap existing finished film'","'New official publisher source ID/file; related character subjects may overlap semantically'")
t=t.replace('new_downloads=2,existing_downloads_reused=1,new_independent_finished_films=0','new_downloads=3,existing_downloads_reused=0,new_finished_showcase_or_trailer_files=2,new_official_guide_files=1')
t=t.replace('Breakdown final excerpts overlap the existing film semantically; no all-frame perceptual dedup claimed.','The two Rashid sources share character and moves. Alternate uploads and all-frame perceptual dedup are not exhaustively checked.')
(R/'session008_audit.py').write_text(t,encoding='utf-8')
print('Prepared finalizer and independent auditor')
