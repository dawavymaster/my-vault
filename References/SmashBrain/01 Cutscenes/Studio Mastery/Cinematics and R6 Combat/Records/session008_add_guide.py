from pathlib import Path
from urllib.parse import quote
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
title='A move guide should expose branch outcomes instead of only a highlight montage'
body='''## Bounded source anchor

The official Rashid guide places gameplay in a stable side-view frame with move labels and explanatory text. Selected Spinning Mixer images contrast forward travel around 16.8–17.2 seconds with an airborne, rising exchange around 34–36.2 seconds. The on-screen guide text distinguishes strength variants. These historical samples do not establish current balance, exact timing or continuous movement quality.

## Give a variant a question that the demonstration can answer

A showcase asks whether an action feels exciting. A move guide should also explain when its result differs from another action. Combining both functions into an uninterrupted highlight montage can hide the very distinction an animator needs to build. A beautiful spinning effect does not explain whether a branch advances along the floor, rises above a target or changes only presentation.

For a SMASH authoring exercise, choose one already approved ability with genuinely distinct situations. Do not invent variants to fill a comparison sheet. Write the question a player or reviewer should answer after seeing each take: where does the performer finish, what happens if contact is missed, and what visible preparation distinguishes the outcome? If the current move has only one approved outcome, compare hit and miss presentation without changing its rules.

Build a small table with five fields: starting situation, committed route, intended contact region, allowed response and recovery endpoint. The table describes the approved specification rather than importing the source game's mechanics. Its usefulness is exposing contradictions. A take cannot promise a grounded recovery while its last authored pose leaves both feet above the surface with no remaining landing interval.

## Keep the comparison camera deliberately plain

Record the rough variants from the same diagnostic view, with equivalent framing and a visible floor reference. A trailer can cut between dramatic scales; an authoring comparison should first make differences easy to inspect. If camera motion supplies most of the apparent rise, the proposed rising branch has not yet demonstrated its body route.

For rigid R6, separate the root path from the limb explanation. The path determines where the body goes. The torso, rigid limbs and head establish commitment, intended strike direction and readiness to recover. A large swirl should not conceal that both variants share an unrelated pose sequence. Conversely, two variants can intentionally share a preparation when the approved design requires ambiguity; mark that decision instead of mistakenly polishing it away.

Do not derive motion speed by dividing the source's sampled displacement by time. These samples may cross cuts and are not a calibrated world-space recording. Use the source to ask a better production question, then measure the authored local take in its own coordinate system and intended playback. Continuous exported review remains necessary.

## Preserve the contract across animation and effects

Before passing the animation to Forge, name the semantic events that effects actually require. An effect may need commitment, an intended contact event, release and cleanup. It should not independently decide the approved hit outcome or extend a hold because a spiral looks unfinished. Eclipse remains the animation and camera authoring path; Forge presents the approved event sequence.

Create a comparison export with ordinary energy effects disabled, then one with the intended non-mesh layers. If only the effect tells the reviewer which route occurred, revise the body or staging before increasing brightness. Check whether an effect continues to imply forward force after the performer has visibly entered recovery. That disagreement can make a technically smooth action feel twitchy or ungrounded.

Keep a miss take beside the contact take. The missing receiver reaction exposes shortcuts: body motion that relies on the target pulling it into position, an unexplained freeze at empty space, or a camera cut that hides an impossible landing. The exercise should improve the complete performance without changing M1 recovery, hitstun, parry, locomotion or named ability exceptions.

## Accept the demonstration and the trailer separately

The guide passes when a reviewer can describe the intended route, result and recovery without reading implementation comments. The cinematic version passes when it preserves those facts while directing attention and character intention. Neither is accepted merely because the other looks good.

Request two complete exports and the approved behavior table before signing off. Ask the reviewer to point to the earliest visible commitment, the clearest contact or miss explanation and the recovery handoff. Record uncertainty as an authoring task. No R6 take, game behavior, effects export or viewer-comprehension test was executed here; this is a proposed acceptance exercise informed by selected publisher frames.'''
s={'id':'S62','title':'Street Fighter official Rashid character guide','url':'https://www.youtube.com/watch?v=c2U3nex-8C4','state':'Official video-only source downloaded; four contact sheets inspected and selected on-screen guide text read; no continuous or audio review','kind':'official historical character demonstration'}
n={'n':74,'title':title,'body':body,'sources':['S62'],'peers':[10,12,66,68,72],'sheets':['c2U3nex-8C4-s008-guide-overview-sheet.jpg','c2U3nex-8C4-s008-guide-later-sheet.jpg','c2U3nex-8C4-s008-variant-forward-sheet.jpg','c2U3nex-8C4-s008-variant-rising-sheet.jpg']}
p=L/f'74 {title}.md'
assert not p.exists()
text=f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, research, authoring-review]\n---\n\n# {title}\n\n{body}\n\n## Sources and local evidence\n\n- [Official Rashid character guide]({s["url"]})\n'
for f in n['sheets']:text+=f'- [Selected {f.split("-s008-")[1].replace("-sheet.jpg","")} frames](Media/{quote(f)})\n'
text+='\nRelated:\n\n- [Lane index](INDEX.md)\n'
for peer in n['peers']:
 q=next(L.glob(f'{peer:02d} *.md'));text+=f'- [{q.stem[3:]}]({quote(q.name)})\n'
p.write_text(text,encoding='utf-8')
plan=json.loads((R/'session008-note-plan.json').read_text());plan.append(n);(R/'session008-note-plan.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False),encoding='utf-8')
for name in [L/'source-ledger.json',R/'session008-sources.json']:
 o=json.loads(name.read_text(encoding='utf-8'));o['sources'].append(s)
 if name.name=='session008-sources.json':o['creator_video_descriptions_read']=3
 name.write_text(json.dumps(o,indent=2,ensure_ascii=False),encoding='utf-8')
p=L/'INDEX.md';t=p.read_text(encoding='utf-8');t=t.replace('Eight studies examine movement identity, support exchange','Nine studies examine movement identity, support exchange');t=t.replace('recovery bridges and a paired graphic climax.','recovery bridges, a paired graphic climax and variant demonstration.');t+=f'\n- [{title}]({quote("74 "+title+".md")})\n';p.write_text(t,encoding='utf-8')
print('Added study 74 and S62')
