from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import quote
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
sources=[
dict(id='S46',title='Netflix Tudum — Blue Eye Samurai stunt production',url='https://www.netflix.com/tudum/articles/blue-eye-samurai-stunt-scene-explained',state='Publisher production article body read, lines29–35; participant statements',new_body_read=True),
dict(id='S47',title='Netflix — Blue Eye Samurai Making of a Warrior',url='https://www.youtube.com/watch?v=EjTIWhJ7gEE',state='Official production featurette downloaded; nine total session contact sheets include five for this source; selected stills only',new_body_read=False),
dict(id='S48',title='Rodolphe Guenoden interviewed by Vincent Frei — Kung Fu Panda 2',url='https://www.artofvfx.com/kung-fu-panda-2-rodolphe-guenoden-superviseur-des-animateurs-choregraphe-des-combats-dreamworks/',state='Primary participant interview body read, lines48–79; no associated footage reviewed',new_body_read=True),
dict(id='S49',title='Arc System Works America — Slayer announcement trailer',url='https://www.youtube.com/watch?v=rQkOfw5XWeo',state='Official finished gameplay/cinematic trailer downloaded; four contact sheets inspected; no continuous/audio review',new_body_read=False),
dict(id='S50',title='Original rigid-box support-contact experiment',url='Records/session006-support-lab.json',state='Executed isolated static mathematical experiment and inspected original diagram; not a live R6 rig or animation',new_body_read=False)]
for s in sources:s.update(session='006',source_summary_budget=200 if s['id']!='S50' else None,summary_policy='Short factual anchors only; original proposed application distinguished from source findings; no full copied transcripts.')
notes=[]
def note(n,title,body,source_ids,peers,sheets=[]):notes.append(dict(n=n,title=title,body=body.strip(),sources=source_ids,peers=peers,sheets=sheets))

note(50,'Blue Eye Samurai aligns filmed action boards and final shots',r'''
## What the production comparison actually shows

Netflix's featurette samples at 134–146 seconds place live performers beside finished animated action. At 148–150, drawn panels sit beside rendered character views. The source therefore exposes several representations of an action, not just a polished result. The Tudum production article separately reports that filmed stunt choreography was cut into storyboards for animators. Selected images do not prove that every pose or timing interval was transferred unchanged.

## Compare the same question across representations

For an original SMASH cinematic, start with one action question: who redirects whose path, and toward what consequence? Label the relevant instant in each available representation. A rehearsal frame, a drawn panel, a rough R6 pose and a rendered shot may look different while answering the same question. Compare that function before comparing decorative detail.

Create a small correspondence record with four fields: the intended event, the available evidence, the translation decision and the remaining uncertainty. For example, a reference may show an actor turning a partner by a forearm contact. The R6 version may use a broader arm-to-torso region because its geometry cannot reproduce the original grip. Record that as an adaptation rather than quietly describing it as an exact match.

Do not choose arbitrary source frames simply because their silhouettes look similar. They may belong to different moments or different takes. If the correspondence depends on an event order, review a continuous interval and identify the boundary. This session's sparse featurette samples support the existence of a layered workflow; they do not supply an entire production edit or synchronized source timeline.

## Let rough stages answer different questions

Use filmed reference to investigate physical routes and believable responses. Use a board to decide which information the audience needs and where it appears in the frame. Use the R6 blockout to test what the actual rigid body can communicate. Use the intended camera export to judge whether the chosen staging survived implementation.

These stages should not become copies of one another without purpose. A camera that works for a stunt performer may hide the most useful R6 arm separation. A board may exaggerate the reach of a hand that the final rig cannot achieve. A beautifully rendered environment may introduce an obstruction that was absent from the rehearsal room. Every mismatch needs a decision about what is preserved and what changes.

Keep one agreed event ledger across the stages. Name entry, preparation, contact, redirection, release and result only where those events actually exist. Do not force every scene into a punch template. A restrained threat, a failed attempt or a deliberate refusal may have a different set of meaningful events.

## Diagnose the transfer instead of blaming the animator

When a result looks wrong, identify the earliest representation that contains the problem. If the board never established the opponent's route, polishing the final animation cannot recover that missing direction. If the rough rig communicated the action but the final camera crops out its cause, the camera needs revision. If the camera is sound but the effect obscures the relation, the responsible effect layer needs revision.

For Claude, require a compact before-and-after comparison with one sentence explaining the repair. Useful evidence includes the source event, the authored pose, and the exported frame where the defect appears. A claim that the reference was studied should point to an actual observation and an authoring decision, not merely a downloaded video file.

## Acceptance for the next authoring pass

Choose one short two-character exchange and carry it through a rough continuous export. Verify the body relation from a diagnostic angle before adding nonmesh accents in Forge. Preserve Eclipse as the animation and camera workflow, the approved rigid R6 body, current combat constraints and ordinary locomotion.

Accept the transfer when the intended action and consequence remain recognizable in the actual export, with every major adaptation documented. This is a proposed workflow, not a claim that a new animation was authored here. The featurette's comparison is evidence of production practice; it is not permission to infer unviewed footage or replace the game's current rules.
''',['S46','S47'],[6,14,43,45],['EjTIWhJ7gEE-s006-reference-boards-sheet.jpg'])

note(51,'Mizu restraint turns attention into a combat decision',r'''
## A bounded character-direction source

Netflix's production article attributes Mizu's restrained movement choices to character direction, with Sunny Sun and Jane Wu connecting choreography to the role. In the featurette samples, 172–176 seconds show a hat-framed character amid a dojo encounter; 180 shows a close two-character confrontation. These are selected presentation images. The source does not justify treating limited movement as a universal rule for every fighter or measuring pauses from these samples.

## Restraint needs an active attention target

An economical performance should still contain a decision. A character can watch an opponent's weapon, wait for a route to open, deliberately ignore a provocation or protect a vulnerable partner. State which of these is happening before reducing the number of gestures. A motionless character with no readable attention target is merely inactive.

For an original R6 swordsman scene, keep the initial root settled while the head and torso establish the relevant threat. Let the first larger body change answer something visible in the other actor. This creates a cause for motion rather than a decorative cycle of swaying shoulders. The opponent's behavior must provide the cue; do not rely on the written script to explain an unseen reason.

Use a neutral stand-in first. If the performance only feels confident after adding a dramatic hat, cape or glowing weapon, inspect the body statement again. Approved costume and physical props can support character identity, but they should not supply all the meaning that the pose lacks.

## Distinguish deliberate waiting from unfinished animation

Write down what changes during the quiet interval. The change may be an eyeline, a tightening spatial relation, another actor's commitment or the audience discovering a new threat. If nothing changes, shortening or redesigning the interval may improve it. Long duration alone is not patient direction.

At the same time, do not add constant motion to prove that the animation is complete. Small repeated corrections can make an intended calm character look anxious or unstable. Compare a version with one clear attention change against a version with several minor adjustments. Ask which reads as an intentional choice and which looks like the rig is searching for a pose.

This is especially important for rigid R6. A tiny torso oscillation can move both shoulder lines and alter apparent balance. Test whether the chosen motion improves the statement from the final camera. Avoid creating flexible anatomy or special female rigs to recover a subtle expression that the approved geometry cannot support.

## Make the first commitment meaningful

When the restrained character finally acts, the route should answer the established problem. If the threat is on the left, a sudden rightward leap needs a visible reason. If the action is a feint, show what it invites from the opponent. If it is a counter, make the incoming commitment legible before the response.

The camera can help by preserving the relationship through the transition. A close-up may clarify attention, but the following view must reveal the action's space. Do not cut away at the only instant that proves how the character crossed the distance. Likewise, a dense accent should not hide an unexplained root jump.

## A focused direction exercise

Author two short alternatives with identical start and end positions: one patient response and one impulsive response. Keep the approved movement system untouched; these are cinematic performances. Use the same opponent cue so the difference comes from attention and commitment rather than different events.

Have a reviewer describe what each version's actor appears to believe about the opponent. Record the visible evidence they cite. If they merely describe costume or camera height, revise the body and attention staging. Accept only after a continuous export supports the intended reading and returns cleanly to current game state. No such export was produced in this source study, and Mizu remains a research reference rather than an automatically added roster character.
''',['S46','S47'],[19,20,25,46],['EjTIWhJ7gEE-s006-camera-reference-sheet.jpg'])

note(52,'Lord Shen borrows coordination instead of a generic attack list',r'''
## What the choreographer identifies

In Vincent Frei's interview, Rodolphe Guenoden says Lord Shen's movement drew on rhythmic gymnastics combined with sword fighting. He describes the goal as a distinct dangerous opponent rather than another Tai Lung. This is first-person production testimony, not a newly watched Shen fight. The original exercise below uses that distinction to develop a movement vocabulary without copying unsupported anatomy or inventing canonical abilities.

## Find an organizing contrast

A fighter's identity becomes clearer when their movement has a specific contrast. A character might appear composed before a sudden redirection, broad before a precise strike, or heavy in preparation but direct in travel. Choose a contrast that fits the approved character fiction. Do not begin by collecting ten impressive attacks with no common logic.

Write a movement sentence that includes both behavior and decision. For example: this fighter keeps the upper body composed while changing the angle from which the weapon threatens. That sentence is more useful than elegant or deadly because an animator can test whether the pose and route actually do it.

Then choose reference categories for different jobs. One source might explain balance, another the weapon path, and another the attitude of a turn. Keep those contributions separate. A reference montage should not imply that the finished character literally uses every fighting discipline represented in it.

## Translate coordination into available controls

The approved R6 body cannot reproduce a flexible torso, articulated knees or fine finger work. Preserve the intended coordination through root travel, torso orientation, whole-limb placement and camera scale. If the reference's defining action depends on anatomy the rig lacks, redesign the action or reject it as unsuitable for this implementation.

For a sword-bearing character, distinguish the body route from the blade route. A broad sweep may be generated by root rotation, arm motion or both. Document which component creates the important directional change. Otherwise cleanup can smooth one channel while destroying the relationship that made the action distinctive.

Physical weapon geometry can provide a clear line, but ordinary energy remains nonmesh. Do not add a large mesh arc to make a generic swing appear specialized. First prove that the body and weapon produce the intended contrast without that aid.

## Build a three-action grammar

Create three short proposals: an approach, a response and an exit. They should share the movement sentence while solving different problems. An approach establishes range; a response changes the opponent's options; an exit returns the actor to a meaningful position. If all three use the same spin and pose, the grammar is too narrow.

Use a plain environment and the same partner for the first comparison. Record which parts of the action are held constant and which change. This keeps costume, lighting and camera spectacle from disguising a lack of movement identity.

For each proposal, name a failure that would invalidate the intended character reading. A composed fighter should not jitter through several uncertain head turns. A precise fighter should not miss the visible contact while a flash covers it. A sudden redirection should not become an unmotivated teleport. These are concrete defects, not abstract quality scores.

## Review character difference rather than novelty alone

Compare the new proposals with an existing approved character's cinematic actions. Ask whether the two characters solve the same spatial problem differently. If the only differences are color, weapon size and sound, the movement vocabulary still needs work.

The source interview supports deliberate reference selection and character distinction. It does not prove that an R6 version has been successfully animated, that another character's move list is canonical, or that a named martial art guarantees quality. Acceptance requires a readable continuous export, current gameplay constraints and a documented reason why the chosen movement belongs to this character.
''',['S48'],[29,41,44,51])

note(53,'Early action tests expose costume and rig demands',r'''
## A production test with a clear purpose

Guenoden's Kung Fu Panda 2 interview describes thumbnail notes and some 2D action tests for animators. For Shen's tail, an early drawn test was translated into CG to help rigging understand the intended use. The relevant lesson is to test a required action before assuming a costume or rig can support it. No Shen footage, production rig or tail simulation was inspected in this session.

## Specify the action before requesting a feature

When a cinematic needs a cape, coat, weapon assembly or other physical accessory to move, describe the event it must communicate. Does it reveal a silhouette, clear an arm path, cover a transition or become an intentional obstacle? A vague request for more dynamic cloth gives technical art no useful acceptance target.

For SMASH, begin with the existing approved body and accessory rules. Do not treat an outside production's flexible anatomy as permission to change rigid R6. Matching catalog or UGC hair remains required. A physical costume element is different from an energy effect, and neither category automatically permits a new rig system.

Draw or pose the few extreme configurations that expose the demand. Include the action's widest silhouette, its closest contact with another body and its return state. The test should reveal collisions and visibility problems while revisions are still cheap. A beautiful idle preview is insufficient if the accessory fails during the actual shot.

## Separate three kinds of dependency

An accessory can be essential to the action, essential only to a particular camera composition, or decorative. Mark which applies. If it is essential to the action, its behavior must be available before final body animation. If it is a composition aid, verify whether a camera change would remove the dependency. If it is decorative, it should not delay proving the core performance.

For example, a coat that must clear a striking arm needs a defined pose relation. A coat that merely broadens the entrance silhouette needs a different test. A glow that hides a coat intersection is not a repair to either problem. Classifying the dependency prevents expensive polish from disguising an unresolved structural issue.

Keep the intended actor route fixed while testing the accessory. If every collision is solved by moving the actor somewhere else, the resulting scene may no longer satisfy the director's plan. Conversely, if the plan itself requires impossible geometry, revise it openly instead of insisting that the technical artist somehow make it work.

## An original early-test packet

Prepare three still poses and one rough continuous interval. Annotate the required silhouette, forbidden intersections, intended visible surface and end state. Include a diagnostic camera that reveals the parts hidden by the beauty shot. Clearly identify any stand-in geometry and any behavior that remains unimplemented.

Ask the reviewer to answer whether the existing asset can perform the action, whether a small approved adjustment is enough, or whether the shot needs redesign. Record the reason in terms of the demonstrated motion. Do not request a new tool or rig feature merely because it might be useful someday.

For a nonmesh effect, use the same discipline with formation, direction, visibility and cleanup as the test targets. A Forge preview must eventually be checked with the actual actor and camera. A successful isolated sparkle does not prove that the effect supports the cinematic action.

## Acceptance and handoff

The early test passes when it answers the specific dependency question and exposes remaining constraints. It does not need final materials or a polished environment. Its value is that body animation, camera and technical art can proceed with the same assumption.

This study proposes that packet; it does not claim to have built an accessory, tested Eclipse export or changed a game rig. Keep physical costume work, ordinary nonmesh energy and the explicit construct exception separately scoped. The final handoff should state what was demonstrated, what remains a placeholder and which current approved assets must remain unchanged.
''',['S48'],[8,10,14,42,52])

note(54,'Slayer introduces character through a social tableau',r'''
## The inspected entrance images

Arc System Works America's Slayer trailer samples at 7–10 seconds show a seated woman with a cup, a dark bat-like form and Slayer's broad coat silhouette. Samples at 16–18 emphasize a composed face and hand gesture. These are selected images from an edited reveal. They support a study of presentation choices, not a measured account of timing, dialogue, sound or every transformation between the frames.

## Introduce a relationship before an attack

An entrance can establish how a fighter behaves around another person before demonstrating combat power. The other person may be a partner, rival, attendant or witness, depending on approved character context. Give that person a visible task or attention target so they contribute to the scene rather than functioning as an empty decorative figure.

For an original SMASH introduction, choose one social relationship and one prop interaction that makes it concrete. A character might return a borrowed object, wait for a partner to finish, or deliberately interrupt a routine. The action should reveal attitude that can later contrast with the fight.

This is not a request to copy the trailer's tea setting or romantic framing onto unrelated heroes. Select a relationship that belongs to the character. If no such relationship is supported, use an environmental task instead. Specific behavior is useful; arbitrary borrowed imagery is not.

## Stage the secondary actor deliberately

Decide which actor owns attention at each point. The secondary actor can direct a gaze, continue a task or react to the entrance. Avoid giving both people equally large unrelated gestures. A shared scene needs an attention hierarchy even when neither actor is fighting.

Use a rough two-character layout with the final approximate camera distance. Check that the key prop and important body shapes remain distinguishable. A close crop that removes the prop's function can turn a specific interaction into a generic face shot. A wide crop that makes the gesture tiny may lose the attitude entirely.

In rigid R6, use broad head, torso and whole-arm decisions rather than relying on realistic fingers or facial subtleties. The same blocky body applies to female heroes. Approved catalog hair and costume identity should be retained, while the cinematic action remains separate from ordinary locomotion.

## Preserve the identity when combat begins

Write one statement that connects the entrance to the first combat action. A composed social performance might be followed by a decisive strike with little visible fuss. An impatient entrance might lead to a direct interruption. The connection should be an original character decision, not merely a transition from slow footage to fast footage.

If the first attack uses completely different posture and attitude without a reason, the entrance may feel like a disconnected advertisement. Review the settled entrance pose and the first committed combat pose together. Identify what changes and what remains recognizably the same.

Physical coat or prop movement can support the silhouette, but the body should remain understandable without decorative effects. Ordinary energy must stay within the current nonmesh policy. The source's rendering and deformation techniques are not evidence that the same implementation exists in Roblox.

## An acceptance exercise for a reveal scene

Make a rough entrance followed by a single clearly motivated action. Ask a reviewer to describe the actor's relationship to the other person and how that relationship connects to the action. Do not tell them the intended personality first.

If the answer depends entirely on costume, revise the behavior. If the secondary actor distracts from the entrance, reduce or redirect their activity. If the action loses the established identity, revise the transition rather than adding another title card. Accept only after the real export communicates the intended relationship and restores camera and game state correctly. This research provides sampled evidence and an original exercise; Slayer is not thereby approved for the roster.
''',['S49'],[17,20,35,46,51],['rQkOfw5XWeo-s006-entrance-sheet.jpg'])

note(55,'Slayer separates a strike silhouette from its graphic accent',r'''
## What the selected combat frames show

The Slayer trailer samples at 25–28 seconds show a forward body route, a bright contact accent and a tall recipient silhouette. At 51–55, wider combat images alternate with a close punch presentation and colored energy shapes. These sampled frames establish visual ingredients and framing changes, not exact hitstop, combo timing, damage or a recovered effect implementation.

## Assign each layer one job

For an original cinematic strike, separate the body route, physical contact, graphic direction and atmospheric residue. The body shows commitment. The physical relation shows what is struck. A graphic accent can emphasize a direction or event. Residue can show the space that has been disturbed. If all layers compete to be the main event, the viewer may see brightness without understanding the action.

Begin with the body and recipient in a neutral environment. Identify the attack's line and the recipient's readable response. Do not add effects until those two facts can be seen from the intended camera. A large accent is especially dangerous when it hides the only evidence of contact.

The current game distinguishes launch knockback from knockdown and has dated hold and recovery rules. A source trailer's cinematic presentation does not define those gameplay states. Keep the visual proposal and the control-state specification separate so a dramatic pose cannot silently extend an opponent lock.

## Plan the nonmesh formation around the camera

For ordinary energy, choose available nonmesh elements such as particles, beams, trails or a flipbook according to the visual job. A line-like accent may reinforce direction; a short burst may mark contact; a low-density residual layer may preserve depth. This is a design proposal, not a claim that a particular Forge preset or runtime API was verified.

Review the effect from both the intended camera and a diagnostic view. A convincing camera-facing shape can look like a detached sticker when the camera changes. Decide whether it belongs to the actor, the contact region or the world, and define how that relation changes through the event. Avoid leaving the attachment choice implicit.

Limit the brightest area to the part of the action that needs emphasis. If the actor becomes unreadable for the entire attack, the accent is replacing the performance. Shortening a layer, changing its placement or simplifying its shape can restore the information without reducing the scene to a weak visual impression.

## Make close presentation inherit the wide action

A close punch view should add attitude or force to a route already understood. Record how its actor orientation and contact direction relate to the previous wide view. If the edit reverses screen direction, provide enough information to make that change deliberate rather than confusing.

The close view may use a different composition, but it should not imply a different target or attack vector accidentally. Check the entry and exit states of the shot. The next wide view must receive the same event the close-up presented, even if the exact body pose is stylized for the camera.

## Compare passes with a concrete question

Export body-only, body plus primary accent, and the full proposed effect. Ask where the viewer identifies the attack direction, contact and result in each version. If the full version hides a fact that was clear in the simpler pass, identify the layer responsible and repair it.

Then inspect the actual export for interruption and cleanup. Trails should not remain after the actor is removed, and a camera-specific burst should not leak into ordinary play. These are required future tests, not completed work. The sampled trailer supports analysis of visible layers; it does not establish continuous rhythm, audio synchronization, source shaders or successful implementation in the current game.
''',['S49'],[8,10,15,39,42,49,54],['rQkOfw5XWeo-s006-strike-presentation-sheet.jpg','rQkOfw5XWeo-s006-cinematic-sheet.jpg'])

note(56,'A rigid leg needs an explicit ground contact assumption',r'''
## What was actually tested offline

An isolated mathematical experiment represented a leg as a rigid two-dimensional box, two study units tall and one deep. Five static rotations, from zero to sixty degrees, compared locking the underside center to ground with translating the lowest corner to ground. At every nonzero tested angle, center locking left a corner below the plane. Corner locking removed penetration in these cases but produced edge contact, not a flat sole. The diagram was inspected after generation.

This is not an imported R6 rig, a Motor6D test, a physics simulation or a continuous animation. The dimensions are study assumptions, not measurements of the live character. Its narrow result is useful because it exposes a mistaken contact assumption that can survive an otherwise tidy pose calculation.

## A planted point is not a planted surface

When Claude is told to keep a foot planted, it must identify what is being held: a marker, a corner, an edge or the whole underside. Those constraints are not interchangeable. A single point can remain at ground height while another part of the same rigid geometry penetrates the floor.

The source experiment shows that distinction without a camera hiding it. At thirty degrees, the center-lock case reaches a minimum height of minus0.25 study units. At sixty degrees it reaches approximately minus0.4330. Those numbers belong only to this box and rotation convention; they are not recommended tolerances for the game.

For a real authored pose, inspect the actual geometry and all relevant contact points. A leg's visual underside may not coincide with a convenient rig pivot. Costume additions, scaling and a sloped surface can change the required clearance. Reusing a generic marker without checking those facts can produce sliding or penetration that looks like poor animation even when the keys themselves are smooth.

## Choose the intended support state

A flat plant, an edge pivot, a traveling step and an airborne leg need different review criteria. Mark the support state over the authored timeline. If the pose intentionally rolls onto an edge, the root and torso should make that choice believable. If the intended state is flat, rotating the rigid leg through a large angle may be the wrong design.

R6 does not provide an articulated ankle to preserve a flat foot while independently leaning the lower leg. Preserve the rigid body contract. Consider a different torso angle, root route or action amplitude instead of inventing anatomy or scaling the limb to conceal the mismatch.

Do not automatically solve every clearance problem by lifting the entire character. That can remove penetration while creating floating, changing the intended contact height or breaking a paired interaction. A geometric clearance fix is only one part of the performance.

## Transfer the test into a useful authoring review

For a proposed kick, choose loaded stance, maximum extension and recovered stance. Record the support state and inspect the actual underside geometry from a diagnostic camera. Then examine the intervals between those poses in a continuous export. Static passes cannot prove that interpolation remains clear of the floor or that the support point changes smoothly.

If the defect appears only between keys, inspect the path rather than adding more random keys. If a selected contact corner changes, check the transition explicitly; choosing whichever point is lowest independently at every frame can introduce a discontinuity. If the root must move, verify the partner contact and final camera again.

## Honest acceptance and remaining work

The offline assertions passed: all five corner-lock examples had zero minimum height within numerical tolerance, and all four nonzero center-lock examples penetrated the ground. These are geometric results only. No balance, weight, gravity, appeal, exported animation or runtime behavior was tested.

The next meaningful step is an isolated authored R6 interval using the actual approved rig and a declared support state, followed by diagnostic and intended-camera exports. Preserve approved locomotion, current combat behavior and Eclipse/Forge responsibilities. This experiment should improve the question Claude asks about a planted foot; it must not be presented as proof that the game's footwork has been repaired.
''',['S50'],[5,29,34,44,45],['session006-rigid-leg-support-proxy.png'])

lookup={s['id']:s for s in sources}
for n in notes:
    path=L/f"{n['n']:02d} {n['title']}.md"
    if path.exists():raise RuntimeError('Refuse overwrite '+str(path))
    text='---\ntitle: '+json.dumps(n['title'])+'\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, source-study]\n---\n\n# '+n['title']+'\n\n'+n['body']+'\n\n## Sources and local evidence\n\n'
    for sid in n['sources']:
        s=lookup[sid];text+=f"- [{s['title']}]({s['url']}) — {s['state']}.\n"
    for f in n['sheets']:text+=f'- [Inspected visual evidence](Media/{quote(f)})\n'
    if any(s in ['S47','S49'] for s in n['sources']):text+='- [Exact sample records](Records/session006-video-samples.json)\n'
    text+='\nRelated:\n\n'
    for peer in n['peers']:
        candidates=list(L.glob(f'{peer:02d} *.md'))
        if not candidates:
            future=next(x for x in notes if x['n']==peer);f=f"{peer:02d} {future['title']}.md"
        else:f=candidates[0].name
        text+=f'- [{f[3:-3]}]({quote(f)})\n'
    text+='- [Lane index](INDEX.md)\n';path.write_text(text,encoding='utf-8')
index=L/'INDEX.md';text=index.read_text(encoding='utf-8')+'\n\n## Session 006 — filmed reference and character movement languages\n\nSeven studies add Netflix stunt-to-animation comparisons, restrained character direction, a primary fight choreographer account, Slayer presentation and an isolated mathematical support-contact experiment. The proxy experiment is not a live R6 animation test.\n\n'
for n in notes:text+=f"- [{n['title']}]({quote(f'{n['n']:02d} '+n['title']+'.md')})\n"
text+='- [Session 006 evidence and limits](Session%20006%20evidence.md)\n';index.write_text(text,encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'))
ledger['sources'].extend(sources);(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session006-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(session_start_utc='2026-10-25T12:01:09Z',sources=sources,new_primary_written_bodies=2,reused_creator_body=0,limits=['No continuous playback','No audio review','No live R6 animation test','Static rigid-box experiment does not prove believable support'],unavailable=[dict(url='https://www.youtube.com/watch?v=F0O6yorYfUA',result='Video format returned403; no video saved or claimed reviewed'),dict(url='https://www.guiltygear.com/ggst/en/character/sly/',result='403; no body used'),dict(url='https://en.bandainamcoent.eu/guilty-gear/news/the-laidback-dandy-vampire-slayer-joins-the-guilty-gear-strive-roster',result='Fetch timeout; not used')],tool_failures=['Initial requested download-script filename absent; located correct previous helper script','Initial media script tried to stat unavailable second download; fixed selection and retained successful first file','Support diagram scale reduced and zero-angle corner tie made deterministic before final inspection'])
(R/'session006-sources.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps([dict(n=n['n'],words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",n['body']))) for n in notes],indent=2))
