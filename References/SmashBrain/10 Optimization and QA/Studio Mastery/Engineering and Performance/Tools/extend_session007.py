from pathlib import Path
import json
R=Path(__file__).resolve().parent.parent
p=R/'Tools'/'finalize_batch.py'
t=p.read_text(encoding='utf-8').replace('Fifty-five original production studies','Fifty-six original production studies')
t=t.replace(" 'Backfill checkpoints, current-value guards and live-budget protection are separate concerns.'"," 'Backfill checkpoints, current-value guards and live-budget protection are separate concerns.',\n 'Validation command names do not define whether callback setup executes externally.'")
if "Validation command names" not in t:
    raise RuntimeError('Description anchor missing')
t=t.replace("('007',range(49,56))]","('007',range(49,57))]")
p.write_text(t,encoding='utf-8')
p=R/'Tools'/'close_session007.py'
t=p.read_text(encoding='utf-8').replace('range(49,56)','range(49,57)')
p.write_text(t,encoding='utf-8')
for name in ('session007-sources.json','session007-batch-sources.json'):
    p=R/'Records'/name;d=json.loads(p.read_text(encoding='utf-8'))
    for source in d['sources']:
        if source['url'].endswith(('src/config/validators.luau','src/util/stage2-util.luau')):
            source['notes']=list(dict.fromkeys(source['notes']+['EP56']))
    p.write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')
p=R/'EP55 Backfill checkpoints must share capacity with live saves.md'
t=p.read_text(encoding='utf-8').replace('Related: ', 'Related: [EP56 Validation commands may execute callback setup](EP56%20Validation%20commands%20may%20execute%20callback%20setup.md), ')
p.write_text(t,encoding='utf-8')
print('Integrated eighth distinct study; no upstream execution.')

