from pathlib import Path
from datetime import datetime,timezone
import json,re,hashlib
from PIL import Image
R=Path(__file__).resolve().parent;D=R.parent;V=D.parents[2]
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
manifest=read(D/'manifest.json')
images=[]
for name,sid,url,kind,inspection in read(R/'session007-reference-records.json'):
 p=R/'References'/name
 with Image.open(p) as im:
  im.verify()
 with Image.open(p) as im:
  dimensions=list(im.size);fmt=im.format
 images.append(dict(file=p.relative_to(D).as_posix(),source_id=sid,url=url,kind=kind,inspection=inspection,dimensions=dimensions,format=fmt,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),decode_pass=True))
(R/'session007-image-integrity.json').write_text(json.dumps(dict(checked_utc=datetime.now(timezone.utc).isoformat(),images=images,all_pass=all(x['decode_pass'] for x in images),new_meaningful_stills=5,excluded_incidental_logo_view=True),indent=2),encoding='utf-8')
prior=[V/'14 Studio Production/Professional Library/Studio Practice and Community Evidence',V/'14 Studio Production/Studio Practice/Player Experience and Production',V/'02 R6 Animation/Studio Practice/Animation Studio Methods',V/'90 Research Archive/Campaigns/Studio Practice Expansion 2026-10-24/Second Pass/Player Experience and Production']
files=[p for folder in prior for p in folder.glob('*.md')]
hits={}
for source in read(R/'session007-new-sources.json'):
 matches=[str(p.relative_to(V)) for p in files if source[3] in p.read_text(encoding='utf-8')]
 if matches:hits[source[0]]=matches
distinctions={
 55:dict(closest_prior=[13,32,36,48],new_decision='Whether multi-front pressure preserves a detectable and costly regrouping choice; separates visibility/reachability/survival.'),
 56:dict(closest_prior=[31,33,35],new_decision='Whether region identity survives player-height/reverse/reduced-color views; distinct from locating a single landmark.'),
 57:dict(closest_prior=[13,38,48],new_decision='Which threat checks are newly exposed, continuing and retired along a route; distinct from the cover exposure lifecycle.'),
 58:dict(closest_prior=[2,22,32,41],new_decision='Which location-specific ability/environment pair creates an unintended lockout or seam across start/overlap/expiry.'),
 59:dict(closest_prior=[4,7,33,34],new_decision='Which knowledge dependency becomes invalid after route changes, and how clues explain action without replacing inference.'),
 60:dict(closest_prior=[26,28,37],new_decision='Whether spatial test density actually covers current revisions, opportunities and relevant states; no cohort-retention claim.'),
 61:dict(closest_prior=[12,28,29,37,52],new_decision='How an exploratory encounter question yields a scoped result plus owned follow-up when the contract remains unresolved.'),
 62:dict(closest_prior=[7,30,34,54],new_decision='Whether exploration yields coherent plan revision rather than compulsory room clearing; distinguishes duration from value.'),
}
(R/'session007-differentiation.json').write_text(json.dumps(dict(checked_utc=datetime.now(timezone.utc).isoformat(),targeted_prior_files=len(files),exact_source_url_hits=hits,novelty_limit='Exact URL comparison in four prior owned collections only; URL variants, whole-vault duplicates and semantic equivalence are not exhaustively ruled out. The eight distinct production decisions were manually compared to this track.',study_distinctions=distinctions),indent=2),encoding='utf-8')
claims=[
 dict(claim='Fracture demonstrates a historical iterative design account, not proven SMASH balance.',support='S58 full article; one early layout still',limit='No movement, travel time, utility or match tested.'),
 dict(claim='The regional visual reference is a side-section concept, not a verified dollhouse image.',support='S58 actual1920x866image inspection',limit='No claim about inaccessible image titles or runtime navigation.'),
 dict(claim='The two Icebox references are distinct approach views.',support='S59 actualimagesinspected',limit='No matched before/after geometry measurement or width comparison.'),
 dict(claim='The Guerrilla charter screenshot separates question, results and follow-up.',support='S61 embedded image54 extracted fromslide21relation; viewed1486x1139',limit='No live issue access or independent reproduction of historical finding.'),
 dict(claim='Spatial coverage is conditioned on revision/opportunity/state in the proposed method.',support='Original synthesis; four executed synthetic counting fixtures',limit='No Roblox instrumentation, real observations, player trials or Claude evaluation.'),
]
(R/'session007-evidence-claims.json').write_text(json.dumps(dict(updated_utc=datetime.now(timezone.utc).isoformat(),claims=claims),indent=2),encoding='utf-8')
print(json.dumps({'images':len(images),'image_bytes':sum(x['bytes'] for x in images),'prior_files':len(files),'exact_source_url_hits':hits,'manual_distinctions':len(distinctions)},indent=2))
