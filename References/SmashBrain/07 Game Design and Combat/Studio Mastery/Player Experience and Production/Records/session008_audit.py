from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,re
from PIL import Image
R=Path(__file__).resolve().parent;D=R.parent;V=D.parents[2]
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
write=lambda p,o:p.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
images=[]
for name,sid,url,kind,inspection in read(R/'session008-reference-records.json'):
 p=R/'References'/name
 with Image.open(p) as im:im.verify()
 with Image.open(p) as im:dimensions=list(im.size);fmt=im.format
 images.append(dict(file=p.relative_to(D).as_posix(),source_id=sid,url=url,kind=kind,inspection=inspection,dimensions=dimensions,format=fmt,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),decode_pass=True))
write(R/'session008-image-integrity.json',dict(checked_utc=datetime.now(timezone.utc).isoformat(),images=images,all_pass=all(x['decode_pass'] for x in images),new_meaningful_stills=3,reinspection_does_not_add_to_count=True))
prior=[V/'14 Studio Production/Professional Library/Studio Practice and Community Evidence',V/'14 Studio Production/Studio Practice/Player Experience and Production',V/'02 R6 Animation/Studio Practice/Animation Studio Methods',V/'90 Research Archive/Campaigns/Studio Practice Expansion 2026-10-24/Second Pass/Player Experience and Production']
files=[p for folder in prior for p in folder.glob('*.md')];hits={}
for source in read(R/'session008-new-sources.json'):
 matches=[str(p.relative_to(V)) for p in files if source[3] in p.read_text(encoding='utf-8')]
 if matches:hits[source[0]]=matches
distinctions={
63:dict(closest_prior=[10,11,16,22],new_decision='What an optional physical feedback channel means, and how the same decision remains possible without that hardware; no platform API equivalence.'),
64:dict(closest_prior=[11,43,46],new_decision='Which fact and precision an audience is entitled to know when alternative cues survive visibility or target changes; not general text access.'),
65:dict(closest_prior=[7,19,42,51,59],new_decision='When requested or queued assistance becomes stale because knowledge or puzzle state changed; not general onboarding or clue placement.'),
66:dict(closest_prior=[10,15,16,22,45],new_decision='How expressive exertion and queued voice performance relate to gameplay authority and recovery without being mistaken for authoritative damage or cooldown.'),
67:dict(closest_prior=[18,27,39,46],new_decision='How a command retains its subject, action, target and commit boundary during mode changes; not general input burden or settings restoration.'),
68:dict(closest_prior=[24,39,40,46],new_decision='How an invalid or superseded request leaves focus and context usable, distinct from undoing a successfully applied action.'),
69:dict(closest_prior=[1,16,22,41,44],new_decision='How a new observer receives a permitted current presentation without replaying stale historical cues; not same-observer duplicate event deduplication.'),
70:dict(closest_prior=[18,25,27,39,49],new_decision='How delegated policy handles exceptions, unmet goals, manual override and stop semantics while retaining intended player judgment; not shared-resource ownership alone.'),
}
write(R/'session008-differentiation.json',dict(checked_utc=datetime.now(timezone.utc).isoformat(),targeted_prior_files=len(files),exact_source_url_hits=hits,novelty_limit='Exact URL comparison in four prior owned collections only. Source URL variants and semantic duplicates across the whole vault are not exhaustively ruled out. New decisions manually compared to the closest studies in this track.',study_distinctions=distinctions))
claims=[
dict(claim='Caption options and example are displayed simultaneously in the God of War still.',support='S65 image directly viewed; left settings, right explanatory preview.',limit='No setting change, reading-comprehension outcome, audio or direction behavior tested. Other games styling does not override the SMASH owner rules.'),
dict(claim='The Age IV console still separates world, resources, grouped commands and map.',support='S68 official1080x608still viewed.',limit='One view does not establish navigation sequence, menu timing, input ergonomics or accessibility.'),
dict(claim='The Age IV priority still shows a preset and an explicit disable affordance.',support='S68 second1080x608still viewed, with Balanced radial and Preset/Custom controls.',limit='The allocation algorithm, manual override and disable behavior were not operated or inferred.'),
dict(claim='Motive announcement names an exertion-related audio system.',support='S67 full short announcement body read.',limit='The linked livestream was not watched or heard; no sound quality or implementation method claimed.'),
dict(claim='Riot records historical invalid-action and observer/audio fixes.',support='S70 patch article body read.',limit='No present-day behavior, regression reproduction, game action or account interaction tested.'),
dict(claim='Eight review tasks are ready as proposed evaluation packets.',support='Original fictional scenarios with hashed note inputs.',limit='No Claude attempt, grading result, usage measurement, player trial or runtime implementation.'),
]
write(R/'session008-evidence-claims.json',dict(updated_utc=datetime.now(timezone.utc).isoformat(),claims=claims))
print(json.dumps(dict(images=len(images),image_bytes=sum(x['bytes'] for x in images),prior_files=len(files),exact_source_url_hits=hits,manual_distinctions=len(distinctions)),indent=2))
