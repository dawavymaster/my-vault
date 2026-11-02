from pathlib import Path
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
p=next(L.glob('60 *.md'));t=p.read_text(encoding='utf-8');needle='## A common reference-study mistake';insert='''## A concrete cross-upload correspondence

The glasses close-up appears in the breakdown sample at24.2seconds and the finished-film sample at37.3seconds. The aiming-device composition appears at26.6 and39.3 respectively. These are manually recognized shot-group correspondences, not exact matching frames or a proven global time offset. The studio project page lists1:39 while the saved publisher upload probes at1:53.27; upload duration is another reason to keep time mappings explicit.

''';assert needle in t;t=t.replace(needle,insert+needle,1);p.write_text(t,encoding='utf-8')
record=dict(method='Manual comparison of already inspected sheets; composition-level correspondence only, no frame-exact matching, global time mapping or continuous viewing',pairs=[dict(subject='Glasses close-up',breakdown_id='ohDdackUz-g',breakdown_requested_seconds=24.2,finished_id='6McCtGP5wiY',finished_requested_seconds=37.3),dict(subject='Foreground aiming-device composition',breakdown_id='ohDdackUz-g',breakdown_requested_seconds=26.6,finished_id='6McCtGP5wiY',finished_requested_seconds=39.3)],not_equivalent='The two uploaded videos have different editing structures; subtracting either observed timestamp pair is not an established time conversion for the full clips.',stage_counts='No extra samples, source videos or unique frames are counted for this comparison.')
(R/'session007-stage-correspondence.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
