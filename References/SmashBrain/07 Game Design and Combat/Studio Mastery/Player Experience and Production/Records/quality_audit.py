from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import json,re,hashlib

D=Path(__file__).resolve().parent.parent
V=D.parents[2]
prior=[
 V/'14 Studio Production/Professional Library/Studio Practice and Community Evidence',
 V/'14 Studio Production/Studio Practice/Player Experience and Production',
 V/'02 R6 Animation/Studio Practice/Animation Studio Methods',
 V/'90 Research Archive/Campaigns/Studio Practice Expansion 2026-10-24/Second Pass/Player Experience and Production',
]
def normalize(t):
 t=re.sub(r'^---\n.*?\n---\n','',t,flags=re.S)
 t=re.sub(r'\[([^\]]+)\]\([^\)]+\)',r'\1',t)
 return ' '.join(re.findall(r"\b[\w]+(?:[’'\-][\w]+)*\b",t.lower()))
def paras(t):
 return [normalize(p) for p in t.split('\n\n') if not p.startswith(('Related:','---','#')) and len(normalize(p).split())>=35]
existing=defaultdict(list)
prior_count=0
for folder in prior:
 for p in folder.glob('*.md'):
  prior_count+=1
  for par in paras(p.read_text(encoding='utf-8')):existing[par].append(str(p.relative_to(V)))
manifest=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
source_caps=defaultdict(int);notes=[];duplicates=[];new_seen={}
for entry in manifest['studies']:
 p=D/entry['file'];t=p.read_text(encoding='utf-8')
 # Count complete short source-anchor section conservatively, including disclaimers and citation label.
 parts=re.split(r'^## ',t,flags=re.M)
 capsule=parts[1].split('\n',1)[1]
 if entry['id'] in (13,16,21,23,26,36,42,53):
  capsule+='\n'+parts[2].split('\n',1)[1]
 count=len(normalize(capsule).split())
 for sid in entry['source_ids']:source_caps[sid]+=count
 for par in paras(t):
  if par in existing:duplicates.append(dict(file=p.name,prior=existing[par],words=len(par.split())))
  if par in new_seen:duplicates.append(dict(file=p.name,current=new_seen[par],words=len(par.split())))
  new_seen[par]=p.name
 notes.append(dict(file=p.name,source_anchor_words=count,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
audit=dict(updated_utc=datetime.now(timezone.utc).isoformat(),method='Exact normalized prose-paragraph comparison, minimum 35 words; not a semantic originality guarantee. Source capsule count is conservative and includes attribution/disclaimer words plus directly inspected image sections. Multi-source capsules are charged in full to each cited source. Original procedures are not represented as source results. Capsule counting is not a semantic classifier of every source-derived sentence elsewhere in the notes.',prior_markdown_files_checked=prior_count,current_studies_checked=len(notes),exact_prose_duplicates=duplicates,source_anchor_aggregate_words=dict(source_caps),source_anchor_over_200=[sid for sid,n in source_caps.items() if n>200],evidence_review=['One GIF frame sampled; no continuous footage viewing or audio listening claimed','Twenty-six official stills inspected across the track, plus one sampled GIF frame; no motion timing inferred','No runtime implementation or measured player outcomes claimed','Proposed experiments explicitly distinguished from historical primary accounts','Owner-specific UI and current animation corrections preserved','Failed candidates remain metadata-only; Bungie PDF recovered by direct download, Into the Breach remains web text only, and COCOON presenter PDF downloaded and rendered selectively','Three Reddit reports read; game, telemetry, settings fixes and proposed causes remain unverified','Three local synthetic arithmetic cases, three graph cases and four event-ledger cases and four spatial-interpretation cases executed; written competence exercises remain unattempted and no Claude evaluation ran'],notes=notes)
(D/'Records/quality-audit.json').write_text(json.dumps(audit,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in audit.items() if k!='notes'},indent=2))
