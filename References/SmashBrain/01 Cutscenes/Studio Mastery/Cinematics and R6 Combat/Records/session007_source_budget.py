from pathlib import Path
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');a=json.loads((L/'Records/session007-prose-review.json').read_text(encoding='utf-8'))['anchors']
for x in a:
 print('\n'+str(x['study']))
 for i,s in enumerate(re.split(r'(?<=[.!?])\s+(?=[A-Z])',x['text'])):print(i,len(re.findall(r'\w+',s)),s)
