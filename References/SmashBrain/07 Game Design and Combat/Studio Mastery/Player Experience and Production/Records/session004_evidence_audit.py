from pathlib import Path
from datetime import datetime,timezone
from PIL import Image
import json,hashlib,xml.etree.ElementTree as ET

R=Path(__file__).resolve().parent;D=R.parent
now=datetime.now(timezone.utc).isoformat()
manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
rows=[]
for m in manifest['reference_media']:
    if m.get('added_session')!='session004':continue
    p=D/m['file']
    with Image.open(p) as im:
        row=dict(file=m['file'],format=im.format,size=list(im.size),frames=getattr(im,'n_frames',1),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_id=m['source_id'],inspection=m['inspection'])
        im.verify()
    row['hash_agrees']=row['sha256']==m['sha256']
    row['bytes_agree']=row['bytes']==m['bytes']
    rows.append(row)
svg=ET.parse(R/'session004-route-diagram.svg').getroot()
image_check=dict(updated_utc=now,files=rows,all_pass=all(r['hash_agrees'] and r['bytes_agree'] for r in rows),still_images_inspected=6,sampled_frames_inspected=1,gif_container_is_not_extra_review=True,continuous_playback=False,audio_reviewed=False,svg_xml_parses=svg.tag.endswith('svg'),svg_rendered=False,limits='Image decoding and hashes verify file integrity, not visual fidelity or gameplay. Only GIF frame 0 was visually inspected; reading the frame count is metadata inspection.')
(R/'session004-image-integrity.json').write_text(json.dumps(image_check,indent=2,ensure_ascii=False),encoding='utf-8')
differences=[
 (31,'Earlier study 05 governs interaction/physics affordance; study 12 governs general acceptance.','New boundary: replacing accepted blockout with finished art while preserving movement, visibility and camera envelopes.'),
 (32,'Earlier study 13 reviews stable arena routes.','New boundary: moving route states, occupancy and observer information before, during and after a transition.'),
 (33,'Prior Art and World Production study 09 already uses the same Tsushima article for biome identity.','Deliberate reread with newly inspected still; recognition, orientation, invitation and access are separate landmark promises.'),
 (34,'Earlier studies 04 and 15 address uncertainty and acoustic identity.','New boundary: inventory/legal resource states, outward and return routes, planning information and potential dead ends.'),
 (35,'Earlier study 24 defines social interaction rights; study 20 covers production growth.','New boundary: service adjacency, different visit intentions, familiar-location migration and voluntary lingering.'),
 (36,'Earlier study 13 lists route costs and exposure.','New boundary: acquisition/use/loss of powerful positions; distinct travel, sight and threat relationships; two historical map diagrams inspected.'),
 (37,'Earlier study 29 routes context to missing evidence.','New boundary: fair task construction, delivered-outcome grading, known-valid alternatives and grader calibration before cost comparisons.'),
 (38,'Earlier study 13 reviews routes and 31 preserves blockout promises.','New boundary: cover as the arrival/observe/commit/reposition/withdraw sequence, with primary before/after revision images and competing interpretations.'),
]
diff=dict(updated_utc=now,method='Manual editorial differentiation by production decision, not a semantic novelty score.',studies=[dict(id=i,prior_boundary=a,new_contribution=b) for i,a,b in differences],source_novelty='Seven source URLs absent from two focused prior research collections searched; S33 deliberately reused. This is not exhaustive whole-vault novelty verification.',runtime_claims=False)
(R/'session004-differentiation.json').write_text(json.dumps(diff,indent=2,ensure_ascii=False),encoding='utf-8')
download=R/'session004-media-downloads.json'
if download.exists():
    previous=json.loads(download.read_text(encoding='utf-8'))
    # Preserve original discovery/download receipt; reviewed modes are authoritative here and in the manifest.
    image_check['download_receipt_preserved']=True
print(json.dumps(dict(reference_files=len(rows),reference_bytes=sum(x['bytes'] for x in rows),all_pass=image_check['all_pass'],svg_xml_parses=image_check['svg_xml_parses'],new_studies_differentiated=len(differences)),indent=2))
