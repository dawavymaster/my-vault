from pathlib import Path
from urllib.parse import quote
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
sources=[
 dict(id='S51',title='THE LINE director account of Warframe 1999',url='https://thelinestudio.com/blog/the-line-releases-new-anime-inspired-cinematic-promoting-warframe-1999-update',state='Primary studio body read, lines16–25; no audio',kind='written primary'),
 dict(id='S52',title='THE LINE The Hex project overview',url='https://thelinestudio.com/work/the-hex-warframe-1999-animated-prologue',state='Primary studio overview and credits read, lines38–50; initial timeout recovered',kind='written primary'),
 dict(id='S53',title='THE LINE Quincy and Amir animation breakdown',url='https://www.youtube.com/watch?v=ohDdackUz-g',state='Creator description read; two contact sheets inspected, no continuous or audio review',kind='creator breakdown'),
 dict(id='S54',title='THE LINE Aoi animation breakdown',url='https://www.youtube.com/watch?v=n1S4KysXcE4',state='Creator description read; two contact sheets inspected, no continuous or audio review',kind='creator breakdown'),
 dict(id='S55',title='PlayWarframe The Hex finished animated prologue',url='https://www.youtube.com/watch?v=6McCtGP5wiY',state='Existing downloaded reference reused; three new contact sheets inspected; no continuous or audio review',kind='finished reference reuse')]
notes=[]
def note(n,title,body,ids,peers,sheets=[]):notes.append(dict(n=n,title=title,body=body.strip(),sources=ids,peers=peers,sheets=sheets))
note(58,'Direct the relationship before assigning the combat archetype',r'''
## Bounded source anchor

THE LINE's project overview says The Hex emphasizes relationships among people carrying histories and mistrust. Its accompanying director account describes researching the wider game stories to understand those people. This supports a character-first development method; it does not establish a universal trailer formula or prove what an unfamiliar viewer understood. The following SMASH exercise is original and has not been animated or audience-tested.

## The problem a polished attack can leave unresolved

A roster introduction can demonstrate strength, speed and a colorful power while revealing almost nothing about the person using them. Giving every hero a confident entrance followed by a stronger attack makes them interchangeable even if their props differ. The missing variable is often whom they are responding to and what they want that person to believe.

Start an episode with a relationship sentence, not a list of powers. A proposed Wolverine scene might say: he distrusts the partner's elaborate plan but will expose himself to protect that partner. An Iron Man counterpart might say: he uses showmanship to keep others from noticing his uncertainty. These are proposed directions for a particular scene, not newly verified canon or approved movesets. Check the relevant character record before treating the interpretation as authoritative.

Now choose a concrete visual disagreement. One actor points toward a clear route. The other watches an obstructed doorway. A threat arrives from the doorway. The disagreement has a visible object and can change the next action without dialogue. If the disagreement exists only in the prompt, neither expensive lighting nor stronger camera shake will make it legible.

## Author one cooperative action with incompatible intentions

Build a rough three-part scene: approach, interrupted cooperation and consequence. In the approach, establish both attention targets in one view. During cooperation, assign the same practical objective but different preferred methods. In the consequence, show whether either actor changes their behavior toward the other. The relationship should leave a visible difference at the end, even if it remains unresolved.

Use a neutral environment and approved blocky R6 characters. Keep the source of each movement clear: root placement establishes distance, torso orientation expresses commitment, head orientation specifies attention, and the rigid arms carry readable gestures. Do not solve a subtle acting problem by adding facial controls, articulated fingers or a new body shape that the actual rig lacks.

For a rough forty-second director exercise, divide the scene by information rather than equal time slices. The opening must let the viewer locate the disagreement. The interruption must reveal why that disagreement matters. The action must expose a choice. The final interval must make the consequence visible before a logo or next shot takes over. Exact durations remain authoring choices until the rough export demonstrates how long comprehension takes.

## Keep the performance specific during refinement

Ask Claude to write an intention for each actor at each major pose. A label such as angry is too broad; refuse the offered route while monitoring the partner's blind side gives the animator a task. When a pose changes, require a visible cue or an internally consistent continuation. Random head turns to maintain activity destroy the relationship because attention stops belonging to a decision.

Review the scene with effects and music absent. This is a proposed diagnostic export, not a claim that the final scene should be silent. A viewer should identify who proposed the plan, who resisted it, and who changed their action. If those questions cannot be answered, repair the setup or the reaction before polishing the strike.

## Acceptance and failure diagnosis

The acceptance artifact is a short event map beside the actual rough export. Each event names an actor, attention target, action and changed circumstance. It should contain a meaningful relationship observation that cannot be swapped unchanged onto every roster member. Rejection conditions include two actors presenting to the camera instead of each other, unexplained synchronized reactions, and a final pose that restores the opening situation without acknowledging what happened.

This procedure changes direction and authoring priorities only. It does not authorize new holds, throws, damage, roster additions or locomotion. Current combat exceptions must be checked independently. The creative win is a scene that makes a character choice visible using the permitted rig, not a larger collection of attractive but interchangeable attacks.
''',['S51','S52'],[14,19,41,57,62])
note(59,'Translate a difficult glance into a readable R6 attention change',r'''
## Bounded source anchor

THE LINE identifies tension between Quincy and Amir and reports repeated work on a slow pupil movement. Its breakdown visibly labels animatic, rough, tiedown, effects, clean-and-colour and final stages. Samples at24.2–26.2seconds emphasize an eye behind glasses;26.6–27.4 place an aiming device before the other face. These are selected images, not a measurement of continuous gaze timing. The R6 translation below is an original proposed exercise.

## Preserve the decision rather than copying the anatomy

The useful problem is not how to reproduce an animated pupil on a rig that may have a static face. It is how to communicate that a person notices something, evaluates it and responds while continuing another task. A literal face imitation can consume the entire production effort without improving the actual game's performance.

Define three spatial targets: the immediate threat, the teammate and the intended route. Place them in a simple scene where the camera can distinguish each direction. Give the performer an initial commitment to one target. The second target earns attention through a visible event. The final target determines the next action. Without these concrete locations, a head turn is merely decorative motion.

Use head rotation as the smallest available signal, torso rotation as a stronger commitment and root relocation as a costly decision. Do not move all three together by default. A suspicious actor can look toward the teammate while the torso remains responsible for the threat. A fully reassured actor can subsequently turn the torso or change their route. This hierarchy uses rigid R6 parts without inventing a neck deformation or additional facial machinery.

## The scene must give the glance something to mean

Prepare two variants of a proposed encounter. In one, the teammate's gesture is helpful but ambiguous. In the other, it clearly points to danger. Keep staging and actor positions fixed so the difference lies in the cue and response. Ask a reviewer what the performer noticed and what changed. Do not give the reviewer the intention sentence first; that would test agreement with the prompt rather than the export's clarity.

A useful rough performance could hold the weapon orientation steady while the head redirects briefly, then bring the torso toward the confirmed target. The weapon is a physical prop and may be a mesh; the ordinary energy accent remains under the nonmesh policy. The existence of a weapon in a reference does not approve a new weapon or ability for a SMASH character.

If an arm intersects the face during the cue, adjust the camera or the approved pose. Do not hide the interruption behind a bright effect and call the glance subtle. The audience must have an opportunity to see the signal. Conversely, a huge torso swing can overstate a small social suspicion and make the character appear distracted or unstable.

## Diagnose twitchiness by attention ownership

An AI animator may produce several alternating head corrections because it interprets alive as constantly moving. Draw the intended target trajectory before adding keys. If the attention target is stationary, repeated reversals need an explicit motivation. Remove corrections that neither acquire a new target nor settle an overshoot intentionally.

Review a continuous export from the final camera and a diagnostic view showing target markers. The final camera answers whether the attention change reads. The diagnostic view answers whether the pose actually points toward the intended location. Passing one does not guarantee the other: a mechanically accurate look can be invisible behind the head, while a visually convincing cheatsheet pose can contradict the next shot.

## Acceptance packet

Deliver the cue, the target locations, the three major poses and the actual exported interval. Record which parts move first and why; treat proposed timing as editable until the continuous result is inspected. Preserve approved locomotion rather than replacing its idle with an unreviewed acting loop. Catalog hair must remain the approved asset and should not become a fabricated secondary rig.

Reject a version if the reviewer cannot identify the attention target, if unrelated micro-movements compete with the cue, or if the next shot implies the character looked somewhere else. No performance was authored in this research session. The creator's difficulty is evidence that a small decision can deserve iteration, not evidence that the described R6 adaptation already works.
''',['S53'],[17,19,20,25,60],['ohDdackUz-g-s007-acting-sheet.jpg','ohDdackUz-g-s007-late-process-sheet.jpg'])
note(60,'Compare one shot across production stages without confusing their timelines',r'''
## Bounded source anchor

Both inspected THE LINE breakdowns present successive production stages of short shot groups. The acting breakdown repeats close compositions under different stage labels. Aoi's breakdown contains rough, tiedown, effect and final samples of related surrounding figures and hand framing. The video timeline therefore describes a presentation of work, not one uninterrupted fictional event. No frame-accurate cross-stage alignment was performed here.

## A common reference-study mistake

When an assistant samples a breakdown every two seconds, it may conclude that a character performs the same action repeatedly. It can also mistake a rough drawing for a final visual choice or count multiple stage versions as independent choreography. That produces false timing rules and bloated evidence claims before animation even begins.

Separate three clocks in the study record: the published video's timestamp, the depicted shot's own time and the production stage. Only the first is directly available from a simple frame extraction. A matched pose does not prove the other two align. A held drawing may span several published frames, and a breakdown edit can speed, pause or rearrange stages for explanation.

Give every sampled image a shot identity where it can be established, plus a confidence note. Unknown is an acceptable label. Do not force two similar close-ups into correspondence merely because both contain a face. Require stable features such as the same prop occlusion, action orientation, actor arrangement and moment within the gesture.

## Build a small stage comparison for an authored R6 shot

Use one approved rig and one camera sequence. Save a rough pose export, a revised performance export and a lighting/effects export with the same shot identifier. Record source range, frame rate and any intentional retiming. Keep enough handles before and after the main action to reveal changes at shot boundaries.

For a proposed shared-target glance, compare attention acquisition, commitment and release across all versions. The performance version should clarify the relationship while preserving the approved event. The effects version should preserve the body decision. If the final composition changes the interpretation, record it as a direction change requiring review rather than silently treating it as polish.

Eclipse remains the primary animation and camera authoring path. Blender may support approved interchange or modeling work, but a Blender preview does not prove an Eclipse export. Forge cues should refer to semantic events with explicit times in the current version. A cue copied from a previous timing revision can be numerically valid and dramatically wrong.

## Review differences with a reason

Create a comparison table containing the event, what changed, why it changed and what must remain. For example, the head begins its attention shift earlier because the teammate's cue previously passed unnoticed; the weapon's aim direction must remain fixed until the threat is resolved. This is more actionable than telling Claude to improve smoothness.

Keep a rejected version when it documents a useful failure. A body-only take that reads clearly may be more informative than the latest polished take whose bloom hides the gaze. Compare the same event at the same authored time before diagnosing curves. Otherwise a timing mismatch can masquerade as a pose mismatch.

Source-inspired technique does not require recreating every studio stage or department. A small project can combine roles while retaining separate decisions. The key is that a review can isolate staging, performance and presentation rather than changing all three and losing the cause of the improvement.

## Acceptance and evidence limits

Acceptance requires the actual exported versions, a documented time mapping and a reviewer able to identify the intended cue in each. Confirm that the camera enters and exits from valid states, that a skipped sequence resets presentation, and that current gameplay rules remain independent of the cinematic timeline. Those are proposed tests; none ran during this source study.

Reject claims of source frame timing if they were inferred from a stage montage. Reject claims of finished quality from a rough label. Reject claims of tool compatibility based only on a successful offline render. The deliverable should make it easy for Claude to distinguish an observed reference image, an interpretation and an executed authoring result. That distinction saves rework and makes critique specific.
''',['S53','S54'],[10,12,15,24,50,59,61],['ohDdackUz-g-s007-acting-sheet.jpg','n1S4KysXcE4-s007-breakdown-sheet.jpg'])
note(61,'A surrounding camera move must establish threat and preserve orientation',r'''
## Bounded source anchor

THE LINE describes Aoi's shot as a rotating camera presentation of her being surrounded while using magnetic power. Selected breakdown images show a small central performer among larger surrounding bodies, a foreground hand and a later face close-up. The creator account supports the intended camera idea; sampled stills alone do not measure its path, speed or uninterrupted continuity. This study addresses staging rather than recreating the earlier atlas's hand-effect analysis.

## What must the audience know before the camera moves

An orbit is useful when it reveals a relationship that a single angle cannot. For a surrounded character, those relationships include the number of threat directions, a possible escape route and the performer's attitude toward the enclosure. Rotating merely because the shot is cinematic can conceal the very situation the scene needs to explain.

Place the performer, threat groups and a stable environmental landmark in a top-down sketch. Mark an opening in the enclosure if escape remains relevant. Assign each group a visual role: nearest obstruction, far pressure or approaching reinforcement. Avoid an evenly spaced ring of identical actors unless that artificial order is intentional. A perfect circle often reads as a choreographed display rather than a changing problem.

Choose the opening camera angle so the foreground does not hide the performer entirely. Choose the ending angle because it reveals a decision or consequence. The path between them should preserve at least one understandable spatial reference. A pillar, doorway or ground pattern can carry orientation while actor silhouettes cross in front of it.

## R6 exercise with honest limitations

Prepare a proposed isolated scene containing one approved blocky R6 performer and three threat positions. Begin with one blocked route and one visible alternative. The performer considers the alternative, then commits to a different answer. This creates a reason for the camera to reveal more of the enclosure.

Keep the rig's head, torso and arms sufficient to communicate attitude. A calm performer may retain a compact stance while the environment carries the threat. A worried performer may redistribute attention and turn more of the body before committing. Do not force a female character into a different body type or invent flexible fingers to mimic the source hand. The adaptation needs its own readable silhouette.

If an approved power does not lift targets, the surrounding arrangement must not imply new immobilization. Use authorized participants and existing gameplay semantics. A cinematic design exercise cannot introduce anchoring or a hidden hold simply because the reference suspends opponents. Current named combat exceptions are specific and must be checked in the implementation context.

## Camera and actor revisions must remain separate

Export a fixed-camera rough version first. If the enclosure is unreadable there, an orbit may make it worse. Then test the planned camera with the same actor action. Compare which threat becomes visible, which becomes hidden and what information is lost at each crossing. A foreground silhouette can provide depth but becomes a problem when it blocks the decisive gesture.

If the camera crosses an action axis, use the environment and a visible transition to support reorientation. Do not rely on a cut to a close-up to repair every spatial ambiguity. The next shot must still agree about who faces whom and where the escape route lies. A beautiful reverse angle can silently swap the apparent attacker and receiver directions.

## Acceptance questions that catch decorative motion

Ask an unfamiliar reviewer to identify the enclosed actor, the nearest threat and the chosen response after the rough cut. Ask again after removing any arrow overlays or explanatory labels. If the answers depend on a diagram, the shot itself needs clearer staging.

Reject versions where the camera motion exceeds the actor decision in importance, where all threats merge into one dark mass, or where the final angle reveals no new information. Check the final viewport and the actual target presentation rather than judging only a large desktop render. A motion comfort review and continuous playback remain required; stills cannot certify either. No camera path or game sequence was authored in this session.
''',['S54'],[3,16,17,18,36,60],['n1S4KysXcE4-s007-breakdown-sheet.jpg','n1S4KysXcE4-s007-layout-sheet.jpg'])
note(62,'Intercut personal context only when it changes the present action',r'''
## Bounded source anchor

New samples from the existing Hex file show magenta domestic or reflective compositions at11.3–19.3seconds, contrasting with green combat imagery. At43.3–47.3, a hand insert and a blue-lit two-person setting appear. The studio account emphasizes character histories. These observations support studying contrasting contexts, but the sampled images and unread audio do not establish every scene's chronology or exact dialogue meaning.

## Avoid inventing a flashback from a color change

Different lighting is not proof of a past event. A scene can change location, emotional perspective or narrative time. When the source is only sampled, label the contrast visually and keep the chronology uncertain. This prevents a false interpretation from becoming a rigid instruction in the knowledge base.

For an original SMASH cinematic, explicitly decide whether an insert is a memory, a concurrent event, an imagined outcome or a metaphor. The audience needs a cue appropriate to that choice. If chronology is intentionally ambiguous, specify what must remain clear despite the ambiguity. Usually the present character's emotional or tactical decision still needs to be understandable.

Choose the insert because it changes the next action. A proposed Wolverine sequence could contrast a raised weapon with a remembered protective gesture, then show restraint in the present. This is a scene pitch, not a canonical event. A proposed Iron Man sequence could connect a control failure to an earlier promise, making a risky manual intervention emotionally intelligible. Verify character facts separately before any final production.

## Design the visual bridge before decorating the insert

Select one shape or action that can connect the contexts: a hand closing, a doorway silhouette, a face looking toward a specific side, or a prop being released. The repeated element gives the editor a clear transition. Matching every color and composition is unnecessary and may obscure the difference between the two situations.

Build the present action without the insert. Identify the precise question the audience asks at that point. Then add the shortest context that changes the answer. If the scene works identically after removing the insert, the insert may be attractive backstory with no current dramatic function. It could belong in a different trailer or character introduction.

Keep production requirements explicit. An insert requiring a new environment, a new costume and several props may be expensive relative to its informational value. A close physical action on an existing set can sometimes convey the same relationship more directly. This is a design choice, not a blanket instruction to avoid ambitious shots.

## Preserve body continuity through the editorial interruption

Record the last present-tense pose before the insert and the first pose after it. The elapsed fictional time may be longer or shorter than the insert duration, but it must be deliberate. A character should not teleport into a completed strike unless the edit clearly intends that omission. The next shot must preserve weapon side, opponent location and relevant contact state.

For rigid R6, use the pose before the insert to state intention and the pose after it to show a changed commitment. Avoid using a new facial deformation as the only evidence of reconsideration. Root placement, torso angle, head target and arm readiness can provide observable differences while maintaining the approved rig.

## Acceptance and repair

Review two rough cuts, one with the insert and one without, using the same surrounding action. Ask what changed in the character's decision. If viewers describe only a cool color change, strengthen the relation between the insert and the subsequent choice. If they misunderstand chronology unintentionally, clarify the transition or reduce the competing information.

No source dialogue, music synchronization or continuous action was reviewed here. A final cut still requires listening, continuous inspection and a test of subtitle readability where dialogue exists. Keep approved subtitle styling and current combat semantics. The exercise should help Claude construct a motivated editorial interruption, not justify arbitrary memory montages or invent character history to fill duration.
''',['S51','S55'],[1,15,16,19,25,58,64],['6McCtGP5wiY-s007-ensemble-sheet.jpg','6McCtGP5wiY-s007-different-attitudes-sheet.jpg'])
note(63,'A display of control can end with an unresolved personal reaction',r'''
## Bounded source anchor

The Aoi breakdown's clean-and-colour samples27–29seconds and final samples33–34 emphasize a face after the surrounding-body and hand imagery; a tear-like cheek mark is visible. This is a visual observation, not a diagnosis of the character's feelings. THE LINE's relationship-focused account supports asking what the action means to the person. The exercise below proposes a way to author that question in rigid R6.

## Do not equate successful action with emotional resolution

A character can solve an immediate threat and still be unsettled by the method, the cost or another person's reaction. If every successful attack ends in the same confident pose, the scene discards an opportunity to distinguish characters. Conversely, adding sadness to every aftermath becomes another repeated formula.

Write two outcomes separately: the practical outcome and the personal outcome. A proposed encounter may end with the route cleared while trust remains damaged. Another may leave the target standing but establish that the hero protected a bystander. The next shot should reveal the outcome that matters to the story rather than automatically displaying the largest remaining effect.

Choose one observable action that expresses the personal consequence. The performer might look toward an ally who does not return the look, lower a weapon before the expected celebration, or turn away from the opening they just created. These are specific staging ideas, not confirmed behavior of any named character. Character research must justify the selected choice before final production.

## Translate emotion into available body decisions

Rigid R6 does not need new facial anatomy to hold an unresolved reaction. Use a clear attention target, a meaningful change in arm readiness and a deliberate root position. The same head angle can communicate different things depending on what the character is looking at; therefore the environment and partner staging are part of the acting.

Avoid generalized trembling as a substitute for feeling. Repeated tiny offsets can look like an unstable animation blend and may contradict a character whose defining quality is control. A single aborted gesture can be more legible: the arm begins to reach toward someone, stops because of their visible response, and settles into a different pose. The cue and interruption must be present in the shot.

Keep ordinary nonmesh effects subordinate to the reaction. The effect may clear enough space for the face or torso to become the new focus, but this study does not prescribe a Forge implementation. Parent research covers effect formation and spatial limits. Here the director's responsibility is to say which information must become visible and when it replaces the action spectacle.

## Give aftermath time for a change, not empty duration

An unhurried ending contains a sequence of thought made visible: perceive the result, recognize its significance, choose what to do next. Not every scene needs three separate shots. A held composition can contain all three if the body and partner response support them.

Build a rough take with the aftermath and another ending immediately after the action. Compare what each version tells the viewer about the performer. If the extended version communicates nothing additional, identify the missing cue rather than stretching the hold. If the shorter version removes the intended consequence, the longer duration has a defensible purpose.

## Acceptance and boundaries

The review packet should name the practical result, the unresolved personal question and the visible action that carries it. Ask a viewer to describe the change without being told an emotion label. They need not choose the exact adjective, but should understand the relation between the action and the reaction.

Reject a version where a glow hides the acting, a reaction begins before its cause is perceptible, or the ending resets every actor to a generic idle. Preserve the approved locomotion state when returning control; a cinematic settle must not silently replace it. No authored take, audio review or interruption execution was performed here. The reference suggests an acting problem worth solving, not a demonstrated solution for the current SMASH rig.
''',['S52','S54'],[2,19,20,25,51,57,61],['n1S4KysXcE4-s007-layout-sheet.jpg'])
note(64,'An ensemble trailer needs a shared situation around its individual moments',r'''
## Bounded source anchor

In newly sampled Hex images,7.3seconds places a small group inside a large damaged interior, while93.3seconds shows multiple figures together among debris. Other samples isolate faces, paired relationships and combat poses. These stills establish a variety of shot scales and arrangements; they do not certify the full edit's rhythm. The studio overview explicitly prioritizes relationships. This original exercise focuses on how a trailer can connect individual moments to a shared situation.

## The failure of a sequence of unrelated hero cards

A trailer can introduce many characters yet fail to explain why they belong in one game or scene. If each receives an entrance, an attack and a title in isolation, the viewer may remember fragments without understanding the shared pressure. Adding more names makes that structural problem worse.

Begin by stating one common situation that every featured character affects. A locked route, an approaching threat or an unstable alliance is more useful than the abstract promise that the game is epic. The situation does not need to reveal the entire plot. It needs to make the individual moments contribute to a question the audience can follow.

Choose an opening group composition that makes the relationship visible. Who stands apart? Who controls the route? Who watches the others? The closing group composition should answer or complicate at least one of those observations. The camera need not return to exactly the same position, but a meaningful comparison should remain possible.

## Build individual beats as changes to the shared problem

For a proposed four-character trailer, assign each beat a different job. One reveals the threat, one misjudges it, one changes the available route, and one exposes the cost of the solution. These are editorial functions, not permanent character archetypes. A character's specific method and attitude must come from approved research and current design.

Keep a compact beat ledger with the shared situation before and after each individual moment. If neither changes, ask whether the moment supplies essential character information. If it supplies neither, remove or relocate it. This prevents a long trailer from becoming a checklist of effects that all announce the same fact.

Use transitions that carry something between beats: an eyeline, a traveling prop, a visible consequence or a shared environmental landmark. A bright flash can hide a cut, but it cannot by itself explain a new location. The authored export must preserve enough orientation that the audience can understand how the individual intervention matters.

## Direct the ensemble in rigid R6

Place characters at distinct depths and orientations before adding expressive gestures. R6 silhouettes can become repetitive when everyone faces the same direction with arms at the same height. Vary stance and attention according to role in the situation, while retaining approved proportions and locomotion conventions.

At the closing tableau, give each actor a reason for their final pose. One may monitor the cleared route; another may check a partner; another may remain focused on the unresolved threat. Avoid evenly spaced victory poses that erase the preceding relationships. A group arrangement can be visually orderly while still containing disagreement.

Do not confuse a cinematic target with a multiplayer match's actual control rules. Trailer staging may need isolated actors, but implementation must preserve current combat behavior and interruption outcomes. New candidate characters remain research leads until approved. The scene should not advertise a mechanic or roster member as present unless it actually exists or is explicitly labeled planned.

## Acceptance and remaining evidence

Review the rough trailer without title cards. Ask what situation connects the featured characters and what changed by the end. Then add the titles and sound to support that understanding. If titles are doing all the explanatory work, strengthen the action relationships first.

Check continuous timing and audio separately in the actual delivery format. The seven contact sheets in this session cannot establish musical pacing, pause length or motion comfort. The acceptance artifact should include the rough cut, the beat ledger and a truthful list of implemented versus proposed content. A trailer succeeds when individual moments accumulate into a clear promise, not when every character receives the same amount of screen time.
''',['S52','S55'],[1,12,23,32,57,58,62],['6McCtGP5wiY-s007-ensemble-sheet.jpg','6McCtGP5wiY-s007-aftermath-sheet.jpg'])

lookup={s['id']:s for s in sources}
for n in notes:
 p=L/f"{n['n']:02d} {n['title']}.md"
 if p.exists():raise RuntimeError('Refuse overwrite '+str(p))
 t='---\ntitle: '+json.dumps(n['title'])+'\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, source-study]\n---\n\n# '+n['title']+'\n\n'+n['body']+'\n\n## Sources and local evidence\n\n'
 for sid in n['sources']:
  s=lookup[sid];t+=f"- [{s['title']}]({s['url']}) — {s['state']}.\n"
 for f in n['sheets']:t+=f'- [Inspected contact sheet](Media/{quote(f)})\n'
 t+='- [Sample and provenance records](Records/session007-video-samples.json)\n\nRelated:\n\n'
 for peer in n['peers']:
  found=list(L.glob(f'{peer:02d} *.md'))
  f=found[0].name if found else f"{peer:02d} "+next(x['title'] for x in notes if x['n']==peer)+'.md'
  t+=f'- [{f[3:-3]}]({quote(f)})\n'
 t+='- [Lane index](INDEX.md)\n';p.write_text(t,encoding='utf-8')
t=(L/'INDEX.md').read_text(encoding='utf-8')+'\n\n## Session 007 — relationship-led anime cinematic direction\n\nSeven studies use creator breakdowns and targeted reuse of the finished Hex prologue to examine character relationships, R6 attention, stage comparisons, surrounding-camera staging, contextual inserts, aftermath and ensemble trailers. No continuous playback, audio listening or implementation tests are claimed.\n\n'
for n in notes:t+=f"- [{n['title']}]({quote(f'{n['n']:02d} '+n['title']+'.md')})\n"
t+='- [Session 007 evidence and limits](Session%20007%20evidence.md)\n';(L/'INDEX.md').write_text(t,encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'));ledger['sources'].extend(sources);(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session007-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session007-sources.json').write_text(json.dumps(dict(start_utc='2026-10-25T12:30:27Z',sources=sources,new_primary_written_bodies=2,creator_video_descriptions_read=2,reused_finished_video=1,limits=['Selected stills only','No continuous playback','No audio review','No authored R6 or runtime experiment','Breakdown footage repeats shot stages; its timeline is not fictional action time'],tool_failures=['Initial oversized search output truncated; not used as body evidence','Initial project page web fetch timed out; recovered via HTTP and later web open','YouTube web opens failed; creator descriptions obtained through downloaded metadata','BeautifulSoup unavailable; used standard-library text extraction, no installation']),indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps([dict(n=n['n'],words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",n['body']))) for n in notes],indent=2))
