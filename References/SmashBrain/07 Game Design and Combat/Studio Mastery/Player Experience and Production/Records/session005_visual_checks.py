from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent
p=R/'References/Factorio-Alert-Overview.png'
counts=[12,144,101,3,2];badge=262
assert sum(counts)==badge
record=dict(executed_utc=datetime.now(timezone.utc).isoformat(),source_file=p.relative_to(R.parent).as_posix(),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),source_url='https://cdn.factorio.com/assets/blog-sync/fff-400-alerts-gui.png',input_mode='Counts manually read from actually inspected official screenshot, not OCR or live telemetry',visible_row_counts=counts,visible_aggregate_badge=badge,calculated_sum=sum(counts),passes=True,checks_executed=1,live_data=False,runtime_tested=False,limits=['Only arithmetic consistency of this historical illustration is established.','No actual alert grouping, current totals, location state or interaction was tested.'])
(R/'session005-visual-checks.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
