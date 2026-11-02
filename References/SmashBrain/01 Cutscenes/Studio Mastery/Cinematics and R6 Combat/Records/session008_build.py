from pathlib import Path
from urllib.parse import quote
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
sources=[
 dict(id='S57',title='Capcom director account of Rashid design and movement',url='https://blog.playstation.com/2023/07/05/rashid-soars-into-street-fighter-6-on-july-24/',state='Primary Capcom-authored body read, lines56–77; historical2023 design account',kind='written primary'),
 dict(id='S58',title='Capcom Rashid reveal and move descriptions',url='https://news.capcomusa.com/2023/07/06/rashid-flies-into-street-fighter-6-on-july-24/',state='Primary publisher body read, lines8–22; substantial overlap with S57, not independent corroborating research',kind='written primary overlapping'),
 dict(id='S59',title='Street Fighter official Rashid gameplay trailer',url='https://www.youtube.com/watch?v=yP0zYYpE5_o',state='Official video-only source downloaded; five contact sheets inspected, no continuous/audio review',kind='finished gameplay and cinematic trailer'),
 dict(id='S60',title='Capcom issued WIT collaboration animation announcement',url='https://prtimes.jp/main/html/rd/p/000004105.000013450.html',state='Capcom-issued Japanese release read, lines25–47; WIT attribution and collaboration context only',kind='written primary'),
 dict(id='S61',title='Street Fighter official Yor and Chun-Li collaboration anime',url='https://www.youtube.com/watch?v=-VJMHCs45NE',state='Official video-only source downloaded; five contact sheets inspected, no continuous/audio review',kind='finished anime promotional short')]
notes=[]
def note(n,title,body,ids,peers,sheets=[]):notes.append(dict(n=n,title=title,body=body.strip(),sources=ids,peers=peers,sheets=sheets))
note(66,'Rashid builds movement identity before an attack connects',r'''
## Bounded source anchor

Capcom's director account links Rashid to parkour, nimble approaches and wind-assisted movement, with costume details chosen to reinforce that identity. The official reveal includes environment traversal before side-view combat. This is a historical character-design account and sampled promotional footage, not current balance guidance or proof that its motion can be copied directly into R6.

## Describe how a character solves distance

A fighter's identity can begin before the hit pose. Two characters may use the same attack category while approaching it differently: one commits through an obstacle, another redirects around it, and another waits for the opponent to expose a route. The approach determines how the audience reads the eventual strike. A generic run followed by a signature effect often leaves that distinction unexplored.

For an original cinematic study, choose a character already supported by the vault and state a distance-solving sentence. Examples include conserving forward commitment until the target moves, or taking an indirect route to arrive above a threat. These are direction options, not a new move list. Check character knowledge and approved mechanics before selecting one.

Map the route as three meaningful positions: where the performer recognizes the problem, where they commit to a solution and where they can recover. The route should explain why the strike begins from its eventual orientation. If the approach leaves the character facing away with no time to turn, the authoring problem already exists before any animation polish.

## R6 adaptation begins with a route and silhouette

Use the approved blocky rig. Keep its physical proportions and rigid limbs. First place the root route and three major body orientations with effects absent. The route answers where the performer travels; the torso and limb poses answer what they are doing there. Avoid changing the route and every pose simultaneously because that hides the cause of a readability improvement.

An airborne route does not automatically justify a double jump, a new flight state or a gameplay dash. A cinematic research exercise can compare visual trajectories without authorizing mechanics. Preserve the existing movement pack and flying locomotion. When implementing a scene later, name whether motion is authored presentation, existing movement behavior or an explicitly approved ability.

Cloth, hair and accessories may reinforce movement, but they cannot supply the missing body action. The reference's production discussion includes hair and fabric work; SMASH still requires matching catalog or UGC hair, not modeled hair. Do not redesign the rig or costume merely to imitate a source's secondary motion. First prove that the rigid body reads with its allowed assets.

## Give the opening a specific task

Before the first attack, show the obstacle the character solves. A low angle can establish height; a wide angle can establish a blocked route; an opponent reaction can reveal that the approach was unexpected. Choose the camera for the information needed, not because a particular lens always feels cinematic.

For a rough sequence, record a route diagram beside the intended-camera export. Ask whether a viewer can predict the direction of commitment shortly before contact. The goal is not to make every move obvious or slow. It is to make the visible action feel causally connected rather than appearing as unrelated teleporting poses.

## Diagnose the wrong kind of fluidity

If the movement looks soft and aimless, inspect whether every transition uses similar spacing and whether the body has a clear commitment point. Adding interpolation can smooth an incorrect route without giving it purpose. If it looks twitchy, inspect conflicting root and torso corrections around the same decision. The two symptoms need different repairs.

The acceptance packet should include the approach without effects, the attack without camera shake and the full intended presentation. A reviewer should recognize the same character intention in all three. Reject a version where costume motion is more legible than the body, where the route changes only to reach a target that was placed incorrectly, or where an impressive approach silently changes approved gameplay. No R6 export or current game behavior was tested in this study.
''',['S57','S58','S59'],[4,31,41,52,67,68],['yP0zYYpE5_o-s008-overview-a-sheet.jpg'])
note(67,'A low inverted attack needs a planned exchange of support',r'''
## Bounded source anchor

Rashid trailer samples27.8–28.2seconds show low and inverted configurations with a hand near the ground and legs arranged above or beside the torso. These selected images make support exchange worth studying, but do not establish exact contact, forces or the complete intervening path. The following is a proposed R6 authoring procedure, not an executed rig test.

## Identify what is supporting the body at each phase

A low acrobatic attack becomes confusing when an animator only recreates attractive extremes. The performer may be standing in one pose and inverted in the next without an understandable transfer. Even if the transition is smooth, the body can appear to pass through the floor or rotate around a point that has no visual support.

Write a support sequence before drawing curves. A proposed sequence might be standing commitment, lowering toward a hand support, a brief inverted configuration, release and a new landing. Each phase needs a named support or an explicit airborne state. A hand merely being close to the floor is not the same as bearing weight; the body and route should make the intended relationship readable.

R6 has rigid arms and legs rather than articulated elbows, knees and ankles. A source pose requiring a deeply folded limb cannot be copied joint by joint. Decide what the pose communicates: lowered center, narrow profile, rotational preparation or an extended striking limb. Reconstruct that function using the actual available parts, and reject the pose if it only works by inventing anatomy.

## Plan the root route around the support exchange

Mark the intended ground contact in world space for the supporting phase. Place the body around it using the actual rig dimensions. Then mark the moment when that relationship ends. If the hand is still visually planted while the root travels away, the arm may stretch conceptually even though the geometry cannot stretch. If the hand releases too early, the action may look unsupported.

Do not solve these problems by locking every contact for the whole sequence. That can overconstrain the pose and produce a sudden root correction at release. The author needs a schedule of responsibilities, including when a limb stops supporting and becomes expressive or offensive. This note builds on earlier contact-assumption studies but addresses the transition between different supports.

For a rough six-pose exercise, label approach, lowering, support acquisition, inverted action, release and recovery. Add transition poses only where they explain a change of responsibility. Random additional keys can conceal the underlying contradiction while increasing twitchiness. Inspect the ground relationship from a diagnostic side view before evaluating the dramatic camera.

## Pair the attacker with a receiver early

Place the opponent during the rough pass. A low attacker pose can look strong alone but fail to reach the intended contact region. Moving the opponent after the action has been polished can destroy the ground-support logic. Establish the relevant distance and height while the scene is still inexpensive to revise.

The receiver must use an approved response. This source does not authorize a launcher, knockdown, forced hold or new hitstun. A source-inspired low action also must not replace Spider-Man's specifically requested high-jump spinning haymaker with another low lunge. The current named action requirements remain independent of the reference's visual appeal.

## Review the transitions that attractive stills hide

The acceptance export should show the complete lowering and recovery, not begin at the most impressive inverted pose. Watch the hand-ground relationship, torso clearance and the receiver's position continuously. A paused screenshot can prove a pose exists; it cannot prove the transfer is believable.

Reject a take if the body changes its pivot without a visible release, if the head or costume crosses the floor, or if the performer arrives at a generic idle through an unexplained snap. If the action requires a rig capability the game does not have, redesign the motion rather than obscuring it with blur. No live rig, collision, balance or animation implementation was tested here; these remain acceptance questions for a future isolated authored take.
''',['S59'],[5,29,34,44,56,66,72],['yP0zYYpE5_o-s008-low-support-sheet.jpg'])
note(68,'Aerial combat needs a readable relationship between two moving bodies',r'''
## Bounded source anchor

Rashid's cinematic samples84–86.2seconds place attacker and receiver at changing separations inside wind imagery, then move to a closer paired composition. The stills support comparison of body relationships, not measured velocity, force or continuous camera motion. This original exercise addresses aerial action staging under SMASH's approved rules.

## Keep the viewer's reference point alive

Once both actors leave the ground, a scene loses the simplest scale and orientation cue. If the camera rotates while both bodies rotate independently, the viewer may stop knowing who is pursuing whom. Energy trails can increase the apparent speed while making the actual relationship harder to read.

Choose the relationship that matters in each beat. Is the attacker gaining height, closing lateral distance, passing the receiver or preparing a downward commitment? Use one dominant relation at a time. The next beat can change it, but the camera should allow the audience to recognize the change rather than presenting every axis as equally active.

For a proposed two-actor exercise, author the root routes first with neutral body orientations. Mark the separation at launch, the intended encounter and the recovery destination. Then add the performer's coil, spin and extension around that route. This separates travel from articulation without treating them as unrelated; their combined result still needs review.

## Preserve the specific action instead of substituting an easier one

The owner rejected a low-lunge interpretation of Spider-Man's requested high-jump spinning super haymaker. Any future study of that move must retain the high jump, whole-body spin and decisive strike. A convenient source with low travel is not permission to change the intended action. The named carry-and-pin exception and subsequent launch also need their own approved timing and state checks.

Do not infer those mechanics from Rashid footage. His source move belongs to another game and includes systems that SMASH may not permit. A cinematic reference can inform silhouette and framing while the actual ability contract remains unchanged. Launch movement must not be casually relabeled as knockdown, and visual suspension must not introduce an unauthorized immobilization.

## Direct the spin as a changing silhouette

For rigid R6, select a compact preparation, a rotational middle and an extended commitment pose that can each be recognized from the intended camera. The torso, head and limbs should contribute to the same action line. Do not add flexible elbows or knees merely to reproduce a source contour.

Check whether the chosen camera hides the fist or attacking side at the decisive moment. If so, change staging before adding an impact flash. A flash that conceals the body can make almost any motion look powerful in a still, but it prevents the viewer from understanding what struck. The receiver's orientation should also make the consequence legible without requiring an excessive effect volume.

Use one stable cue when the environment becomes abstract: a visible ground plane before launch, a consistent light direction, or a receiver silhouette held long enough to anchor the relation. These are design options, not guarantees. An actual continuous export must show whether they survive the moving camera.

## Acceptance requires more than a dramatic apex

Review launch, encounter and recovery in one pass. Then inspect the intended contact interval at slower speed to diagnose intersections and direction changes. Slower playback is a diagnostic tool; the normal-speed result remains the artistic acceptance target.

Reject an aerial take if the camera supplies all apparent motion while the body lacks commitment, if actor separation changes without a motivated route, or if the return to the arena contradicts the established geography. Preserve approved flying locomotion when control returns. No source physics values, camera path or live R6 export were measured in this session. The useful transfer is a method for making two moving bodies understandable, not a claim that copying an airborne pose creates a finished ability.
''',['S59'],[3,4,16,28,31,66,67],['yP0zYYpE5_o-s008-aerial-cinematic-sheet.jpg'])
note(69,'A character-owned camera can make the trailer ending specific',r'''
## Bounded source anchor

Capcom describes Rashid as a camera-carrying vlogger. Trailer samples91–93.2seconds frame his gestures and changing poses beneath recording-style graphics. This links a presentation device with character identity. The sampled sequence does not establish its audio, exact rhythm or a general requirement to add recording overlays to SMASH.

## Decide whose viewpoint the device represents

A camera inside the fiction can change a performance. A character may play toward it, ignore it, resent it or use it to communicate with someone absent. If the device is only a decorative overlay, those opportunities disappear and the screen gains clutter without gaining meaning.

For an original trailer coda, state who owns the recording and why it exists. Is a confident hero showing off after the encounter? Is an observer documenting something alarming? Is a damaged camera still running after everyone has left? The answer determines framing, subject behavior and what the last image promises.

Do not apply the same device to every character. A boastful performance and a private unresolved reaction need different presentation. Character understanding should guide whether the performer acknowledges the lens. The example here concerns a particular reference's identity; it is not a claim that a current SMASH hero has the same canonical habit.

## Construct the ending around an action with a receiver

Treat the lens as an attention target with a physical position. In a proposed R6 take, establish when the performer notices it, what they choose to communicate and how the gesture ends. A wave, challenge or deliberate turn away can be clear with rigid arms and a static face if the body orientation supports the intention.

Place the camera at a distance where the gesture remains readable and does not accidentally crop the limb that carries it. If the performer approaches, author the root route and the changing screen size together. Avoid a sudden camera retreat merely to keep the body framed unless that movement belongs to an operator or an intentional presentation choice.

Keep approved character assets. Do not invent articulated fingers to copy a hand gesture, model new hair for secondary motion or alter the body proportions to make a close-up easier. Use a gesture the actual rig can perform. Physical camera props are allowed only when relevant and approved; their presence does not authorize a new gameplay gadget.

## Separate trailer graphics from the game's established UI

Recording marks can identify the fictional device, but they should not replace Theme089 or Inked Steel interface work. A trailer-specific frame is a presentation layer with its own duration, safe areas and removal conditions. It must not be mistaken for a change to menus, combat HUD or subtitles.

Before adding graphics, export the performance alone. The viewer should still understand that the actor is addressing the camera. Then add only the device cues necessary to clarify the viewpoint. If meters, brackets and counters compete with the gesture, reduce them. Their job is to explain the lens, not demonstrate how many interface elements can fit on screen.

## End on a meaningful change

A coda should leave the audience with a different impression from the main action: bravado after danger, embarrassment after confidence, or a private concern after a public victory. The final gesture needs an observable outcome. Simply holding the last attack pose while a logo appears often misses that chance.

Review the intended delivery crop and the actual final frame. Make sure critical acting survives title placement and that the logo does not arrive before the gesture can be understood. Audio and musical timing require a separate listening pass; none occurred here. Reject an ending that falsely advertises an unimplemented feature, hides the performer beneath graphics or changes the game's approved UI under the label of cinematic polish. The resulting direction should be character-specific even when the production tools are shared.
''',['S57','S59'],[12,19,23,32,54,64],['yP0zYYpE5_o-s008-camera-coda-sheet.jpg'])
note(70,'Establish fighting distance before an anime exchange accelerates',r'''
## Bounded source anchor

Capcom's release attributes the Yor and Chun-Li collaboration animation to WIT STUDIO. The official short's sample34seconds shows both fighters separated in a shared arena;38seconds uses paired eye close-ups before the later action samples. These observations establish available staging choices, not exact anticipation duration or a complete account of the edit.

## Distance is part of the action's meaning

An audience cannot understand a rapid approach if it never learns where the participants began. A wide composition gives the first attack a spatial problem to solve. Close-ups can then emphasize intent because the viewer already has a rough model of the encounter. Without that foundation, a sequence may feel energetic but arbitrary.

For an original two-actor cinematic, mark starting distance, desired encounter zone and a visible environmental reference. Use the actual approved R6 dimensions when planning the encounter. An attack that looks plausible between human proportions may require a different stance or spacing between blocky characters. Do not solve the mismatch by lengthening limbs or silently scaling one actor.

The initial wide shot does not need to explain every exit and prop. It needs enough information for the next action to have direction. A floor pattern, a doorway or a strong horizon can help. Too much environmental detail can compete with the participants and delay the intended focus.

## Make anticipation a relation between actors

Anticipation is not limited to the attacker's windup. The receiver's stance, gaze or small readiness change can signal that a threat has been recognized. Place those cues within the same shared situation. If one actor reacts before the other has supplied a visible cue, the choreography can feel rehearsed in an unhelpful way.

Write the first exchange as a question and response: who tests distance, who accepts or refuses the invitation, and what changes after the first contact or near miss? This is an original direction exercise. It does not require a particular canonical martial art, and it does not authorize new combat mechanics.

With rigid R6, use torso angle, arm placement and root position to establish readiness. A compact pose can contain anticipation without requiring bent knees or a flexible spine. The difference between ready and committed should be visible from the intended camera, rather than existing only in a side-view diagnostic.

## Let the camera change scale after its job is done

Choose the first closer view because it reveals a decision that the wide view cannot. A face or shoulder close-up may carry attention, but it should not erase which side each actor occupies. Track the action axis and the next intended movement direction across the cut.

If the exchange begins with a kick, check whether the close framing hides the lower body that creates it. One solution is to delay the cut until the full-body commitment has been established. Another is to choose a closer angle that still includes the leg's direction. Neither is automatically correct; compare rough exports before adding effects.

## A practical review with a clear failure condition

Create one rough version with the initial spatial setup and one that begins directly in the close-ups. Ask an unfamiliar reviewer where the fighters are relative to each other and which action closes the distance. If the shorter version is equally clear, retain its efficiency. If it confuses the route, the setup has a demonstrable purpose rather than being an arbitrary cinematic delay.

Do not stretch the setup merely to achieve a requested runtime. An unhurried cutscene gives information and reactions enough room, while each shot still has a job. Preserve current gameplay timing and approved locomotion when the cinematic ends. No continuous source playback, audio review or authored R6 comparison was performed here. This study provides a testable staging method, not evidence that a particular number of seconds guarantees quality.
''',['S60','S61'],[1,2,3,6,16,17,71],['-VJMHCs45NE-s008-overview-sheet.jpg'])
note(71,'The receiver completes the visual explanation of a strike',r'''
## Bounded source anchor

Yor and Chun-Li samples44–46.2seconds include high extended legs, leaning bodies, raised hands and a later wider overhead view. Individual stills cannot reliably classify every moment as a block, dodge or hit. They do show why both participants must be considered when judging a fast exchange. The R6 procedure below is proposed, not tested.

## An attractive attacker can still produce an unreadable encounter

If the attacker is authored alone, the eventual receiver often becomes a placeholder moved into the strike. The result may have a strong silhouette yet no clear causal interaction. A fist can pass beside the body while the receiver reacts as though struck, or the receiver can begin moving before the attack commits.

Start with the interaction category already approved for the move. A strike, a guarded contact, an evasion and a deliberate near miss need different spatial relationships. Do not use the same reaction with different effects and assume the audience will understand the distinction. The approved mechanic determines what the animation must explain.

Place an intended contact or closest-approach region in the shared scene. It is a planning reference, not a damage hitbox implementation. Specify which body surface or prop is relevant and from which side the action arrives. The camera should make that relationship visible at the decisive moment.

## Author the receiver's responsibility through the interval

Give the receiver a sequence of tasks: perceive the threat, protect or evade the relevant region, register the result and prepare the next intention. These tasks can overlap, but they should not all begin on the same frame by default. The actor's behavior should follow a recognizable cue.

Rigid R6 needs a different pose vocabulary from the source's flexible bodies. Raised arms can indicate protection, torso rotation can reduce or expose a profile, and root displacement can establish an evasion. Do not invent elbow bending to match a hand position exactly. If the approved rig cannot express the desired defense clearly, revise the staging or choose another readable response.

Check head and torso clearance during high kicks. A visually near pass can communicate danger, but accidental intersection may look like an unregistered hit. If the intended result is a miss, keep the miss legible from the final camera. A diagnostic gap that disappears in perspective is not enough.

## Preserve cause when the camera cuts

A cut can move from the attacker's commitment to the receiver's consequence, but the two images must agree about side, height and direction. Record the contact relation before choosing the second angle. If the camera reverses screen direction, provide enough spatial continuity for the audience to reorient.

Avoid using a bright accent to cover a mismatch between the actors. Effects may emphasize a valid interaction; they should not be the only reason a nonexistent contact seems plausible. Review a body-only version first, then restore the ordinary nonmesh presentation under the existing effect rules.

## Acceptance in the actual game context

The review should distinguish visual readability from mechanical authority. A cinematic receiver pose does not authorize extra hitstun, anchoring, a new knockdown or an extended forced hold. Current M1 timing, parry timing and named ability exceptions remain separate requirements. A test must check both the authored performance and the actual state transition when implementation occurs.

Ask a reviewer what happened in the exchange before naming the intended result. If they consistently call a miss a hit, or a guard an injury, repair the relation and camera rather than arguing that the pose is technically correct. Then inspect a continuous export for premature reactions and intersections between keys. None of those implementation or audience tests ran in this session. The source's usefulness lies in making the receiver a coauthor of the action, not in providing a universal reaction pose.
''',['S61'],[6,16,17,29,45,67,70,72],['-VJMHCs45NE-s008-receiving-sheet.jpg'])
note(72,'Recovery should prepare the next intention instead of snapping to idle',r'''
## Bounded source anchor

The collaboration short's samples48–49.4seconds show low body configurations followed by changed framing and posture;49.6–50.2 brings both faces close together. These sampled states make recovery and renewed commitment worth examining, but do not prove their exact continuous timing. The proposed exercise concerns transition design, not copying the source's rig or gameplay.

## Recovery is a decision-bearing phase

An attack can end mechanically while the character still needs to regain a useful stance, redirect attention or assess the opponent. If an animator immediately returns every action to the same idle, the performer can look like a collection of isolated clips. If recovery is indefinitely extended, the character may appear unresponsive or violate the game's pacing.

Separate the mechanical recovery contract from the visible pose transition. The current M1 post-combo recovery is1.1seconds; that value must not be replaced with a duration guessed from another game or an anime clip. The animation must communicate the approved state while its body settles into a plausible next intention.

For a proposed cinematic exchange, name the next task before designing the recovery pose. The performer may need to face a new threat, protect a partner or prepare a different route. The end of the first action should make that next task possible without an unexplained root correction. This creates continuity even when the sequence contains distinct moves.

## Construct a bridge using actual available motion

Choose the last committed pose, the first stable support state and the next readiness pose. Record which parts need to stop, which can continue and which must change direction. A rotating torso may settle before a trailing arm; a root route may finish while the head continues tracking the opponent. These are authoring options, not a reason to add random offsets to every part.

With R6, a low pose cannot rely on knees unfolding. Use a valid rigid-leg and torso arrangement, and plan how root height changes without the feet sliding through the floor. If the initial low pose makes a believable recovery impossible, repair that pose before adding more intermediate keys.

The support relationship should remain explicit through the bridge. A hand-supported interval needs a visible release; an airborne interval needs a planned landing; a planted stance needs a coherent pivot. The earlier support studies explain individual assumptions, while this exercise asks how the end of one action supplies the beginning of another.

## Diagnose the snap before smoothing it

An abrupt change may come from mismatched root positions, inconsistent facing, different pose ownership or an animation blend that hands control back too early. Smoothing the curves does not necessarily fix any of those causes. Identify what changed at the boundary and whether that change was intended.

For an isolated authoring test, export the final portion of the first action, the bridge and the opening of the next action together. Do not review them as three separate clips with resets between playback. The continuous combination is where sliding, facing reversals and duplicated anticipation become visible.

Then compare the intended camera and a diagnostic full-body view. The dramatic camera may hide a support defect that becomes obvious from the side. The diagnostic view may also make a valid cinematic cheat look worse than it reads in delivery. Record the tradeoff honestly rather than declaring either view sufficient for every question.

## Acceptance and current constraints

A successful bridge should preserve the approved mechanical timing, avoid accidental extra control restrictions and make the next intention readable. It should not replace the owner's approved locomotion when gameplay resumes. Batman's hold-Space glide and release behavior, for example, must not acquire a decorative flip because another reference recovers acrobatically.

Reject a transition if it repeatedly corrects the root around a stationary foot, if it reverses attention without a cue, or if it hides an extra hold inside a long settle. No live animation blending, actual R6 export or engine state was inspected here. The next useful evidence is one continuous approved-rig take with the transition boundary marked, not a larger collection of disconnected key poses.
''',['S61'],[5,15,24,25,34,56,67,71],['-VJMHCs45NE-s008-reversal-sheet.jpg'])
note(73,'A two-fighter graphic climax must preserve both body explanations',r'''
## Bounded source anchor

At54–55.2seconds, collaboration-short samples show both fighters in extended kicking silhouettes against red and blue graphic fields. Later selected images move to Yor's face. These stills establish paired shape and presentation choices; they do not measure a hold, source hitstop or audio accent. The following cinematic exercise is original.

## Two actors need two readable action lines

A shared impact image can easily become one tangled silhouette. The viewer should still be able to identify each fighter's supporting side, attacking side and relationship to the other body. If all limbs merge at the center, a colorful background may make the picture louder without making the action clearer.

Start with a neutral material pass and the actual rigid R6 characters. Place both actors in a proposed decisive configuration, then inspect their outer contours and the negative space between them. Do not begin by reproducing the source's paint texture. The body arrangement must work before the graphic treatment is allowed to amplify it.

Choose whether the scene is meant to show collision, mutual interruption, a near miss or a visual challenge. Those are different events. The approved mechanic and story intention should determine the image. A symmetrical composition alone does not prove the same force or outcome for both characters.

## Adapt the structure without inventing anatomy

The source's extended legs and curved torsos rely on a different character design. For R6, preserve rigid limbs and blocky proportions. Use torso lean, hip orientation, root placement and a valid support state to create the intended contrast. Do not add a knee joint, taper the body or rescale a limb simply to match the reference's exact contour.

If the two poses cannot coexist without intersecting, revise the encounter distance or camera. A small screen-space separation may preserve the perceived relation while avoiding an impossible overlap, but it must remain consistent with the intended result. Do not use such a staging adjustment to claim a real collision or tested hitbox that does not exist.

The final frame should also be reachable from the preceding action. A striking poster pose can fail as animation if the performer has no plausible path into or out of it. Include the entry and exit in the rough export, even when the final delivery uses a brief graphic emphasis.

## Make the graphic treatment carry one additional idea

Assign the background fields a purpose: separate opposing sides, clarify force direction or mark a change in presentation. Keep their largest shapes distinct from the limbs they frame. If a background streak follows a leg so closely that the contour disappears, change the graphic rather than assuming more saturation will help.

Ordinary effect work remains nonmesh under the project rule. This note does not prescribe a Forge implementation or claim that the source used particles, meshes or a particular shader. A finished 2D image does not reveal its production method. Parent effect research should determine which supported representation is appropriate for an actual authored sequence.

## Let the reaction finish the dramatic statement

After a strong paired image, decide what the next shot must tell the audience. It may confirm respect, surprise, frustration or an unresolved challenge. The reaction should follow from the event rather than simply providing another attractive close-up. For rigid R6, that information may come from orientation, arm readiness and attention instead of facial deformation.

Review the image at the intended delivery size, then review the complete interval at normal speed. Ask whether viewers can identify both actors and explain the result without a caption. Compare body-only and graphic versions to determine whether the treatment clarifies or hides the relation.

Reject a version where one fighter disappears into the background, where the paired pose implies an unauthorized mechanic, or where the reaction contradicts the established outcome. No continuous playback, source audio, actual authored pose or runtime effect was tested here. The goal is a graphic climax whose spectacle still rests on understandable bodies and a meaningful consequence.
''',['S61'],[6,7,22,42,55,63,70,71],['-VJMHCs45NE-s008-finish-sheet.jpg'])

lookup={s['id']:s for s in sources}
for n in notes:
 p=L/f"{n['n']:02d} {n['title']}.md";assert not p.exists()
 t='---\ntitle: '+json.dumps(n['title'])+'\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, source-study]\n---\n\n# '+n['title']+'\n\n'+n['body']+'\n\n## Sources and local evidence\n\n'
 for sid in n['sources']:
  s=lookup[sid];t+=f"- [{s['title']}]({s['url']}) — {s['state']}.\n"
 for f in n['sheets']:t+=f'- [Inspected contact sheet](Media/{quote(f)})\n'
 t+='- [Exact sample records](Records/session008-video-samples.json)\n\nRelated:\n\n'
 for peer in n['peers']:
  found=list(L.glob(f'{peer:02d} *.md'));f=found[0].name if found else f"{peer:02d} "+next(x['title'] for x in notes if x['n']==peer)+'.md';t+=f'- [{f[3:-3]}]({quote(f)})\n'
 t+='- [Lane index](INDEX.md)\n';p.write_text(t,encoding='utf-8')
t=(L/'INDEX.md').read_text(encoding='utf-8')+'\n\n## Session 008 — source-specific action and receiver direction\n\nEight studies examine movement identity, support exchange, aerial relationships, a character camera coda, fighting distance, receiving action, recovery bridges and a paired graphic climax. Publisher footage and bounded creator statements support original proposed R6 procedures; no continuous/audio or implementation acceptance is claimed.\n\n'
for n in notes:t+=f"- [{n['title']}]({quote(f'{n['n']:02d} '+n['title']+'.md')})\n"
t+='- [Session 008 evidence and limits](Session%20008%20evidence.md)\n';(L/'INDEX.md').write_text(t,encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'));ledger['sources'].extend(sources);(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session008-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session008-sources.json').write_text(json.dumps(dict(start_utc='2026-10-25T13:00:51Z',sources=sources,new_primary_written_bodies=3,substantially_distinct_written_accounts=2,creator_video_descriptions_read=2,limits=['Sampled stills only','No continuous playback','No audio review','No R6 implementation','2023 source mechanics not current balance or SMASH approval'],tool_failures=['Web open of publisher YouTube embed throttled; official ID obtained from exact embed URL then downloaded through normal public access']),indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps([dict(n=n['n'],words=len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",n['body']))) for n in notes],indent=2))
