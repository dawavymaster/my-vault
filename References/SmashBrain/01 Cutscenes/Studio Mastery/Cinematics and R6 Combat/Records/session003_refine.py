from pathlib import Path
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
p=L/'30 Jacobus Jin reference and the limits of sampled contact.md';t=p.read_text(encoding='utf-8')
a=t.index('The official Eric Jacobus video');b=t.index('## Why this is useful')
t=t[:a]+'''The official Eric Jacobus video, Real Life Tekken — JIN KAZAMA's Karate, was downloaded as a video-only reference. Four sheets contain 48 sample slots representing 43 distinct timestamps. They include an overview, two 0.2-second sequences, and a denser 44.15–44.70 departure inspection at 0.05-second intervals. No continuous playback or audio was reviewed. The human performance and displayed Tekken inset are not a verified engine timing comparison.

At 3.8 seconds the camera setup changes; 4.2–4.8 show changing orientation through a turning kick; 5.0 begins another setup. Low stances appear at 43.6 and 44.2. The dense sheet shows a compact airborne shape at 44.50–44.60, followed by visible leg extension at 44.65–44.70. These samples clarify phase order without proving the exact release instant. The 45.2 frame belongs to a new labeled move and cannot establish the prior move's completed recovery. Motion blur and omitted frames remain limits.

'''+t[b:]
if 'departure-detail-sheet' not in t:t=t.replace('- [Exact sample receipt]', '- [departure detail contact sheet](Media/T6wnbfVDmVE-departure-detail-sheet.jpg)\n- [Exact sample receipt]')
p.write_text(t,encoding='utf-8')
p=L/'Session 003 evidence.md';t=p.read_text(encoding='utf-8').replace('three contact sheets','four contact sheets').replace('36 sample slots but only 34 distinct timestamps because two timestamps overlap between sheets','48 sample slots but only 43 distinct timestamps because five timestamps overlap between sheets');p.write_text(t,encoding='utf-8')
for name in ['session003-sources.json','../source-ledger.json']:
 p=R/name;d=json.loads(p.read_text(encoding='utf-8'))
 for s in d['sources']:
  if s['id']=='S27':s['scope']='Official channel metadata; 48 sample slots / 43 distinct source timestamps, four contact sheets including dense departure samples'
 p.write_text(json.dumps(d,indent=2,ensure_ascii=False),encoding='utf-8')
p=R/'session003_finalize.py';t=p.read_text(encoding='utf-8').replace('36 inspected sample slots / 34 distinct timestamps','48 inspected sample slots / 43 distinct timestamps').replace('36 sample slots / 34 distinct timestamps visually inspected','48 sample slots / 43 distinct timestamps visually inspected');p.write_text(t,encoding='utf-8')
review=dict(scope='Manual evidence/proposal distinction review of new studies 27–34 only',findings=[
 dict(file='27 Cadence as a character point of view.md',claim='Puss director account',assessment='Transcript-only scope explicit; original scene and frame treatment not attributed to film.'),
 dict(file='28 Falling fights need a primary action hierarchy.md',claim='Williams falling-fight workflow',assessment='Written practitioner account only; no film viewing claim. Owner reference takes precedence over personal workflow.'),
 dict(file='29 Translate flexible reference poses into rigid R6.md',claim='Anthony Wong tutorial',assessment='Corrected attribution to Animation Mentor written companion; embedded video not reviewed. R6 controls kept distinct from flexible-rig source.'),
 dict(file='30 Jacobus Jin reference and the limits of sampled contact.md',claim='Contact and action phases',assessment='Source cuts identified. Dense departure sheet added. Corrected broad low-stance range to two exact samples. No exact release or complete landing claimed.'),
 dict(file='31 Separate trajectory shape from timing and body twist.md',claim='Swoop features',assessment='Internal Maya tool, body-read evidence, not installed/export capability. Original transfer exercise separately labeled.'),
 dict(file='32 Trailer transitions need a question and a payoff.md',claim='Derek Lieu transition/stopdown guidance',assessment='Article reading only; embedded audiovisual examples not reviewed. Paper edit and viewer questions are original.'),
 dict(file='33 Direct nonmesh formations along a cinematic route.md',claim='Disney-to-Forge transfer',assessment='Conceptual analogy only; no claim of plugin feature or direct export. Runtime acceptance remains proposed.'),
 dict(file='34 Diagnose foot sliding in the correct reference frame.md',claim='Numerical contact result',assessment='Eight offline rigid-point cases actually executed. Explicitly excludes full rig, sole plane, collision, Blender, Studio and runtime validation.')],source_summary_review='Short source anchors stay below 200 derived words per source across these study bodies; repeated Swoop anchor kept bounded. No verbatim quotations.',remaining_limits=['No continuous playback','No audio review','No real animation export reviewed','No live implementation'])
(R/'session003-evidence-review.json').write_text(json.dumps(review,indent=2,ensure_ascii=False),encoding='utf-8')
print('Refined attribution and denser departure evidence; no prior prose changed.')
