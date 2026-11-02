from pathlib import Path
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False),encoding='utf-8')
plan=read(R/'session004-note-plan.json');p=L/'42 Keep animation in charge of a graphic transition.md';t=p.read_text(encoding='utf-8');body=t.split('\n## The production account and its limits')[1].split('\n## Sources and local evidence')[0];body='\n## The production account and its limits'+body
if not any(n['n']==42 for n in plan):plan.append(dict(n=42,title='Keep animation in charge of a graphic transition',sources=['S38'],body=body,peers=[8,10,33,40],sheets=[]))
save(R/'session004-note-plan.json',plan)
source=dict(id='S38',title='Archie Donato interview — animation-led Nimona transitions and compositing',url='https://beforesandafters.com/2023/07/25/why-the-animated-feature-nimona-could-not-have-been-achieved-without-compositing/',state='Primary participant interview body read, especially animation-led transition/effect arcs and motion-blur comparison; figures and finished sequence not inspected',session='004',derived_word_budget=200,summary_policy='One short factual anchor; no quotations. Majority original SMASH transfer experiment, not a direct renderer/API recipe.')
for p,key in [(R/'session004-sources.json','sources'),(L/'source-ledger.json','sources')]:
 o=read(p);o[key]=[s for s in o[key] if s['id']!='S38']+[source];save(p,o)
p=L/'INDEX.md';t=p.read_text(encoding='utf-8').replace('Seven new studies use fresh official Reunion, Samurai Jack, Yoruichi and Deadpool visual material.','Eight new studies use fresh official Reunion, Samurai Jack, Yoruichi and Deadpool visual material, plus a primary Nimona production interview.')
if '42%20Keep' not in t:t+='- [Keep animation in charge of a graphic transition](42%20Keep%20animation%20in%20charge%20of%20a%20graphic%20transition.md)\n'
p.write_text(t,encoding='utf-8')
# Keep the repeatable finalizer consistent with the new body-source study.
p=R/'session004_finalize.py';t=p.read_text(encoding='utf-8').replace('Seven studies add source-specific cinematic problems:','Eight studies add source-specific cinematic problems:').replace('and candidate tactical identities.','candidate tactical identities, and animation-led graphic transitions.').replace('[Seven studies and their source assignments]','[Eight studies and their source assignments]').replace('fresh_written_sources=2','fresh_written_sources=3').replace('Four official videos, two bounded written primary sources;','Four official videos, three bounded written primary sources;')
p.write_text(t,encoding='utf-8')
save(R/'session004-future-source-lead.json',dict(url='https://www.linkedin.com/posts/jin-kum-a8340217_nimona-fight-sequence-storyboard-plus-reel-activity-7315743099488514049-wsMo',title='Jin Kum — Nimona storyboard-plus reel',state='Creator post body read; linked reel not inspected or downloaded',bounded_claim='The artist describes expanding a storyboard before translation to 3D and notes that not every idea reached the final film.',next='Resolve the creator-linked reel; inspect exact intervals and compare only verified finished counterparts.',counts='Future lead only; not counted as visual review or a used source for these studies'))
