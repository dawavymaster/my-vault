from pathlib import Path
from urllib.parse import quote
from datetime import datetime, timezone
import json,hashlib,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat')
R=L/'Records'
if not (R/'session002-manifest-snapshot.json').exists():
 (R/'session002-manifest-snapshot.json').write_bytes((L/'manifest.json').read_bytes())
notes=[]
def add(n,title,sources,body,peers):notes.append(dict(n=n,title=title,sources=sources,body=body,peers=peers))
add(27,'Cadence as a character point of view',['S24'],r'''
## The directing problem

A stylistic hold can communicate confidence, uncertainty or emphasis. It can also look like missing keys. The difference is whether the viewer understands why this action has a different cadence from the action beside it. Before asking Claude for anime timing, identify whose experience the scene expresses and what changes that experience. The answer should survive removal of outlines, bloom and speed streaks.

The Creators Society transcript records directors Joel Crawford and Januel Mercado connecting the animation and camera contrasts in The Last Wish to Puss's confidence and vulnerability. The reviewed passage is 31:13–35:31. This is a director's account, not a frame analysis or proof that the film follows one cadence everywhere. No podcast audio or film sequence was reviewed here. The exercise below is an original SMASH proposal.

## Write the emotional change before the frame treatment

Plan a twelve-second cinematic in which a hero confidently approaches an apparently ordinary opponent, demonstrates control, then notices a dangerous response. Give the confidence phase an observable task: the hero calmly clears a path while keeping the opponent in view. Give the turning point a fact: the opponent catches or redirects the final approach. Give the vulnerability phase a changed intention: the hero now checks distance and guards the exposed side.

Do not label the first half “12 fps” and the second “60 fps.” Write which poses deserve to be read, which travels require clear interpolation, and which contacts must remain stable. A strong pose can be held while the camera and an independently directed environmental layer continue. A stable camera may instead let a tiny body adjustment reveal uncertainty. These are separate choices. They do not require lowering the game render rate or quantizing every root transform.

For rigid R6, choose the dominant whole-body line through root position, torso inclination, head direction and complete limb rotations. The confident pose might expose the chest and leave the hands away from the face. The cautious pose might narrow the visible torso and bring the hands into its silhouette. Preserve the same blocky rig for female and male heroes; do not introduce bent elbows or extra knee geometry to imitate a film rig.

## An acceptance exercise with three exports

Author the rough scene in the existing Eclipse workflow with effects disabled. Export three versions of the same action: an evenly timed baseline; an intentional pose-emphasis pass; and a deliberately overheld pass. Keep the camera and total duration identical for this comparison. Ask a reviewer where the character's confidence changes, which pose communicates it, and whether any travel feels accidentally frozen. These questions test the designed contrast rather than asking whether a clip feels more anime.

Then restore the intended camera treatment and compare again. If the change is only readable after a violent camera cut, the acting may still be weak. Conversely, if a moving camera reveals sliding support feet during a pose hold, correct the support relationship rather than hiding it with a faster edit. The camera should reinforce the interpretation, not rescue an impossible stance.

Finally add Forge effects on their own timing layer. Let an effect emphasize the changed situation, but do not let a constant full-screen aura erase the difference between confidence and danger. A readable body and target relationship is the acceptance condition. Energy remains nonmesh except an approved Green Lantern construct; physical props remain a different category.

## Failure diagnosis and repair

Random holds produce an arbitrary rhythm. Give every hold a sentence explaining what the audience is meant to discover. If two neighboring holds communicate the same information, shorten or remove one. Sudden smoothing without a change of intention produces a style switch with no purpose; move the switch to a visible decision or keep the earlier treatment. A rigid R6 actor that only changes head orientation needs a torso and support adjustment, but not constant twitching.

This study does not authorize changing combat recovery, hitstun, approved locomotion or an owner's reference action. A cinematic interpretation must still preserve the high-jump spin haymaker when that is the brief. Record the exact owner action beside the emotional interpretation so a more dramatic proposal cannot silently become a different move.
''',[7,13,19,25])
add(28,'Falling fights need a primary action hierarchy',['S25'],r'''
## The useful source mechanism

Chris Williams's Animation Mentor workflow article describes organizing a Spider-Man 2 falling fight around a small number of major events, establishing simple falling motion and contrasting character poses before interspersing tentacle actions. The article body was read; no film footage was inspected in this study. His personal workflow is evidence of one practitioner's approach, not a mandate to abandon the owner's reference-first process.

The transferable problem is simultaneous motion. When a character translates, spins, strikes, changes depth and competes with moving props, the image can become energetic without communicating a specific event. A production hierarchy gives every motion a job and gives Claude a sequence of questions it can actually answer.

## Start with three event cards

For an original airborne confrontation, define three cards: separation after launch, deliberate reorientation toward the opponent, and a single clearly aimed impact. Under each card record the acting owner, target, dominant travel direction, expected screen location and what the next event needs to inherit. Do not start by writing thirty incidental actions. The initial pass should be possible with two rigid proxy figures and a ground reference.

Separate the shared travel from each performer's local motion. If both actors fall together, their changing relative positions are usually more important than the absolute descent speed for understanding the exchange. A camera that descends with them can conceal height, so keep an occasional stable environmental reference or deliberately show separation from a known platform. This is an original staging proposal, not a reconstruction of the source film.

Add one actor's intent at a time. The attacker must turn toward a target before a fist trails into the target area. The receiver must have a plausible available response. If the recipient rotates simply to keep their face toward the camera, the two actors may stop sharing one physical event. Review from a neutral side view before choosing the beauty camera.

## Insert subordinate movement only into available gaps

Once the three events are legible, add one secondary layer: a cape, a physical cable, a background vehicle or a nonmesh energy trail. Choose its role. A cape can clarify the change of direction; a trail can retain the arc long enough to read; a moving prop can establish a hazard. If a layer has no communicative role, it is currently decoration and should not control the timing.

Use temporary visibility groups to compare primary actors alone, actors plus environment, and the complete shot. This is an authoring procedure, not a claim that Eclipse has a particular unverified button. Use whichever existing verified controls provide equivalent isolation. Do not invent an installed plugin API in the handoff.

For the owner's high-jump spin haymaker, maintain the reference's airborne rise and spin as required action. Do not simplify the scene into a low lunge because the lunge is easier to stage. The permitted simplification is removing competing layers while testing the airborne action. The spin path, body orientation, aim and contact must still be visible in the rough pass.

## A concrete review protocol

Create six stills chosen at semantic boundaries rather than evenly spaced times: departure, highest clear separation, reorientation, attack commitment, contact and immediate consequence. Put a short question under each. Where is the opponent? Which side will receive the strike? What supports or accelerates each actor? What changed since the previous panel? Then watch the actual export to examine the transitions, which stills cannot establish.

If the impact panel reads but the approach does not, repair the incoming arc and spacing. If every panel reads but playback feels restless, reduce the number of competing pose reversals. If a secondary effect is brighter than the contact throughout the lead-in, reduce its occupancy or defer its strongest phase. Do not add a camera shake to hide these failures.

Accept the shot only when a reviewer can describe the three intended events without the script. The final director packet should preserve the event cards, the visibility-isolation comparisons and a short list of remaining unknowns. This is more useful to Claude than an instruction to make everything epic because it identifies what can be simplified and what cannot be changed.
''',[3,6,8,27])
add(29,'Translate flexible reference poses into rigid R6',['S26'],r'''
## Copy the function before the joint arrangement

Anthony Wong's Animation Mentor pose tutorial discusses silhouette, line of action, weight and the camera's role in evaluating poses. Its written material also describes flexible-rig controls that are not available on an ordinary rigid R6 body. The article was read; the embedded video was not reviewed. The important boundary is that a human or feature-film pose can provide a functional target without providing a valid R6 joint solution.

Create a reference translation table with four columns: visible intention, load or contact, silhouette feature, and available R6 control. For a human crouch, the intention may be readiness; the load may be concentrated over one foot; the silhouette may be low and asymmetrical. The available controls are root height and position, torso inclination and complete leg/arm rotations. A bent human knee is not an instruction to create a new knee in the blocky character.

## Three readings of the same pose

Take a single selected reference still and describe it three times. First describe only the screen image: which limb overlaps the torso and which empty spaces remain. Then describe likely support and direction, marking uncertainty where a foot is hidden. Finally describe the proposed rig solution. Keep these sections separate so an assumption about hidden anatomy cannot become a supposedly observed fact.

For a rigid R6 kick, a straight entire leg may have to occupy a different screen angle from a folded human leg. Preserve the attack direction and readable support relationship first. Adjust camera azimuth or torso inclination only after checking that the new view still shows the intended target. If the only convincing view hides the impossible support state, the pose is not solved.

Do not copy toe roll, finger tension or spine bends into nonexistent controls. Translate their storytelling role. A lifted human heel may indicate a pivot or weight shift; the R6 alternative might be a brief whole-foot reorientation with a visibly released contact, followed by a new support stance. This is an artistic translation to be tested, not a physically exact human reconstruction.

## A contact-constrained pose exercise

Place a rigid R6 proxy on a visible floor grid in an isolated authoring scene. Mark the intended contact patch under the supporting leg. Build three poses: readiness, committed action and recovered balance. In each pose, show the actor from the intended cinematic camera and a neutral orthographic side view. Reject a solution that requires one foot to remain both locked to the floor and rotated through the floor.

Now connect the poses with a short test motion. Track the lowest corners of each rigid foot shape rather than assuming a human ankle location. Identify when support releases and when the next contact begins. It is acceptable for a stylized action to become airborne; it is not acceptable to call a visible floating phase a grounded plant. The exact flight and recovery should serve the owner's action, not a generic combat template.

Repeat the exercise with effects and hair hidden. If the body becomes unreadable without a costume silhouette, the action may depend too much on decoration. Restore only real matching catalog or UGC hair for a hero that needs it. Do not model hair as a workaround or change the female body away from the approved rigid R6 form.

## Diagnosing false improvements

Extra keys often make a weak translation twitchier. When a wrist repeatedly crosses the torso edge, inspect whether the two target poses disagree about the action line. When the root bobs, check whether the author tried to simulate knee compression by moving the entire character without corresponding leg support. When the legs scissor through each other, revisit the path between poses rather than correcting only the end frames.

The acceptance question is precise: does this R6 action preserve the reference's intention, direction and support logic using the approved body? The answer should include a side-by-side still comparison and an actual playback review. A statement that the pose is anatomically realistic is neither necessary nor credible when the rig intentionally lacks human joints. Record which compromises improve the read and which remain unresolved.
''',[4,5,13,30])
add(30,'Jacobus Jin reference and the limits of sampled contact',['S27'],r'''
## What was actually inspected

The official Eric Jacobus video, Real Life Tekken — JIN KAZAMA's Karate, was downloaded as a 130-second video-only reference. Three sheets contain 36 sample slots representing 34 distinct timestamps. The overview spans 5–115 seconds; targeted sheets cover 3.0–5.2 and 43.0–45.2 in 0.2-second steps. There was no continuous playback or audio review. The displayed Tekken inset and human performance are evidence inside a creator demonstration, not a verified engine timing comparison.

At 3.8 seconds the camera setup changes from the preceding kick. At 4.2–4.8 the sampled body orientation changes through a turning kick; 5.0 begins another setup. In the second targeted sheet, 43.6–44.2 show a low preparatory stance, 44.6 shows both feet visibly clear of the floor, and 44.8 shows an extended high leg. The 45.2 frame belongs to a new labeled move, so it cannot establish the prior move's completed recovery. Motion blur and missing intervening frames limit contact claims.

## Why this is useful to an R6 animator

The footage provides a way to stop treating “anime kick” as one universal action. A turn, a jump and a stationary leg extension have different preparation and support requirements. The useful observation is the organization of the body around the task. The human has knees, elbows and a flexible spine; the game character does not. Therefore the target is a convincing rigid-body interpretation, not a one-to-one transfer of joint angles.

Choose one clearly bounded source move before authoring. Use the visible edit changes and labels to mark the interval. Never calculate velocity across a camera cut. Keep a source-time column separate from the proposed animation frame column. If a sample misses the instant of release, write “release occurs within this interval” and acquire more frames before deciding a contact key. Honest uncertainty is better than a falsely precise foot plant that produces sliding.

## Original exercise: a jump kick that retains its support story

Use the 43.6–45.0 interval as an inspection target, not a finished timing template. Begin with a side-view R6 blockout and a fixed ground grid. Mark five proposed events: gather, final ground support, clear airborne separation, attack extension and intended landing. The final event is an original design decision pending additional source review because the sampled source does not prove the completed landing.

At the gather, let torso inclination and whole-leg angle create a directional commitment. At departure, ensure the ground-supported pose and the first airborne pose agree about travel direction. During the airborne phase, move the whole body along a legible path rather than raising a leg while leaving the root at walking height. At extension, keep the attack line and the opponent's location visible. At landing, choose a recoverable body orientation before adding a celebratory pose.

Use the same contact logic for all approved blocky R6 heroes. Do not add hidden knee joints to match the human chamber. If a straight rigid leg cannot reproduce the human folded silhouette, preserve the jump, target direction and balanced landing with a different legitimate R6 shape. Do not convert the owner's distinct high-jump spinning haymaker into this kick; this is a mechanics exercise, not a moveset replacement.

## Review questions and failure repair

Can the reviewer identify which foot last supported the actor? If not, slow the diagnostic playback or expose the feet with a neutral camera. Does the body move toward the attack before its visible extension? If not, inspect root travel rather than increasing limb speed. Does a floor shadow imply grounded contact while the actor is airborne? Correct the lighting or shadow treatment only after verifying geometry; avoid using the shadow to fake a plant.

A drifting foot can be caused by an intended pivot, a released support or a genuine mistake. Label the state before fixing it. A pose held on one source sample does not prove the performer held it for the entire 0.2-second gap. Acquire denser samples or continuous review before copying timing. The next research pass should inspect the full source interval continuously and locate a complete landing in a move with uninterrupted coverage. Until then, this note supports pose and phase questions, not a claim of perfect timing reconstruction.
''',[5,29,31])
add(31,'Separate trajectory shape from timing and body twist',['S28'],r'''
## A production distinction worth preserving

Disney's Swoop paper describes separate editing of trajectory shape and spacing/time, with offset and twist controls for objects bound to a path. The two-page SIGGRAPH 2023 paper was read. Swoop is an in-house Maya tool; it is not an installed Blender, Eclipse or Roblox feature. The procedure here borrows the distinction between questions, not the implementation or a claim of tool compatibility.

A common cinematic failure is trying to repair every problem by moving the same root keys. A trajectory problem asks where the actor travels. A spacing problem asks how quickly the actor traverses that route. An orientation problem asks which way the actor faces while traveling. These interact, but diagnosing them independently makes revisions less destructive.

## A three-pass airborne exercise

Build a neutral proxy path for an original leap between two platforms. Use visible markers at departure, a clear apex region and arrival. In the first pass, ignore speed and body rotation. Check that the path clears the environment, reaches the intended destination and supplies the camera with a readable silhouette. This is a designed cinematic trajectory; do not claim it is a gravity simulation without a physical calculation and test.

In the second pass, keep the spatial path fixed and author the progression along it. Plot equal-time markers or inspect root positions at fixed time increments. Closely packed positions indicate lower travel speed; wide spacing indicates higher speed. Ask where the audience should read intention and where the move needs acceleration. Do not assume equally spaced control points imply equal speed, or that a curve parameter is distance along the curve.

In the third pass, add orientation. A character can look at the target without making its entire body snap to the next path tangent. Choose whether each phase follows travel, faces the opponent or preserves a purposeful spin. For a full revolution, record intermediate orientation keys and the intended turn direction. Do not reduce a multi-turn motion to two equivalent endpoint orientations and expect an importer to infer the revolution.

## Protect the dependencies that make the shot work

Store semantic events alongside the route: support release, aperture clearance, closest approach, strike commitment, contact and recovery. If timing changes, downstream camera and Forge cues need a deliberate update. If shape changes, recheck distances and occlusion even when event times stay identical. If orientation changes, recheck contact surfaces and silhouette. A single “animation updated” flag does not tell the next department which assumptions remain valid.

For the existing Eclipse/Blender bridge, use verified local capabilities only. Prior synthetic bridge checks are not proof of an installed-plugin round trip. A proposed exchange should include the source version, time base, coordinate convention, sampled root positions and a comparison of several interior times. Checking only the first and last frames can miss a backwards spin or a different apex.

## A concrete defect isolation table

If the actor reaches the correct place but feels weightless, compare the spacing pass with the locked shape. If the actor moves convincingly but passes through a roof, repair the route and then re-evaluate timing. If the route and speed look right but the attack faces away, repair orientation before adding camera compensation. If a local path edit rolls the actor later in the shot, inspect how the orientation frame is constructed; do not add arbitrary counter-rotations at every later key without understanding the dependency.

The acceptance exercise requires two camera exports and a simple root-path diagram. One export uses the intended cinematic camera; the other uses a neutral side view. The path diagram marks the semantic events and a few equal-time positions. A reviewer should be able to distinguish a deliberate stylized hang from a stationary root bug and a deliberate spin from unintended roll. This work remains a proposed authoring experiment, not an executed implementation.

For playable actions, preserve approved locomotion and the current combat timing rules. A cinematic route does not authorize longer stun or a changed recovery. Document the cinematic ownership boundary so a polished camera exercise cannot quietly overwrite movement behavior.
''',[3,4,10,30])
add(32,'Trailer transitions need a question and a payoff',['S29','S30'],r'''
## The editorial problem

Derek Lieu's transition article frames transitions as changes between trailer story sections rather than decorative edit presets. His stopdown article discusses pauses as a tool for tension and release. Both articles were read; their embedded examples were not watched or heard. The original exercise below tests whether a transition earns its time and communicates a useful promise about SMASH.

A transition is valuable when the audience understands why the next section matters. A fade, title card or music dropout cannot create that logic by itself. Write a question at the outgoing section and a visible answer at the incoming section. For example: “Can this opponent be approached safely?” can lead into a readable counterplay demonstration. “What makes this hero different?” can lead into a characteristic travel or attack pattern. The answer must be visible in the footage selected for the next section.

## Build a paper edit before polishing the rhythm

Plan a thirty-six-second trailer exercise with three promises: distinctive character identity, readable action, and the pleasure of returning to play. Allocate provisional space to each, but do not treat the durations as universal rules. Write a one-sentence viewer takeaway for every section. Then list the shots that prove it and remove any shot that only repeats a previous spectacle.

For the first transition, end on a clear threat or incomplete intention. Begin the next section with the relevant response. For the second transition, resolve one exchange before changing scale to a broader roster or arena view. This prevents a string of unrelated attacks from appearing to be one impossible fight. Keep cinematic and gameplay evidence labeled in the working edit so attractive authored footage cannot imply a player capability that does not exist.

Try three transition versions using the same shot order: a direct cut, a brief visual pause with continuing scene information, and a more pronounced stopdown. Do not add new footage during this comparison. Ask what the pause allows the audience to infer. If the answer is nothing, the extra duration is dead time. If the answer is important but invisible, revise the preceding shot or the payoff rather than asking for a louder impact.

## Control contrast without creating a repetitive template

A trailer in which every phrase ends with silence and a hit becomes predictable. Design contrast at multiple scales: a held reaction after rapid action, a wider view after cramped framing, or a concise quiet moment before a meaningful reveal. Keep the precise audio decision pending an actual audio review. This session did not listen to the cited examples and cannot recommend matching their mix values or beat placement.

For R6 footage, choose shots that prove direction, contact and recovery. Do not hide awkward footwork with a cut every few frames. A short uninterrupted exchange can establish confidence in the animation quality more effectively than many disconnected impact poses. If the approved Spider-Man action is the airborne spin haymaker, preserve enough of its departure and trajectory for the trailer audience to recognize that action. A flash on the contact alone does not prove the move.

## Failure diagnosis and acceptance

When a title card feels like an interruption, ask whether it answers the question the previous footage raised. When a beat drop feels weak, inspect whether the incoming image changes the stakes or merely continues the same action at the same scale. When the end feels exhausting, look for a missing resolution or repeated promises, not only an excessive duration.

Export the rough cut with readable shot IDs. Give a reviewer three questions after one viewing: what can the player do, which moment distinguishes this game, and what remains unclear? Compare their answers with the intended promises. Then inspect the actual export for abrupt audio tails, unreadable text, false continuity and clipped final action. Do not claim audience testing if only the author reviewed it; record who actually saw which version.

The resulting Claude handoff is a paper edit, a shot-to-promise table and a short defect list. It should not demand arbitrary speed, constant loudness or a fixed number of cuts. The goal is a sequence that earns anticipation and makes its payoff understandable while showing the real quality of the underlying work.
''',[11,12,23,28])
add(33,'Direct nonmesh formations along a cinematic route',['S28'],r'''
## Formation is different from decoration

The Swoop paper's treatment of shared paths, individual offsets and timing provides a useful conceptual starting point for directing several moving elements. This note uses that idea as an original planning exercise. It does not claim that Disney's tool exports effects to Roblox or that its creature implementation is a nonmesh Roblox technique. The full source boundary is recorded in study 31.

A formation has relationships that the viewer can understand: one element leads, others trail, a group opens a gap, or several trajectories converge on a target. Decoration merely fills space. Before authoring a cinematic effect, decide whether the effect is showing an attack route, a gathering force, a protected area or a change in character intent. The arrangement should reveal that purpose even when emission density is low.

## Design the route and the participants separately

Create an original six-second charge-and-release exercise. A hero draws several visible energy strands inward, holds a readable charged state, then releases them toward a designated point. Draw one dominant route and two subordinate routes on a camera still. Mark where they may cross and where crossing would conceal the hands or target. This drawing is a direction artifact, not an asset to paste into the final frame.

Assign every element a role and a lifetime. A leading strand can announce direction; a delayed trail can retain the arc; a small residual cluster can mark the origin after release. Decide which elements share the same spatial path with a timing offset and which genuinely occupy different routes. Randomly rotating identical emitters does not establish these relationships.

Use existing verified Forge capabilities to realize the plan with appropriate nonmesh primitives: particles for distributed marks, beams for controlled connections, trails for motion history, and flipbooks for authored frame changes. This is a selection framework rather than a claim about an unverified export property. Before committing, inspect the actual installed plugin and runtime contract. Physical objects and approved Green Lantern constructs have their separate mesh exceptions; ordinary energy should not become a mesh shell by default.

## Keep the body performance in command

Put the charge, intention shift, release and recovery in the shared Eclipse timing contract before filling the frame. If the hand pauses to aim, the formation should help reveal that aim. If the body changes direction, decide whether the formation follows immediately, lags intentionally or breaks away. An unexplained mismatch between body and energy usually reads as a synchronization bug.

Review three views: intended camera, neutral side view and a view that exposes depth. A formation that looks like a ring in one frame may be a flat stack that collapses from the next angle. A beam that appears to contact the target might terminate far behind it. A trail can visually bridge an edit even though its emitter has teleported. These are scene questions, not problems solved by increasing brightness.

## Timing and cleanup exercise

Set a fixed baseline for the route and vary only the spacing of visible elements along it. Compare evenly distributed marks with a deliberate compressed gathering phase and a more separated release. Keep total element count unchanged so the comparison tests motion organization rather than density. Then vary lifetime while preserving the timing. Long residuals can communicate accumulated energy, but they can also obscure the recovery and next playable state.

Create a cleanup checklist at the shot boundary: no remaining unintended emitters, no trails spanning a reset, no persistent camera ownership, and no lingering sound caused by an abandoned effect. These are proposed acceptance tests; no live runtime was exercised in this session. An interruption should have a designed visible outcome and a verified resource cleanup outcome, which are related but not identical.

Accept the formation when a reviewer can identify the origin, travel direction, target and release moment without the script. If they cannot, reduce simultaneous routes, widen the negative space around the hands or shift the camera before adding detail. Ask Claude to report the exact failed reading and its repair. “More cinematic particles” is not a sufficient revision instruction because it does not identify the relationship the shot is missing.
''',[8,10,15,31])
sources=[
 dict(id='S24',title='Creators Society interview with Joel Crawford and Januel Mercado',url='https://www.creatorssociety.net/animation-podcast-blog/joel-crawford-januel-mercado',scope='Transcript 31:13–35:31; animation/camera choices tied to character point of view',state='primary director interview transcript read; no audio or film review'),
 dict(id='S25',title='Chris Williams — What is the best workflow for animating a shot?',url='https://www.animationmentor.com/blog/whats-the-best-workflow-for-animating-a-shot-/',scope='Article body on Spider-Man 2 falling fight event hierarchy and workflow',state='primary animator article body read; no film playback'),
 dict(id='S26',title='Anthony Wong — Building Appealing Character Poses',url='https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/',scope='Written tutorial on pose intention, silhouette, line and flexible controls',state='primary animator article body read; embedded video not viewed'),
 dict(id='S27',title="Eric Jacobus — Real Life Tekken JIN KAZAMA's Karate",url='https://www.youtube.com/watch?v=T6wnbfVDmVE',scope='Official channel metadata; 36 sample slots / 34 distinct source timestamps, three sheets',state='video-only download and sampled visual review; no continuous playback or audio'),
 dict(id='S28',title='Disney — Swoop: Animating Characters Along a Path',url='https://cdn.disneyanimation.com/uploads/publications/swoop-animating-characters-along-a-path/siggraph23talks-22_Swoop.pdf',scope='Two-page SIGGRAPH 2023 paper, full text read; internal Maya tool',state='primary studio paper body read; no tool execution or footage review'),
 dict(id='S29',title='Derek Lieu — Good Transitions Make Great Trailers',url='https://www.derek-lieu.com/blog/2018/2/24/good-transitions-make-great-trailers',scope='Article body on transitions between story sections',state='creator article body read; embedded examples not viewed or heard'),
 dict(id='S30',title='Derek Lieu — Tension and Trailer Stopdowns',url='https://www.derek-lieu.com/blog/2020/1/10/tension-and-trailer-stopdowns',scope='Article body on tension, release and stopdowns',state='creator article body read; embedded examples not viewed or heard')]
for s in sources:s.update(session='003',derived_word_budget=200,summary_policy='Short source anchor only; remaining exercises are original proposals. No verbatim quotation.')
allnames={int(p.name[:2]):p.name for p in L.glob('[0-9][0-9] *.md')}
allnames.update({n['n']:f"{n['n']:02d} {n['title']}.md" for n in notes})
src={s['id']:s for s in sources}
for n in notes:
 p=L/allnames[n['n']]
 if p.exists():raise RuntimeError('Refusing to overwrite existing study '+p.name)
 t=f'---\ntitle: {json.dumps(n["title"])}\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, studio-mastery]\n---\n\n# {n["title"]}\n'+n['body'].strip()+'\n\n## Sources and local evidence\n\n'
 for sid in n['sources']:
  s=src[sid];t+=f'- [{s["title"]}]({s["url"]}) — {s["state"]}.\n'
 if n['n']==30:
  for name in ['overview','first-combo','side-kick']:
   t+=f'- [{name} sampled contact sheet](Media/T6wnbfVDmVE-{name}-sheet.jpg)\n'
  t+='- [Exact sample receipt](Records/session003-video-samples.json)\n'
 t+='\nRelated:\n\n'
 for num in n['peers']:t+=f'- [{allnames[num][3:-3]}]({quote(allnames[num])})\n'
 t+='- [Lane index](INDEX.md)\n'
 p.write_text(t,encoding='utf-8')
p=L/'INDEX.md';t=p.read_text(encoding='utf-8')
t+='\n\n## Session 003 — stylized action and real-reference translation\n\nSeven new studies connect primary creator accounts with concrete cinematic exercises. One official Eric Jacobus video supplies sampled human-action evidence; the remaining studies use clearly bounded written primary sources. No continuous video or audio review and no implementation test occurred.\n\n'
for n in notes:t+=f'- [{n["title"]}]({quote(allnames[n["n"]])})\n'
t+='- [Session 003 evidence and limits](Session%20003%20evidence.md)\n'
p.write_text(t,encoding='utf-8')
(R/'session003-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session003-sources.json').write_text(json.dumps(dict(date='2026-10-25',session_start_utc='2026-10-25T10:29:35Z',sources=sources),indent=2,ensure_ascii=False),encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'))
for s in sources:
 if not any(o['id']==s['id'] for o in ledger['sources']):ledger['sources'].append(s)
ledger['session003_limits']='Six fresh written primary sources plus one official creator video; 36 inspected sample slots / 34 distinct timestamps. Original proposed exercises, no continuous/audio/implementation review.'
(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
print('Wrote seven new studies, source ledger and owned index.')
