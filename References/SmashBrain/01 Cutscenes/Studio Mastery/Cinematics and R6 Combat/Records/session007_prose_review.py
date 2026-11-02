from pathlib import Path
import re,json
from datetime import datetime,timezone
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def tokens(t):return re.findall(r'\w+',t.lower())
def prose(p):
 t=p.read_text(encoding='utf-8');t=re.sub(r'^---\s*\n.*?\n---\s*\n','',t,flags=re.S);return re.split(r'^## Sources(?: and local evidence)?\s*$',t,flags=re.M)[0]
def sh(t):
 w=tokens(t);return set(tuple(w[i:i+5]) for i in range(max(0,len(w)-4)))
old=[];new=[]
for p in L.glob('?? *.md'):
 for i,para in enumerate(prose(p).split('\n\n')):
  if para.startswith('#') or len(tokens(para))<30:continue
  (new if int(p.name[:2])>=58 else old).append(dict(file=p.name,paragraph=i,text=para,shingles=sh(para)))
comparisons=[]
for n in new:
 best=None;score=-1
 for o in old:
  shared=len(n['shingles']&o['shingles']);union=len(n['shingles']|o['shingles']);s=shared/union if union else 0
  if s>score:best=o;score=s
 comparisons.append(dict(new_file=n['file'],new_paragraph=n['paragraph'],nearest_old_file=best['file'],nearest_old_paragraph=best['paragraph'],five_word_shingle_jaccard=round(score,5)))
comparisons.sort(key=lambda x:x['five_word_shingle_jaccard'],reverse=True)
anchors=[]
for p in sorted(L.glob('?? *.md')):
 if int(p.name[:2])<58:continue
 anchor=re.split(r'^## [^\n]+\n',prose(p),flags=re.M)[1].strip().split('\n\n')[0]
 anchors.append(dict(study=int(p.name[:2]),words=len(tokens(anchor)),text=anchor))
out=dict(checked_utc=datetime.now(timezone.utc).isoformat(),method='Five-word shingle Jaccard of >=30word new paragraphs versus prior lane prose; detects close phrasing, not conceptual originality.',new_paragraphs=len(new),prior_paragraphs=len(old),top_matches=comparisons[:12],threshold=.3,flagged=[x for x in comparisons if x['five_word_shingle_jaccard']>=.3],anchors=anchors)
(R/'session007-prose-review.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(dict(new_paragraphs=len(new),prior_paragraphs=len(old),maximum=comparisons[0],flags=len(out['flagged']),anchors=[dict(study=a['study'],words=a['words']) for a in anchors]),indent=2))
