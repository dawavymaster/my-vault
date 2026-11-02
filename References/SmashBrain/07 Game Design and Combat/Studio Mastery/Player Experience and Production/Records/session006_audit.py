from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import unquote
import json,hashlib,re
from PIL import Image

R=Path(__file__).resolve().parent;D=R.parent;V=D.parents[2]
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
manifest=read(D/'manifest.json');ledger=read(D/'source-ledger.json')
media=read(R/'session006-reference-discovery.json')['items']
image_results=[]
for item in media:
 p=R/'References'/item['file']
 with Image.open(p) as im:
  im.load();size=im.size;fmt=im.format
 item['inspection']='one still directly inspected; no interaction, continuous motion or audio reviewed'
 image_results.append(dict(file=item['file'],source_id=item['source_id'],dimensions=size,format=fmt,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),hash_matches_download=hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],image_decodes=True))
(R/'session006-reference-discovery.json').write_text(json.dumps({'items':media},indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session006-image-integrity.json').write_text(json.dumps(dict(updated_utc=datetime.now(timezone.utc).isoformat(),files=image_results,all_pass=all(x['hash_matches_download'] and x['image_decodes'] for x in image_results),visual_review_count=2,playback_review_count=0,audio_review_count=0),indent=2),encoding='utf-8')

# Targeted novelty evidence, deliberately bounded to the earlier owned collections.
prior=[V/'14 Studio Production/Professional Library/Studio Practice and Community Evidence',V/'14 Studio Production/Studio Practice/Player Experience and Production',V/'02 R6 Animation/Studio Practice/Animation Studio Methods',V/'90 Research Archive/Campaigns/Studio Practice Expansion 2026-10-24/Second Pass/Player Experience and Production']
prior_files=[p for f in prior for p in f.glob('*.md')]
new_sources=[x for x in ledger['read_sources'] if x['id'] in [f'S{i:02d}' for i in range(49,58)]]
url_hits=[]
for src in new_sources:
 for p in prior_files:
  if src['url'].rstrip('/') in p.read_text(encoding='utf-8'):
   url_hits.append(dict(source_id=src['id'],prior_file=p.relative_to(V).as_posix()))

distinctions={
47:('01 Contact feedback; 13 route review','New decision is whether a perception correction should alter mechanics, and how conflicting observer perspectives constrain that choice.'),
48:('02 counterplay; 14 encounter pacing','New unit of review is the intersection of simultaneous response demands, including an explicit paper conflict and PvE/PvP boundary.'),
49:('17 role teaching; 24 social rights','New focus is active shared-resource allocation under disagreement and absent roles; concrete alternative policies expose different failure cases.'),
50:('23 difficulty dimensions; 34 horror routes','New deliverable is a versioned challenge/continuation receipt and interaction analysis, not another list of difficulty dimensions.'),
51:('07 learning transfer; 27 input sequences','New decision is where an optional mastery loop appears in ordinary play and how retry scope supports a revised plan.'),
52:('20 growth production; 28 external tests; 29 evidence routing','New deliverable is release completion obligations with dependency, deferral and gate-reopening consequences.'),
53:('21 localization; 46 settings combinations','New problem is stale expert inference after rules change across configurable sessions, including a bounded historical screenshot reading.'),
54:('08 ethical return value; 30 setbacks','New focus is the end-of-session commitment boundary, truthful persistence evidence and voluntary continuation, with an explicit reasoning table.'),
}
(R/'session006-differentiation.json').write_text(json.dumps(dict(updated_utc=datetime.now(timezone.utc).isoformat(),method='Manual production-decision comparison against this tracks existing studies; does not establish global semantic uniqueness.',studies=[dict(id=k,nearest_prior=v[0],distinct_decision=v[1]) for k,v in distinctions.items()],targeted_prior_files=len(prior_files),exact_source_url_hits=url_hits,novelty_limit='Exact URL comparison in four earlier owned collections only; differing URL variants and other vault folders are not covered.'),indent=2,ensure_ascii=False),encoding='utf-8')

facts=[
 dict(claim='Kirby image contains contrasting green edge strips and a dark gap',basis='actual still inspection',limit='No jump, landing or collision tested',source='S49'),
 dict(claim='Role image shows Engineer count 0 and 0 percent; Shapeshifter count 1 and 70 percent',basis='actual still inspection',limit='Pictured historical values, not defaults or probability algorithm validation',source='S55'),
 dict(claim='Presented staff reply discusses teaching and avoiding compulsory full exploration',basis='selected AMA reply text',limit='Historical testimony; identity not independently audited; no measured effect',source='S51'),
 dict(claim='Shared-resource conflict is a participant report',basis='selected AMA participant text',limit='No reproduction or prevalence evidence',source='C03'),
 dict(claim='Hades stopping points were an expressed developer intention',basis='direct developer testimony within interview',limit='No retention or player-satisfaction causal finding',source='S56'),
]
(R/'session006-evidence-claims.json').write_text(json.dumps(dict(updated_utc=datetime.now(timezone.utc).isoformat(),claims=facts,model_trials=0,player_trials=0,runtime_tests=0,continuous_playback=0,audio_listening=0,additional_consulted_not_used=[dict(url='https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-10-pikmin-4-part-3/',scope='Opening environment/sound/scale discussion read; not used as a note anchor or counted among new primary entries.'),dict(url='https://www.supergiantgames.com/blog/hades-development-update/',scope='Guessed route failed; no evidence adopted.'),dict(url='https://www.supergiantgames.com/blog/hades-development-roadmap-update-june-2020/',scope='Guessed route failed; official archive supplied the actual S54 source.')]),indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'image_integrity':image_results,'prior_exact_url_hits':url_hits,'manual_distinctions':len(distinctions)},indent=2))
