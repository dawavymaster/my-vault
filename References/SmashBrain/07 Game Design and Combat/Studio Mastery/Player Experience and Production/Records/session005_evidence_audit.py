from pathlib import Path
from datetime import datetime,timezone
from PIL import Image
from pypdf import PdfReader
import json,hashlib

R=Path(__file__).resolve().parent;D=R.parent
now=datetime.now(timezone.utc).isoformat()
manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
rows=[]
for m in manifest['reference_media']:
    if m.get('added_session')!='session005':continue
    p=D/m['file'];row=dict(file=m['file'],bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_id=m['source_id'],inspection=m['inspection'])
    if p.suffix.lower()=='.pdf':
        pdf=PdfReader(p);row.update(format='PDF',pages=len(pdf.pages),visually_reviewed_pages=[12,22],text_read_pages=list(range(1,25)),audio_reviewed=False)
    else:
        with Image.open(p) as im:
            row.update(format=im.format,size=list(im.size),frames=getattr(im,'n_frames',1));im.verify()
    row['hash_agrees']=row['sha256']==m['sha256'];row['bytes_agree']=row['bytes']==m['bytes'];rows.append(row)
record=dict(updated_utc=now,files=rows,all_pass=all(x['hash_agrees'] and x['bytes_agree'] for x in rows),new_official_ui_stills=3,new_rendered_pdf_stills=2,pdf_container_is_not_extra_visual_review=True,continuous_playback=False,audio_reviewed=False,limits='Decoding, metadata and hashes verify file integrity. Only stated pages/stills were visually inspected; no perceptual audio, motion or runtime result is established.')
(R/'session005-image-integrity.json').write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf-8')
distinctions=[
 (39,'Study 12 covers general acceptance and 28 bounded tests.','Reversal scope, compound side effects, preview/commit boundaries and stale-context conflicts.'),
 (40,'Study 9 covers information hierarchy and 22 audio delivery contracts.','Incidents versus notifications, acknowledgement versus resolution, aggregation and concurrent state updates.'),
 (41,'Study 16 covers readiness meaning across animation/audio/UI.','Duplicate action acceptance versus duplicate presentation, event identity and suppression of legitimate rapid actions.'),
 (42,'Study 19 covers rhythm judgment and 15 horror acoustics.','Long thinking pauses, stable puzzle state semantics and listening needs before generative-system ambition.'),
 (43,'Study 21 covers localization/layout and 11 general access.','Preservation of speaker and decision meaning when expressive type or reveal effects are simplified.'),
 (44,'Study 2 covers response opportunities and 23 difficulty dimensions.','Forecast assumptions, conditional consequences, cancelled previews and UI constraints that shape tactics mechanics.'),
 (45,'Study 22 covers event ownership and behavioral handoff.','Object/action/surface contact families, perceptually meaningful variation and material-specific fallback authoring.'),
 (46,'Study 27 covers sequential input burden.','Combined settings state, application/cancellation/restoration, focus and disagreement between configured and active behavior.'),
]
diff=dict(updated_utc=now,method='Manual editorial comparison by the new production decision, not a semantic novelty score.',studies=[dict(id=i,prior_scope=a,new_contribution=b) for i,a,b in distinctions],source_novelty='New source entries in this track; exact-URL searches in two focused prior collections found no matches. No exhaustive whole-vault novelty claim.',community_scope='One additional anecdotal clipping report read with selected replies; no reproduced client, screenshot review or verified workaround.')
(R/'session005-differentiation.json').write_text(json.dumps(diff,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(dict(reference_files=len(rows),reference_bytes=sum(x['bytes'] for x in rows),all_pass=record['all_pass'],distinct_studies=len(distinctions)),indent=2))
