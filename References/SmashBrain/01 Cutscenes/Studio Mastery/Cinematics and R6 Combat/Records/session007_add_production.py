from pathlib import Path
from urllib.parse import quote
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
source=dict(id='S56',title='Angelique Cecere cinematic production accounts',url='https://www.angiececere.com/projects',kind='primary participant written account',state='Focused historical project sections read: Kiriko, Dragonflight, War Within, Vessel of Hatred and Inarius; no linked film viewed')
title='Performance effects need shot dependencies before final animation approval'
body='''## Bounded source anchor

Cinematic producer Angelique Cecere reports that Kiriko required close FX collaboration with layout, animation and modeling, including gate placement and shot cleanup. Her portfolio also describes early river-blocking discussions for Vessel of Hatred and separate approval of Inarius wing core shape and tendrils. These are participant accounts of particular productions, not universal software requirements or measured performance guidance. The following SMASH dependency procedure is original and untested.

## Why an animation can be approved too early

A performer may look convincing in a clean scene but become unreadable once a large effect occupies the same space. A portal may need room for a body to pass through; a trailing formation may need a clear path behind the actor; a bright accent may need a face to remain outside its core. If those requirements arrive only after final animation approval, the team must either compromise the effect or reopen the performance.

Identify effects that participate in the action rather than simply decorate it. Ask whether the effect changes where the actor can stand, what the camera can see, which hand owns the action or what the viewer must notice first. A yes answer creates a shot dependency. A small independent sparkle may require only a cue; a performance-defining formation needs a shared spatial plan.

## Make the dependency visible in a rough shot

For a proposed approved energy attack, place simple diagnostic extents for the effect's important regions: origin, peak volume, travel corridor and clearance around the intended subject. These are planning indicators, not final mesh energy assets. Ordinary effects remain nonmesh in production, while physical props and sets retain their allowed geometry. The plan must not smuggle a mesh-based spell into the game under the name of a diagnostic.

Author the rough R6 body performance and camera against those extents. If the peak volume crosses the head, decide whether to change the pose, camera or effect design. Record the decision and its reason. Do not postpone the collision of visual responsibilities until materials and fine particles make the conflict harder to see.

Eclipse should carry the approved performance and camera timing. Forge should receive a clear origin, orientation and event schedule for the effect. Blender may supply justified physical assets or offline studies, but its output is not proof of the live Forge or Eclipse result. Parent research covers the actual effect-system limits; this note specifies what the director must communicate before implementation.

## Separate approvals by the decisions they protect

Use a first review for the main spatial and visual proposition: where the effect belongs, what it reveals, which body action owns it and what remains visible. Use a later review for secondary motion, breakup and detail. This is an original adaptation of the producer's reported layered approvals, not a claim that SMASH must copy a studio's department chart.

When a later detail changes the silhouette or hides the target, reopen the relevant earlier decision. A label such as polish must not exempt a change from review. Conversely, minor internal texture variation should not automatically reopen a settled body performance. State which invariants each approval preserves so Claude can spend effort on meaningful revisions.

## Trace one revision through the actual delivery

Suppose the director delays the performer's commitment to make the intention clearer. Record which effect cues move, which remain tied to world events and whether the camera cut also changes. A single global offset may be wrong when a charge begins before the body moves but release follows the contact. The semantic event map should explain those differences.

The acceptance packet should include a rough spatial pass, an effects-integrated export and the current timing record. Compare the decisive body silhouette, target visibility and return to gameplay. Check cancellation or seeking in the actual implementation when it exists; a beautiful complete playback cannot establish that interrupted effects clean up correctly.

## Failure diagnosis and limits

Reject an approval chain that contains only still images when the dependency concerns motion. Reject a performance effect whose owner is ambiguous, whose formation reverses the apparent action direction, or whose cleanup removes a necessary consequence before the next shot. Also reject claims that a studio's offline simulation strategy is a directly callable Roblox feature.

This session performed written-source study only for the producer account. No Kiriko footage, audio, runtime cost, export or live animation was tested for this note. The benefit is a more explicit production question: what must layout, performance and effects agree on before detail is allowed to become expensive?
'''
n=dict(n=65,title=title,body=body.strip(),sources=['S56'],peers=[8,10,15,22,33,55,60],sheets=[])
p=L/('65 '+title+'.md');assert not p.exists()
t='---\ntitle: '+json.dumps(title)+'\ndate: 2026-10-25\ntags: [smash-universe, cinematics, technical-art, production]\n---\n\n# '+title+'\n\n'+body+'\n## Sources and local evidence\n\n- ['+source['title']+']('+source['url']+') — '+source['state']+'.\n\nRelated:\n\n'
for num in n['peers']:
 f=next(L.glob(f'{num:02d} *.md')).name;t+=f'- [{f[3:-3]}]({quote(f)})\n'
t+='- [Lane index](INDEX.md)\n';p.write_text(t,encoding='utf-8')
idx=L/'INDEX.md';t=idx.read_text(encoding='utf-8').replace('Seven studies use creator breakdowns','Eight studies use creator breakdowns');t+=f'\n- [{title}]({quote(p.name)})\n';idx.write_text(t,encoding='utf-8')
plan=json.loads((R/'session007-note-plan.json').read_text(encoding='utf-8'));plan.append(n);(R/'session007-note-plan.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False),encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'));ledger['sources'].append(source);(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
rec=json.loads((R/'session007-sources.json').read_text(encoding='utf-8'));rec['sources'].append(source);rec['new_primary_written_bodies']=3;rec['unavailable_sources']=[dict(url='https://www.artstation.com/artwork/xYkkzm',state='Web open yielded login shell; search snippet only, no image inspected or source claim used')];(R/'session007-sources.json').write_text(json.dumps(rec,indent=2,ensure_ascii=False),encoding='utf-8')
