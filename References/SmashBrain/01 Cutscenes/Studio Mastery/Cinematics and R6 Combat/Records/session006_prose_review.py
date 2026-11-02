from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def prose(p):
 t=p.read_text(encoding='utf-8');t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S);return re.split(r'^## Sources(?: and local evidence)?\s*$',t,flags=re.M)[0]
def tokens(t):return re.findall(r'\w+',t.lower())
def shingles(t):
 w=tokens(t);return set(tuple(w[i:i+5]) for i in range(max(0,len(w)-4)))
old=[];new=[]
for p in L.glob('?? *.md'):
 number=int(p.name[:2]);items=[]
 for index,para in enumerate(prose(p).split('\n\n')):
  if para.startswith('#') or len(tokens(para))<30:continue
  items.append(dict(file=p.name,paragraph=index,words=len(tokens(para)),text=para,shingles=shingles(para)))
 (new if number>=50 else old).extend(items)
comparisons=[]
for n in new:
 best=None;score=-1
 for o in old:
  shared=len(n['shingles']&o['shingles']);union=len(n['shingles']|o['shingles']);s=shared/union if union else 0
  if s>score:best=o;score=s
 comparisons.append(dict(new_file=n['file'],new_paragraph=n['paragraph'],nearest_old_file=best['file'],nearest_old_paragraph=best['paragraph'],five_word_shingle_jaccard=round(score,5),shared_sequence_tokens=5*len(n['shingles']&best['shingles'])))
comparisons.sort(key=lambda r:r['five_word_shingle_jaccard'],reverse=True)
anchors=[]
for p in sorted(L.glob('?? *.md')):
 n=int(p.name[:2])
 if n<50:continue
 first=re.split(r'^## [^\n]+\n',prose(p),flags=re.M)[1].strip().split('\n\n')[0]
 anchors.append(dict(study=n,source_anchor_words=len(tokens(first))))
source48=sum(x['source_anchor_words'] for x in anchors if x['study'] in [52,53,57])
out=dict(checked_utc=datetime.now(timezone.utc).isoformat(),method='Five-word shingle overlap between new prose paragraphs and prior lane paragraphs; excludes headings, source/Related sections and paragraphs under30words. This detects close wording reuse, not conceptual originality or artistic value.',new_paragraphs=len(new),prior_paragraphs=len(old),top_matches=comparisons[:12],near_duplicate_threshold=.3,flagged=[x for x in comparisons if x['five_word_shingle_jaccard']>=.3],source_anchor_counts=anchors,guenoden_combined_source_anchor_words=source48,guenoden_budget=200,manual_limits='Source-anchor counts include caveats as well as source facts; no direct quotations. General original procedures are proposals. Source-derived facts elsewhere were manually checked for repeated summaries.')
assert source48<=200
(R/'session006-prose-review.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
