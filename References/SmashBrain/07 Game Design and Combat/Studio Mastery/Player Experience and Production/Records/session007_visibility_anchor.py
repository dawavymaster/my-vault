from pathlib import Path
import json
R=Path(__file__).resolve().parent;D=R.parent
e=json.loads((R/'57.json').read_text(encoding='utf-8'));p=D/e['file'];t=p.read_text(encoding='utf-8')
t=t.replace('## Original review method','''A separate [Valve production post](https://blog.counter-strike.net/pt-br/2020/06/30482/) describes historical character-visibility work spanning rendering and map adjustments. Its body was read; comparison media were not inspected. It establishes a diagnostic distinction, not Roblox feature availability.

## Original review method''',1)
t=t.replace('## Gates and Claude prompt','''## Separate finding the target from checking the right place

An angle can be checked correctly while the opponent remains difficult to distinguish from its background. In that case, removing the angle may reduce tactical variety without fixing the visual cause. Conversely, making a character brighter does not help if the camera never exposes the relevant location. Keep detection and attention sequencing as separate review questions.

For an eventual controlled comparison, hold the route and target position stable while changing one presentation condition, then hold presentation stable while changing the approach sequence. Capture the actual supported camera and relevant display context. This is a proposed experiment, not a measured visibility test. Do not assume that another engine's historical rendering technique exists in Roblox or that a global outline is the correct solution. The owner-approved UI remains unchanged.

## Gates and Claude prompt''',1)
p.write_text(t,encoding='utf-8');e['source_ids'].append('S63');(R/'57.json').write_text(json.dumps(e,indent=2),encoding='utf-8')
s=('S63','Valve — Enemy Spotted','2020-06-10','https://blog.counter-strike.net/pt-br/2020/06/30482/','Full main English article body read on the official locale URL. Historical character visibility account only; comparison media not inspected, no current Counter-Strike feature assertion, no Roblox rendering equivalence or runtime test.','primary-studio-production-account-text-read')
sources=json.loads((R/'session007-new-sources.json').read_text(encoding='utf-8'));sources.append(s);(R/'session007-new-sources.json').write_text(json.dumps(sources,indent=2),encoding='utf-8')
f=R/'finalize.py';q=f.read_text(encoding='utf-8');q=q.replace('\n]\nblocked=[','\n'+repr(s)+',\n]\nblocked=[',1)
q=q.replace('Sixty-two primary source entries','Sixty-three primary source entries').replace('Session 007 adds five primary entries covering four studio/developer articles plus a Guerrilla presentation account and its linked deck.','Session 007 adds six primary entries covering five studio/developer articles plus a Guerrilla presentation account and its linked deck.')
q=q.replace('range(58,63)','range(58,64)').replace('Five new entries to this track','Six new entries to this track').replace('new_distinct_article_pages_read=5','new_distinct_article_pages_read=6').replace('Five new primary source entries;','Six new primary source entries;')
f.write_text(q,encoding='utf-8')
