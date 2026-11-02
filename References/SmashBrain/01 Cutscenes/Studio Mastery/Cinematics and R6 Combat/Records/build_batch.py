from pathlib import Path
import json, hashlib, re, datetime, os, urllib.parse

ROOT = Path(__file__).resolve().parents[1]
V = Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain')
DATE = '2026-10-25'
BASE = '01 Cutscenes/Studio Mastery/Cinematics and R6 Combat'
notes = []

def add(name, title, sources, peers, body):
    notes.append(dict(name=name, title=title, sources=sources, peers=peers, body=body.strip()))

add('01 Information release inside an unhurried cutscene', 'Information release inside an unhurried cutscene', ['S04','S06'], [2,3,11,14], r'''
## The directing problem

A cutscene feels rushed when a new idea arrives before the viewer has located, understood, and emotionally registered the previous one. Its total duration is a poor diagnosis. A forty-second scene can still rush every important action while spending twenty seconds on an empty orbit. This study proposes an information schedule for SMASH; it is not an account of an implemented scene.

Use three fields for every beat: what the audience already knows, what changes, and what image proves the change. Consider a hypothetical rooftop confrontation. The audience first needs the gap between the fighters and the dangerous edge. Next it needs the attacker's decision to cross that gap. Then it needs the defender's recognition, the airborne approach, contact, and a changed relationship after impact. If the opening camera conceals the gap, a longer windup cannot repair the missing spatial information.

## A practical forty-second paper cut

Write a six-beat version before assigning exact seconds. Establish the rooftop and both characters; let a small defensive adjustment reveal tension; show a deliberate preparation; release one decisive action; give the consequence a readable image; return to the character's choice about what happens next. These are proposed dramatic functions, not a mandate for six shots. Several functions can happen in one composition.

Create a two-column paper edit. The left column contains a plain sentence a first-time viewer should be able to say afterward. The right column identifies the visible evidence: a foot nearing the parapet, a torso coiling, an opponent tracking upward, or a recovery that changes who controls the space. Reject sentences supported only by dialogue or by your knowledge of the script. An image that merely looks expensive does not automatically communicate the intended event.

Assign provisional durations only after this pass. Use available runtime as a budget for understanding. A complex two-person change of position needs more orientation than a single fist tightening. Do not scale every shot proportionally to reach forty seconds. Expand the beat where viewers lack information, and shorten repetition where they already know the answer. Keep an alternate shorter cut as a diagnostic, even when the requested final runtime remains fixed.

## Three-read exercise

Build a rough sequence from still poses or existing authorized captures. First, view it without explanatory text. Write the sequence of events from memory. Second, inspect where the eyes must travel between shots: left edge to center, close face to tiny distant target, ground to apex. Third, view it with temporary sound. If sound alone creates the missing causal link, fix the image before treating the mix as finished.

Ask a reviewer what changed in each beat, rather than whether the scene is cinematic. If they describe only camera motion, the camera has become the event. If they understand the action but cannot remember either character's intention, include a decision or response rather than adding another explosion. One useful revision is to remove a redundant hero close-up and spend that time on the defender noticing the threat.

## Defects and acceptance

An empty hold repeats identical information. Repair it with a developing performance or shorten it. An overloaded hold asks the viewer to read a pose, subtitle, bright effect, new environment, and opposing reaction simultaneously. Separate their emphasis. A false pause freezes every layer and feels like playback failure. Keep intentional secondary life or an evolving sound bed while protecting the principal pose.

The proposed acceptance test is comprehension: after one normal-speed pass, the reviewer identifies the threat, the decision, the contact, and the result in order. A second pass may reveal detail; it should not be required to discover the basic action. This is a review design, not a reported audience result.

## Source boundary

Derek Lieu discusses pacing by ideas and sections rather than runtime alone, and evaluates shots by their purpose and audience. The schedule, rooftop scenario, tests, and revision rules here are original production proposals. See S04 and S06 in [[Sources and evidence limits]].
''')

add('02 Build anticipation apex and aftermath with different jobs', 'Build anticipation apex and aftermath with different jobs', ['S03','S04'], [1,4,7,9], r'''
## Separate three kinds of time

Preparation, suspension, and aftermath are often treated as one instruction: slow it down. They solve different problems. Preparation makes intention legible. Suspension can expose a changed shape or a moment of uncertainty. Aftermath allows force and character response to resolve. When all three use the same ease, pose, and duration, a powerful action becomes a repeated breathing loop.

For a proposed R6 jumping haymaker, write a distinct question above each interval. Preparation asks whether the body is loading for upward travel and rotation. The airborne interval asks where the attacker is going and which side will strike. Aftermath asks where the momentum went. This prevents a long charge effect from substituting for bodily preparation and prevents a frozen fist from substituting for a landing.

## Design the contrast before curves

Create five rough poses: attentive stance, compressed load, release, airborne orientation, and received landing. Add a sixth only when a missing directional change needs explanation. The compressed pose should support the chosen launch: a body pitched and gathered for a high jump cannot be merely a straight torso translated downward. R6 has rigid leg blocks, so communicate gathering through hip rotations, stance, root height, arm placement, and torso angle without suggesting nonexistent knees.

Treat the apex as a region of changing relationships rather than an arbitrary stop. The torso may continue orienting while upward travel slows; the attacking arm may remain delayed until the body has presented the target line. Avoid a uniform time freeze across root, limbs, camera, particles, and cloth. If the art direction calls for a graphic hold, mark exactly which components are held and which remain active. See the dedicated cadence study for that contract.

For aftermath, draw the direction the torso would continue after the fist passes its contact point. Decide how the support foot, second foot, torso, and free arm receive that continuation. The answer can be exaggerated, but it must be visibly related to the preceding action. An unrelated chest bounce does not create weight. A clean recovery may be small if the character is exceptionally controlled; scale alone is not the criterion.

## Timing experiment

Make three offline timing sketches using identical poses and camera. In A, lengthen only preparation. In B, restore preparation and add time around the airborne orientation. In C, restore both and lengthen the receiving/settling interval. Keep the contact event at a documented reference time in each version so the reviewer can compare causes rather than lose track of the shot.

For each sketch, ask a different question. Does A improve prediction or merely announce the move too early? Does B reveal rotation or make the character appear to hover? Does C make the impulse believable or delay the next readable intention? Choose a combination based on those answers. Do not average the three automatically, and do not infer competitive gameplay timings from this cinematic exercise.

## Diagnose the false solutions

A giant anticipation followed by a tiny displacement makes the body overpromise. A tiny anticipation followed by a dramatic high jump can look externally puppeteered. A long apex with no continuing orientation looks suspended by a wire. A landing with a root-height correction in a single frame looks like a teleport. A camera shake that begins before visible contact can make a viewer misidentify the impact time.

Review once with effects and sound disabled. Then reintroduce only the contact cue, followed by travel effects, then atmosphere. Each addition should increase clarity without changing what the body appears to do. Stop adding if the reference action becomes harder to name.

## Source boundary and acceptance

Chris Hurtt describes anticipation as preparation for an idea and warns that insufficient preparation can undermine superhuman speed. The phase-specific experiment is original. Acceptance requires distinct preparation, readable airborne orientation, and a recovery causally connected to the impulse; no specific duration is claimed as universal or tested here.
''')

add('03 Camera coverage that proves height and direction', 'Camera coverage that proves height and direction', ['S07'], [1,4,6,10], r'''
## Make the camera prove the action

The latest owner correction is specific: Spider-Man's referenced move jumps high and spins into a super haymaker. A close camera orbit can make a grounded pivot appear airborne, or hide a real high jump. Direction must therefore establish evidence of height and travel before spending that evidence on spectacle. This note is a proposed coverage method, not a measured reconstruction of the reference.

Choose stable visual anchors. A visible launch surface, the attacker's changing separation from that surface, and a target at a comprehensible distance let the viewer relate bodily motion to the environment. A moving camera is allowed, but its motion should not erase every anchor at once. If the floor leaves the frame immediately, a spectator may see only limbs turning against a featureless sky.

## Build three coverage candidates

First create a wide witness camera whose purpose is diagnosis. Keep the full body, launch area, and intended target in frame throughout the phrase. It need not be beautiful. Second create the intended cinematic camera, with composition driven by the scene's emotional purpose. Third create a restrained alternative that retains more ground and target context. Compare all three on the same action rather than tailoring different animation to make each camera look good.

Draw a screen-space path for the root and a separate path for the striking hand. If both remain nearly fixed while the background sweeps violently, the camera is carrying the apparent action. That may be deliberate for a particular shot, but it cannot serve as the only evidence that the body performs a high jump. Use a brief wider entry or an anchored environmental feature to establish the actual event.

Avoid relying exclusively on shadow separation. Shadow direction, contact softness, lighting, and camera elevation can make it ambiguous. Combine it with the visible floor, body scale, relative height against a wall seam, and an understandable landing. These are complementary clues; no single image provides a precise world-space height without a calibrated scene.

## The cut-point exercise

Sketch three versions of the takeoff-to-contact transition. One cuts before release, one during the airborne orientation, and one after the fist has crossed the target line. For each, write what motion the outgoing shot establishes and what the incoming shot must preserve. A cut during rapid rotation can be exciting, but it also creates an opportunity to reverse apparent direction. Mark the character's front, striking side, and travel vector in both frames.

Check the incoming shot at thumbnail size. Can a new viewer find the attacker and target before the contact cue occurs? If not, revise the incoming composition or give it a legible entry. Adding a full-screen flash at the cut may conceal the problem in an edit while worsening it for someone watching on a small screen.

## Common defects

An orbit that circles faster than the character makes spin magnitude unreadable. A wide-angle close-up can inflate the fist while hiding the torso coil. A camera that overshoots the landing makes a planted foot look like it slides. A mismatched focal length can change apparent distance between cuts even when actors are correctly positioned. Diagnose these separately from animation curves.

For review, keep a slate naming camera variant, focal/FOV setting, aspect ratio, and action revision. Ask whether height, rotation direction, contact, and landing remain identifiable without a voice explanation. The final camera may omit some diagnostic detail, but the editing sequence must preserve the event's identity.

## Evidence and limits

Quantic Dream describes camera selection and movement as a distinct staging task over captured performances, supported by its own sequencer. That production separation motivates this exercise; its proprietary tools are not proposed for Roblox. The two existing owner contact sheets were inspected as still samples. They do not establish exact jump height, full rotation angle, or continuous smoothness. Root owns the fresh visual evidence study.
''')

add('04 R6 coil unwind and a legible spin axis', 'R6 coil unwind and a legible spin axis', ['S01'], [2,3,5,6], r'''
## Express rotation through a rigid body vocabulary

R6 cannot borrow the internal spinal curvature, elbow articulation, or knee folds of a film rig. Its torso and limbs remain rigid blocks. The useful translation is not to remove force sequencing; it is to distribute that sequencing across the available root, torso, shoulders, hips, and head. The approved body shape remains intact, including for female characters.

Start by naming the intended spin axis and travel direction in the shot's coordinate system. A high jump with a turn is not automatically a somersault. Do not add a flip because the source is hard to read. Mark uncertain axes as unresolved until the original footage supports a decision. The owner's description establishes a high jump and spin, but does not authorize inventing an exact degree count.

## A proposed six-state action plan

Use states that explain changing relationships: target recognition; load over the chosen support; release with an emerging rotation; airborne reorientation; striking-side delivery; receiving and settling. Within each state, write which body region leads and which follows. For example, the body can begin turning while the striking arm remains gathered, then deliver the arm after the torso has made the direction comprehensible. This is one possible choreography, not the only correct order.

The free arm should have a function: balancing the load, protecting the body, gathering angular shape, or opening during recovery. An arm that makes a decorative circle unrelated to those functions looks procedural. The head should retain or reacquire the target in a way the camera can read. Rotating every joint at the same time and by the same easing function creates a spinning statue rather than coordinated action.

Draw a simple axis marker through the body in diagnostic captures. Compare its direction to the root travel path and the line from attacker to target. If the axis flips unpredictably during interpolation, inspect the rotation representation and authored keys before adding more intermediate poses. Multiple extra keys can disguise a local jump while making the overall arc less coherent.

## Whole-body elasticity without unauthorized anatomy

The owner asks for groove, twist, and feel. In this rig, begin with spacing, relative rotation, silhouette changes, and controlled root compression. Do not infer permission to alter body proportions, add deforming knee geometry, or change the locomotion package. If an exaggerated scale treatment is ever proposed, it requires a separate asset and gameplay compatibility decision; it is not necessary to establish good force sequencing.

Make two three-second studies offline. The first uses synchronized joint timing, intentionally, as a comparison. The second offsets the release of torso, striking arm, free arm, and receiving leg according to a written force explanation. Keep the same endpoint poses and root path. If the second only looks busier, the offsets lack purpose. Revise the lead/follow order rather than increasing their magnitude.

## Diagnosis and review

A torso turning after the fist has already arrived makes the punch feel disconnected. A root rotating steadily while all limbs lock in one shape reads as a turntable. A foot planted during a rotation that demands an impossible leg relationship creates either sliding or joint separation. A landing that erases angular continuation in one frame looks switched off. Each failure should be reported with a time and a visible relationship, not the adjective twitchy alone.

Review from the diagnostic wide view and final composition. The move should preserve its identity when effects are removed: a high jump, a legible turn, a forceful delivery, and a received landing. This is a proposed acceptance gate. No new animation was authored or tested in this batch.

## Source boundary

Wayne Gilbert explains body mechanics through forces and lead/follow breakdowns, including the decisions in a turning jump. The R6 state plan and diagnostic comparisons are original adaptation; his article does not document this game's rig or exact move.
''')

add('05 Foot contacts and landing receivers for rigid R6', 'Foot contacts and landing receivers for rigid R6', ['S02'], [4,6,10,13], r'''
## Contact is an interval with a responsibility

A foot contact is not just a key where a leg touches the floor. It has an entry, a supported interval, and an exit. During the supported interval, either the body moves around the foot, the foot intentionally pivots, or a slip is part of the action. If none of these is declared, small unintended drift will be mistaken for weight transfer.

Create a support ledger for the proposed phrase. Record left support, right support, double support, airborne, and receiving support as time intervals. Add the contact point's intended world location or local relation to a moving platform. This ledger is authored intent, not a physics claim. It gives the reviewer a way to distinguish an intentional skid from a failed plant.

## R6 receiving strategy

Because the legs do not bend at knees, landing compression must be designed through the available hip rotations, stance width, torso angle, and root placement. Use a three-quarter silhouette to detect when a lowered root makes the rigid legs intersect the torso or spread into an unintended split. A conventional articulated rig's squat cannot be copied joint for joint.

Choose a receiving sequence. One foot may catch the travel while the second foot settles the orientation, or both may arrive together for a deliberately heavy landing. Each option should alter the torso response and free-arm behavior. Two identical feet sliding outward while the root sinks will read as a mechanical adjustment unless the shot explicitly depicts loss of traction.

For a powerful character, a short receiving motion can still show weight if the direction and timing are coherent. Do not make every heavy landing slow. Decide whether the character absorbs, redirects, or refuses the force, then show that decision with the available body relationships. The last option still needs a credible visual consequence, such as a strongly controlled body and environmental response, rather than unexplained immobility.

## An offline measurement exercise

In an authorized duplicate or future isolated test, place a visible marker beneath each intended foot contact. Capture the animation with a stationary camera and no effects. For every supported interval, compare the projected foot location against the marker. If scene data are available, measure world-space drift as well. Define a tolerance appropriate to shot scale before measuring; a universal numerical threshold would be misleading.

Separate deliberate pivot from translation. A foot can rotate around a chosen point without traveling across the ground. Track a second landmark on the foot if needed to distinguish that pivot from an arbitrary slide. Then inspect the torso path. A perfect stationary foot is not sufficient if the torso travels through an impossible relationship to the leg.

## Failure tree

If both feet drift together, first investigate root ownership or an overall timing mismatch. If one foot pops only at contact entry, inspect the transition into the support constraint or authored pose. If the feet hold but the body snaps, examine the root/hip relationship and any conflicting constraints. If the final camera alone produces apparent sliding, compare the stable witness view before changing animation.

Never fix a contact defect by silently changing approved movement behavior. This study concerns a proposed authored action. BZ1 Movement Pack322 and flying locomotion remain untouched. The latest M1 recovery is 1.1 seconds; that gameplay value is context, not permission to retime it to match a cinematic exercise.

## Acceptance and evidence

A reviewer should be able to label the support intervals from normal-speed playback and then confirm them in focused frames. The landing must preserve rigid R6 construction, avoid interpenetration, and visibly receive the preceding travel. Joseph White's tutorial article discusses reference-led force studies and contact-aware blocking. Its Maya rig workflow is a source of principles, not an assertion that R6 has the same controls. No contact measurement was performed here.
''')

add('06 Two actor causality before impact spectacle', 'Two actor causality before impact spectacle', ['S03'], [3,4,5,8], r'''
## Protect the causal order

An attacker moves, contact occurs, the defender receives force, and a consequence develops. Animation often breaks this chain by letting the defender recoil before contact or by keeping both actors on separate timing clocks. The viewer may not identify the exact frame, but the action feels weightless or staged. A large flash can hide the crossing point without restoring causality.

For each proposed interaction, write a shared event table with identifiers rather than relying on two filenames of equal length. Include approach commitment, first authorized contact, any constrained carry, release, defender travel, and both recoveries. The table should distinguish visual events from gameplay decisions. A cinematic contact frame does not itself authorize damage or additional stun.

## Apply the current exception narrowly

The owner's Spider-Man X instruction permits approximately 0.6 seconds of carry and pin before launch for this particular move, and calls for knockback rather than knockdown. It is an exception to the general X/C/V brief-hold limit, not a template for every ability. The reference's fire is replaced by air/force and dust. Preserve that scope when writing a scene or prompt; do not generalize it from a visually similar attack.

Build a two-character diagnostic in neutral colors. Keep the contact region visible and place a small event marker in the review capture only. At the contact event, identify which body point delivers force and which body region first receives it. Then decide how the rest of the defender follows. A single rigid root translation may serve a rough block, but the authored response needs a deliberate bodily shape and orientation.

## A reaction timing comparison

Prepare three hypothetical timing variants without changing the root trajectories. In the first, the defender's torso begins responding before the contact event. In the second, its response begins at the event. In the third, the first receiving region moves at contact and a larger body response develops afterward. Compare the sense of causality at normal speed. The purpose is to discover the appropriate sequence for this shot, not to assume that one fixed delay suits every strike.

Treat a deliberate flinch separately. A defender may anticipate danger before being struck, but that anticipation should look like avoidance, guarding, or recognition rather than the result of an impact that has not happened. Label it as such in the event table. A guard raised early can make the scene more intelligent; a head thrown backward early makes the punch miss its cause.

## Constraints and release

During a carry, document the relation between actors and the event that ends it. The attacker cannot appear to drag the defender by a contact point that visibly loses contact. At release, check both position and velocity continuity in a future implementation. If the defender changes direction abruptly, identify the new visible force or revise the transition. A cut does not excuse an unexplained trajectory in adjacent shots.

Recovery is part of the pair. If the attacker settles while the defender is still traveling, preserve their shared geography. If the camera follows the defender, return to the attacker through an establishing cue rather than a mysterious reposition. The audience should understand who controls the space afterward.

## Review limits

Use an effects-off pass to inspect contact and a final-effects pass to confirm that the relationship survives. Reject a version where the strongest frame is completely obscured and the reviewer must infer whether the hit connected. Chris Hurtt explicitly identifies premature impact reactions as an animation error. The event table, variants, and SMASH-specific exception handling here are original procedures. No paired runtime or hit detection was tested.
''')

add('07 Graphic holds without accidental stutter', 'Graphic holds without accidental stutter', ['S02'], [2,4,10,13], r'''
## Name the held layer

Stylized animation can use held poses, abrupt changes, and uneven spacing deliberately. A whole shot that updates irregularly because its clocks disagree is a different result. The practical distinction is a written cadence contract: which layer holds, when it changes, and what remains continuous. This study does not prescribe a universal anime frame rate or claim that lowering playback rate improves animation.

Separate the body pose, root travel, camera transform, camera lens/FOV, target reaction, effects simulation, and sound timeline. A chosen graphic pose might hold while a camera continues its move. That combination can work, but it can also expose a body that appears to skate through space. Test it as an artistic choice instead of accidentally producing it during export.

## Design a limited cadence experiment

Take a short proposed airborne orientation and create three review versions. Version A uses continuous interpolation throughout. Version B holds the body pose at selected authored moments but retains the same root and camera path. Version C also adjusts root spacing around those held moments so the body is staged as a graphic event rather than dragged through space. Keep the overall action duration and contact event comparable.

Review all three at the intended final playback rate. Do not judge only by frame stepping, where an awkward temporal pattern may look like a collection of attractive poses. Then inspect the same interval frame by frame to locate the cause of any pop. A deliberate hold should have a purposeful exit pose and a readable directional change; random repeated or missing frames do not create a consistent visual language.

Add a simple frame counter to diagnostic captures. If identical frames appear at uneven intervals across every layer, investigate the capture or playback pipeline before editing animation. If only one joint moves unexpectedly, inspect its keys or constraints. If motion becomes inconsistent only after import, compare time conversion and resampling against the authored sequence.

## Why breakdowns still matter

A hold does not remove the need to explain how one pose leads to the next. The next visible image must communicate the chosen path, even when intermediate images are omitted. For a spinning haymaker, preserve the attacking side and orientation through the pose sequence. A transition that suddenly swaps the visible shoulder can look like a direction reversal rather than a stylized turn.

Use a pose-strip review to test this explanation. Arrange only the chosen visible poses in order, mark the target side, and ask whether the sequence implies the intended movement. Then return to timed playback. The strip checks structural logic; playback checks rhythm. Neither replaces the other.

## Defects and decision rules

Do not add camera shake to hide a cadence error. Do not offset every limb by a random number of frames to create apparent organic motion. Do not treat an exported constant-frame-rate video as proof that the scene's authored clocks agree. Record the source rate, the intended display cadence, and the sampling method separately.

A useful acceptance question is whether the reviewer can identify the exact deliberate hold and explain its dramatic purpose. If the answer is only that the clip looks choppy, the contract has failed. If smooth and stylized variants are equally readable, select on the scene's intended visual language and consistency with adjacent shots, not on a claim that one is inherently more professional.

## Source and evidence boundary

Joseph White's article describes deliberate breakdown design before splining. This motivates planning transitions explicitly. The cadence matrix, layer separation, and diagnostic exercise are original proposals. Root separately studies the official Spider-Verse source; this note does not claim to reproduce that film's techniques or attribute a fixed character frame-rate rule to it.
''')

add('08 Direct nonmesh VFX around the body performance', 'Direct nonmesh VFX around the body performance', ['S08'], [2,3,6,10], r'''
## Give each effect an editorial job

For a cutscene, an effect is directed well when its formation, motion, emphasis, and disappearance support the audience's understanding. Adding every available layer at impact creates a bright event but may erase the character action that earned it. Begin with a body-only cut and assign each proposed layer one job: announce intent, show travel, locate contact, reveal released force, or settle the environment.

The current SMASH rule favors spatial non-mesh effects: ParticleEmitters, Beams, Trails, authored flipbooks, and related native presentation. Green Lantern constructs are an explicit exception; physical props and sets can use meshes. This is not a rule that effects must look flat. Their origins, directions, depth ordering, and lifetimes can make them occupy space without decorative effect meshes.

## A haymaker effect score

For the owner's air/force version, propose a restrained white fist trail during delivery, skid dust where the receiving support moves, radial impact lines at the contact event, and a wind/dust response that expands into the surrounding space. Small red or blue accents may carry character identity. These are the requested vocabulary, not an implementation claim or permission to restore fire.

Write the onset and ending condition of each layer relative to named action events. A trail should follow a documented attachment path and stop generating when the delivery ends; its residual segments can decay afterward. Contact lines should originate at the visible contact location. Ground dust should respect the ground plane and the point of support rather than follow the fist through the air.

Distinguish formation from motion. A ring that simply scales up is not automatically a convincing pressure front. Define whether its leading edge accelerates, fades, breaks, or changes thickness, and how those changes support the moment. Use a few readable stages rather than many unrelated emitters. If a textured billboard reveals its plane from the final camera, adjust its role or orientation strategy instead of hiding it beneath more layers.

## Occlusion rehearsal

Capture a body-only diagnostic, then add the travel layer, then contact, then aftermath. At each stage, mark whether the viewer can still identify the striking hand, torso orientation, target response, and landing. The exact screen-coverage budget should come from the shot and target display; no universal percentage is asserted here.

Use a dark and a bright background test in a future isolated scene. A white force streak may disappear against sky or dominate a dim interior. Check reduced effects settings as well. If removing a secondary layer changes the apparent direction of the strike, that layer has become essential information and needs a more reliable representation.

## Forge and timing boundaries

Forge remains the primary effect authoring tool. The earlier source audit found version and export-contract questions, so a proposed sequence must record the plugin asset, exported data, runtime revision, and cleanup behavior separately. Do not assume that a method signature alone proves a parameter affects playback. Do not clear global runtime state merely to end one cutscene.

Eclipse should supply named animation/camera events to the effect score; a Blender interchange pass must preserve those event times or explicitly remap them. If the contact event moves, regenerate dependent timing rather than manually nudging only the brightest layer. A visually attractive preview is not evidence that cancellation, actor removal, or skipped playback cleans up correctly.

## Acceptance and limits

The final effect should make the body's direction easier to read and leave enough visual space for consequence. Confirm lifecycle behavior in a later authorized test. This batch read the existing Forge dossier and proposes a directed score; it did not run Forge, export an effect, or measure GPU cost. The source anchor is the earlier creator/runtime audit, not a fresh claim about the active installed version.
''')

add('09 Sound perspective and quiet time across a cinematic', 'Sound perspective and quiet time across a cinematic', ['S09'], [1,2,6,12], r'''
## Sound participates in the same cause and effect

A cinematic mix can make anticipation feel intentional, contact feel decisive, and aftermath feel spatially connected. It can also falsely announce an impact before it occurs or replace every distinction with maximum loudness. Direct the sound through the same event table used by animation and effects, while keeping the review of audio separate from visual evidence.

No audio was reviewed in this research batch. The following is an original sound-planning exercise. It does not describe the sound of the owner's clip. The owner has separately rejected an obnoxious Battle Beast hit sound; do not reuse that as a default reference for power.

## A perspective plan

For a rooftop scene, decide whether the listener is primarily attached to the spectator camera, an actor, or an editorial perspective. A camera cut does not require every ambience to jump in the stereo image. Conversely, an extreme close-up may justify emphasizing a small movement or breath. Write the intended relationship for each shot so that sound changes have reasons beyond matching camera distance literally.

Keep an environmental bed across the scene unless a dramatic change calls for its interruption. An abrupt ambience hole can make two visually continuous shots feel like different locations. When a forceful action briefly reduces environmental detail, preserve a deliberate return path. The absence of sound should read as a designed contrast rather than a missing stem.

Create separate provisional layers for movement, contact, force release, environment, voice, and music. Give each a priority during every beat. If a voice line carries the character's decision, another layer should not obscure it simply because the move is visually large. If contact must be unmistakable, avoid filling the preceding moment with equally sharp transients.

## Synchronization exercise

Place a temporary neutral click at the agreed visual contact event in an offline edit. Use it to compare event alignment, then remove it from the deliverable. Judge the actual contact sound in context rather than aligning only its waveform beginning: a file may contain a quiet lead-in before its perceptual attack. Record the chosen perceptual alignment and the file's offset separately.

Test the sequence once with movement and contact only, once with environment, and once with the full mix. If the action feels clear only with music, investigate whether music is masking weak staging. If all versions feel harsh, reduce competing layers and inspect the sound choice before simply reducing the master volume. A quieter harsh sound can remain harsh.

For a later playback review, use a modest listening level and more than one available playback device. Check that voice and critical cues remain intelligible without forcing the listener to raise volume. This is a proposed review, not a measured loudness specification; platform delivery requirements must be verified for the actual destination.

## Failure diagnosis

A pre-contact boom moves perceived impact earlier than the animation. A long low-frequency tail can swallow a recovery beat. Repeating the same whoosh for every limb makes the body sound mechanically assembled. An abrupt cutoff at a camera cut reveals the edit. A cinematic that ends with a different ambience level from gameplay can make the return feel broken even when the camera transition is smooth.

The acceptance test is continuity of intention and space: the sound should reinforce the event order, maintain intelligibility, and return control without an accidental sonic discontinuity. In a future implementation, cancellation and skip behavior need their own audio cleanup check.

## Source boundary

In the GANG interview, Naughty Dog's audio team describes matching cinematic and gameplay mixes and treating ambience perspective carefully. The proposed rooftop cue plan and tests are original; Roblox is not assumed to have their custom audio system, and no mix has been produced here.
''')

add('10 One timing contract across Eclipse Blender and Forge', 'One timing contract across Eclipse Blender and Forge', ['S08','S10'], [5,7,8,13], r'''
## Prevent silent agreement by coincidence

Two files that are both three seconds long may disagree about when the fist contacts, when the camera changes, or when an effect stops. A useful interchange contract names events and records how their times are represented. Eclipse remains the primary animation and camera tool, Blender supports justified preparation/interchange, and Forge authors effects. This note defines a proposed handoff rather than repeating the existing tool comparison.

Create a scene timing sheet containing a scene identifier, revision, source frame rate, time origin, action duration, and named events. Each event needs a time in seconds, an optional frame index with its rate, and a short visual definition. Contact should mean something observable, such as the first frame the striking surface reaches the agreed target region, rather than whatever key is named impact.

## The three clocks

Distinguish authoring time, exported sample time, and runtime playback time. A conversion can preserve the first and last frame while shifting an intermediate event through interpolation or sampling. A speed adjustment can preserve event order while changing intended holds. A camera FOV curve can be omitted even when camera positions transfer correctly. Test these as separate fields.

Build a short future witness with a planted interval, an airborne turn, a named contact event, a camera change, and one obvious non-mesh effect. This is deliberately small enough to inspect completely. Compare source and imported event positions before using the same pipeline on a forty-second cutscene. The earlier Eclipse bridge dossier records an experimental FOV exporter; experimental status requires verification in the chosen release, not a promise that every lens property is covered.

Use a single explicit offset when a destination starts at a different time origin. Do not accumulate unrelated manual nudges in animation, camera, and effect tracks. If an event's intentional timing changes, update the timing sheet revision and all dependent tracks. Preserve the prior revision so a reviewer can determine whether a mismatch came from export or from a creative edit.

## Ownership during playback

Declare which system writes each transform or state. A visually correct animation can twitch if a second system also updates the root or camera. Define ownership acquisition, active interval, and release, plus what happens on interruption. Research notes cannot certify this runtime behavior without inspecting the current implementation.

For effects, distinguish beginning an emission, retaining emitted particles, ending generation, and destroying or returning owned instances. A completed animation does not guarantee that every effect has finished. Conversely, global cleanup can destroy another actor's active effect. The existing Forge source audit highlights the need to pin runtime/export behavior; use that audit rather than guessing from an installed filename.

## Proposed acceptance matrix

Compare the witness in the authoring tool, exported/imported representation, and later authorized runtime. For each stage, inspect root trajectory, support contacts, torso/limb orientation, camera transform, FOV, event alignment, and effect end behavior. Mark a field untested if the stage was not executed. A successful file write is only an export result.

Run once from the beginning and once from a supported seek or preview position if the tool allows it. Some stateful effects need initialization that a timeline scrub does not reproduce. Record that limitation instead of treating scrub appearance as final playback. Include cancellation and repeat playback only in a later authorized isolated test.

## Completion criteria

The handoff is acceptable when event correspondence is explicit, visual differences are explained, and the receiving environment has been checked at normal speed. Hashes and matching durations help identify artifacts but do not prove performance quality. This research batch proposes the matrix and reuses earlier creator-source audits; it did not connect Eclipse, Blender, or Forge, author a scene, or test the interchange.
''')

add('11 Trailer story chunks that sell the playable experience', 'Trailer story chunks that sell the playable experience', ['S05','S06'], [1,3,9,12], r'''
## Choose a promise before choosing spectacular footage

A SMASH trailer can contain many recognizable characters and still fail to explain why playing is appealing. The useful starting point is a promise about the experience: readable superhero confrontations, expressive movement, satisfying exchanges, or social rivalry. Choose a specific promise for each trailer rather than treating a roster montage as sufficient evidence of every promise.

This is a hypothetical trailer-planning exercise. It does not imply that unimplemented abilities, characters, or visual polish exist in the live game. Every proposed shot needs a production state: available capture, planned capture, animatic, or unavailable. A beautiful concept shot should not quietly become proof of current gameplay.

## A four-chunk paper structure

For a proposed forty-five-second gameplay-oriented trailer, sketch four chunks without exact cuts. First make the arena confrontation legible. Then demonstrate one satisfying exchange with a clear beginning and result. Next show a meaningful contrast in character behavior or tactical response. Finally deliver a concise climax and a clear destination or next action appropriate to the release state.

Each chunk needs a one-sentence claim and supporting footage. A high-jump spinning haymaker might support explosive vertical aggression. A grounded defensive response might support counterplay. Two differently colored explosions do not necessarily support different playstyles. If the difference exists only in a title card, obtain a better capture or narrow the claim.

Avoid equal screen time as a default. A character whose behavior is immediately understood may need less setup than one with a spatially complex ability. Give the shot enough time to communicate its role and move on when it has done so. Keep a separate roster showcase format if the purpose is collection and recognition; it serves a different audience question.

## Capture requirements from the paper edit

Translate each claim into a capture brief with subject, action, framing, entry condition, exit condition, and forbidden distractions. For the haymaker exchange, the brief should preserve the high jump, turn, target relation, and aftermath. Do not capture only the explosion and assume editing will reconstruct missing mechanics.

Ask for handles before and after each useful event so the editor can choose rhythm. Preserve an uncut witness of the action as an internal truth check, even if the trailer uses tight cuts. This helps distinguish editorial compression from a capture that never contained a coherent exchange.

Choose a contrasting shot because it adds information. A quiet pose can restore attention before a major action. A close-up can establish intention. A wider shot can establish scale or counterplay. Repeatedly replacing each shot with a louder one removes the contrast that makes the climax feel larger.

## Test the claim without insider knowledge

Show a rough paper cut or animatic to a reviewer who is not carrying the whole design document in memory. Ask what the player appears to do, what seems distinctive, and which moment makes them want to see more. Do not lead them with the intended answers. If they describe a film rather than a playable arena, decide whether that is appropriate for this trailer's stated purpose.

Watch once muted. The core action should remain comprehensible, especially for feed previews. Then watch with sound to judge emphasis and pacing. A subtitle or card should add information the image cannot efficiently carry, rather than restating every visible action.

## Source boundary and delivery

Derek Lieu organizes material into story chunks and asks whether choices convey the game's experience to the intended audience. The four-chunk SMASH brief and capture requirements are original. No trailer was edited, no claims were audience-tested, and no distribution requirements were verified in this batch. Use the companion export-QC study before calling a later render final.
''')

add('12 Cutscene and trailer delivery review by actual export', 'Cutscene and trailer delivery review by actual export', ['S11'], [9,10,11,13], r'''
## The timeline is not the deliverable

A correct editor preview does not prove the exported file contains the same audio, framing, timing, or final frame. Review the actual file that will be shown. This is especially important when a cutscene is repackaged into a trailer, vertical clip, or loop: old edit boundaries and overlays can survive in ways that are easy to miss while focused on animation.

Define a delivery sheet before export. Record destination, aspect ratio, dimensions, intended frame rate, audio layout, captions, revision, and the exact filename. Verify current destination requirements when there is an actual delivery; this research note does not freeze platform rules from an older article.

## A layered review pass

Start with one uninterrupted normal-speed viewing of the export. Write down only defects that affected understanding or continuity. Do not stop every second; constant interruption hides pacing problems. Next perform focused inspection around cuts, contact events, subtitle changes, title cards, and the final frames. Then listen separately for pops, missing stems, inconsistent ambience, and perceptual sync.

Compare the export's opening and ending with the intended timeline range. A few blank frames, a disappearing end card, or a clipped sound tail can make an otherwise polished sequence feel unfinished. Check that the file includes the intended full mix rather than an isolated stem. The presence of an audio track alone does not prove the correct content is in it.

Inspect the image edges for capture indicators, cursors, debug text, or UI that belongs to an internal test. Do not indiscriminately remove gameplay UI if it helps communicate actual play; decide on that role during the capture brief. Preserve Theme089/Inked Steel when UI is shown, and do not invent a new interface solely to make the trailer appear more cinematic.

## Reframing is a new composition

For a vertical derivative, identify the attacker, target, contact region, and important text in the actual crop. A centered crop of a wide combat shot may remove the defender or the launch surface. Reframe or choose different coverage if the action no longer reads. The smaller version needs its own normal-speed review, not just a successful encoding log.

Check subtitles as timed visual elements. Current owner preference is white text without a background block. If a particular shot makes that treatment unreadable, identify the background conflict and propose a compatible adjustment for review rather than silently replacing the approved style. Keep text away from likely platform overlays and verify the destination at delivery time.

## Frame-rate and cadence diagnosis

A deliberate animated hold is not the same as an accidentally duplicated frame during conversion. Compare the cadence contract with the exported result. If a movement becomes uneven only in the export, inspect source rates, resampling, and timeline settings before revising the animator's keys. A file can report a nominal rate while containing repeated images.

When an issue is found, record its time, expected behavior, actual behavior, and the narrowest responsible stage. Re-export only after correcting that stage, then review the new actual file. Do not assume an unchanged region remained correct if the export preset, range, or mix changed globally.

## Completion evidence

The final handoff should name the reviewed file and its revision or hash, the review modes completed, and any unresolved defects. Static metadata checks, normal-speed visual playback, audio listening, and frame inspection are separate evidence states. No render or audio was reviewed for this note.

## Source boundary

Derek Lieu's export-QC article identifies issues including mixed frame rates, accidental flash frames, audio sync, overlays, and aspect ratios. The proposed SMASH delivery sheet and review order are original. Older platform-specific requirements in that article are not adopted as current requirements.
''')

add('13 Diagnose twitching with controlled comparisons', 'Diagnose twitching with controlled comparisons', ['S02','S10'], [4,5,7,10], r'''
## Replace a vague defect with an observable relationship

Twitchy is a useful first reaction but a poor repair instruction. It can describe a joint popping, a root snapping, competing transform writers, camera motion, cadence conversion, or a poorly designed series of poses. Those failures require different fixes. Before changing keys, identify what moves unexpectedly, relative to what, and in which representation the problem first appears.

Use a short repeatable segment rather than rerendering a whole cinematic after every guess. Select the smallest interval containing the defect plus enough lead-in and recovery to show its cause. Keep the same source revision and capture conditions while comparing. A different camera or playback speed can disguise a defect without resolving it.

## A four-view diagnostic

Review the authoring preview, an exported/imported representation, a stable witness camera, and the final directed camera. These are proposed review views; they were not executed in this batch. If the authoring preview already twitches, investigate authored poses, curves, constraints, or rig behavior. If only the imported result does, inspect sampling, rotation conversion, hierarchy, and timing. If only the final camera creates the impression, separate camera motion from actor motion.

Record the body region and event. A head pop before impact suggests a different cause from both feet shifting during an otherwise stable hold. Note whether the discontinuity repeats at the same authored time. A deterministic defect points toward content or conversion; inconsistent runtime behavior suggests timing, state, or ownership issues requiring current code inspection. That distinction is a hypothesis to test, not a conclusion drawn from one capture.

## Avoid the extra-key trap

Adding many keys around a visible pop can increase control, but it can also encode compensating motion that fights the underlying error. First inspect whether an unintended key, abrupt constraint switch, or rotation representation caused the jump. Preserve a copy of the clean baseline and make one targeted change. Compare the result at normal speed before accepting it.

For rigid R6, also check whether the desired silhouette is achievable with the current body. A leg block intersecting the torso during a deep crouch is not necessarily a curve problem. A pose borrowed from an articulated rig may need redesign. Keep body proportions, catalog hair, and approved locomotion rules intact while diagnosing the authored move.

## A minimal defect receipt

Record the artifact path, revision, interval, review mode, expected relation, observed relation, likely stage, attempted correction, and remaining uncertainty. For example: during the receiving interval, the planted right foot translates while the floor marker remains fixed; the root trajectory is continuous; cause not yet isolated. This is more actionable than simply demanding smoother animation.

Pair every proposed correction with a falsification check. If the hypothesis is camera-induced sliding, a stable witness view should remove the impression. If it remains, return to body/support diagnosis. If the hypothesis is a timing conversion, source and destination event markers should diverge at the defect. If they agree, inspect another mechanism.

## Acceptance and source boundary

The repair is accepted only when the identified relationship improves without breaking neighboring events, the full phrase reads at normal speed, and the export/runtime stage actually required by the task has been checked. A successful script run or a lower curve error is not visual approval.

Joseph White's article discusses unintended keys and contact problems during polish. Earlier Eclipse transfer research separates export from receiving behavior. The diagnostic matrix and receipt format are original. This note reports no tested fix and cannot certify the current Claude-generated animation without inspecting that actual artifact.
''')

add('14 A director packet Claude can execute and falsify', 'A director packet Claude can execute and falsify', ['S01','S07'], [1,3,8,13], r'''
## Make the brief an executable set of decisions

A long prompt is useful only when it changes what the assistant inspects, authors, and rejects. Replace repeated demands for perfection with a compact director packet that carries the reference, current project constraints, event logic, camera purpose, and acceptance evidence. The packet should help Claude identify an incorrect interpretation early, before polishing it.

Start with the exact intended action in ordinary language. For the current reference, that includes jumping high and spinning into the super haymaker. Add a rejected interpretation: a low forward lunge alone does not satisfy the brief. This negative example is useful because it documents an actual previous misread, not an imagined alternative. Keep uncertain details, such as exact spin angle, explicitly unresolved until visual study supports them.

## Packet contents

Include a reference receipt with local source path or exact URL, relevant interval, and evidence mode. Distinguish sampled frames from continuous viewing and audio review. Then include a six-to-eight-event action outline, a support ledger, a camera coverage sketch, an effect score, and a receiving/cleanup contract. These can be short documents; their value is that they agree about the same events.

List current constraints once and link the authoritative preferences. Rigid blocky R6 applies to all heroes. Hair comes from matching catalog/UGC items. Eclipse owns animation/camera authoring, Forge owns effects, Blender supports modeling and justified interchange, and non-mesh energy presentation is the default with the named construct exception. Approved BZ1 and flying locomotion remain unchanged. Current combat exceptions must be read narrowly rather than replaced with old blanket rules.

Write a resource boundary: read only the relevant character, system, workflow, and reference notes, then retrieve deeper material when a specific uncertainty appears. Loading thousands of unrelated notes can consume attention without improving the shot. Require the assistant to name the uncertainty it is resolving before opening another large corpus. This is a proposed efficiency practice, not a measured token-saving result.

## A staged instruction sequence

First, ask Claude to summarize the visible action and identify what is not yet established. Second, ask for rough poses and event order with no final effects. Third, review the support and travel logic from a stable camera. Fourth, direct the final coverage. Fifth, add a limited effect and sound score. Sixth, check the receiving environment and export. Each stage should preserve a reviewable artifact and a clear reason to proceed.

Use rejection criteria tied to the reference. Reject a grounded-only interpretation, a turntable body with synchronized limbs, an unreceived landing, an obscured contact, or an unexplained change in target geography. Reject a claim of tested runtime if only a file was exported. These criteria can be applied without pretending the assistant has permanently acquired a studio's skills.

## The review response

Require a short response after each stage: what changed, what evidence was inspected, which acceptance items passed, which failed, and the next smallest corrective action. If the result is not good, ask for a diagnosis before requesting more detail. More particles, extra keys, or longer duration are not automatically the right correction.

The final handoff should include source and output artifact paths, exact review modes, and remaining limitations. It should not say perfect merely because the prompt demanded perfection. A useful professional assistant is able to identify its own unsupported claims and return to the specific stage that needs work.

## Source boundary

Wayne Gilbert's force-and-breakdown reasoning and Quantic Dream's separation of performance from camera staging inform the packet's organization. The packet, constraints, and falsification process are original SMASH production guidance. No new Claude configuration, memory rule, live scene, or executable animation was installed by this note.
''')

add('15 Shot exits and interruption need explicit state outcomes', 'Shot exits and interruption need explicit state outcomes', ['S12','S14'], [6,8,10,12], r'''
## A finished pose is not a finished scene

A cutscene temporarily controls properties that normally belong to gameplay: camera framing, actor presentation, props, effects, audio, and sometimes input. A good-looking final pose does not specify which changes should remain after the scene. If every value is restored blindly, a deliberately opened door might close. If everything is retained, a temporary camera or light treatment might leak into play. The director and engineer need an explicit outcome for each property before authoring the exit.

This is a proposed acceptance method for future authorized work. It does not alter current scripts or assert that Eclipse or Forge implements the same controls as another engine. Epic's documented distinction between retained and restored Sequencer state is used as a comparative design example, not as a callable Roblox API.

## Build a state outcome table

For each controlled property, record the owner before the scene, the temporary owner, the normal-completion outcome, and the interruption outcome. Use actual scene requirements rather than assuming these outcomes match. A cosmetic light can return to its prior state. A story prop can remain where the story places it. A combat target's gameplay result must come from the approved gameplay contract, not from whichever animation frame happened to be last.

Add an authority column. An animation preview may display a target moving, but it should not become the authority for damage, defeat, or a persistent world change. A skip request is particularly revealing: jumping visually to the final pose must not accidentally execute or repeat every gameplay event along the timeline. Conversely, canceling a presentation after an authorized gameplay event may not mean undoing that event. These distinctions require current implementation inspection later.

For the camera, define the receiving state, not just the outgoing shot. Identify the player subject, intended orientation, lens/FOV behavior, and whether a blend is part of the design. If the subject disappears, the fallback must remain meaningful. Do not restore an old object reference without checking that it still represents the current player state. This is an engineering requirement to test, not a verified property of the existing camera controller.

## Author a boundary packet

For every shot transition, save the last intentional outgoing frame, the first intentional incoming frame, and enough motion on each side to understand the transition. Record prop location, actor orientation, support, effect ownership, and the event time. The two stills catch obvious discontinuities; the short surrounding playback catches velocity and cadence problems that matching stills can conceal.

Keep the shot's local time and the scene's global time visible in the review receipt. Moving or trimming a shot can change where events land in the larger scene. A local marker named release is insufficient if its corresponding scene time is unknown. If two shot segments reference the same actor, decide which owns the actor during overlap instead of assuming the software will produce the desired result.

## A proposed interruption matrix

In a later isolated test, interrupt before the main action, during a coupled interaction, after the gameplay event, during the final camera move, and immediately after normal completion. Also test target removal and repeat playback where those states are supported. At each point, inspect camera ownership, input return, actor state, prop state, residual effects, audio tails, and event count.

Do not require every interruption to produce the same pose. Require a valid receiving state. A canceled action might return to an approved movement state; an already completed action might continue a short visual settle without retaining input lock. Any such behavior must respect the latest scoped combat rules, including named exceptions. A cinematic authoring preference cannot silently extend a control lock.

## Failure and acceptance

A one-frame camera flash at exit often indicates disagreement about ownership or restore order. A repeated hit event after replay suggests lifecycle or event-authority trouble. An effect that survives actor deletion suggests ownership was not recorded. A door reverting after a successful scene suggests the persistence decision was omitted or overridden. Diagnose the state outcome before polishing the transition curve.

Accept a boundary only when the actual receiving artifact behaves correctly in normal completion and the required interruption cases. Report untested rows explicitly. No interruption, skip, or state-restoration test was executed in this research batch.

## Source boundary

Epic's versioned 4.27 guide distinguishes retained from restored track state and notes a global restore override. Its current shots guide describes separately editable shots and takes. The state table, boundary packet, and interruption matrix above are original SMASH procedures. Historical engine behavior is not asserted as current Roblox behavior.
''')

add('16 Spatial continuity across cuts and changing combat axes', 'Spatial continuity across cuts and changing combat axes', ['S13'], [1,3,6,15], r'''
## Preserve a mental map through the cut

Two shots can each be attractive while their sequence makes the fighters appear to swap places or reverse direction. The problem is often the relationship between shots, not either composition alone. Plan an audience-facing map: attacker, defender, important prop, hazard, and intended travel direction. The camera can move freely in the virtual scene, but the viewer still needs enough information to understand the changed view.

Adobe's filmmaking article describes the 180-degree guideline and intentional departures from it. This note uses that as a narrow continuity anchor. The combat-axis ledger and exercises are original proposals; they are not rules extracted from an inspected SMASH cutscene or a claim that every action scene must remain on one side of one line forever.

## A moving axis ledger

Start with a top-down diagram containing both characters, their facing directions, the relevant landmark, and each camera position. Draw the current relationship line between the actors. As one jumps over, circles, or passes the other, the relationship changes. Mark where a new arrangement becomes visible to the audience. Without that moment, a later reverse angle may imply a teleport even if the world transforms are correct.

For each cut, record outgoing screen direction, incoming screen direction, the object of each character's attention, and the landmark that connects the spaces. Do not use left and right without identifying whether you mean world space, character space, or screen space. A right-hand punch can travel left across the screen; confusing these vocabularies can cause an assistant to mirror the animation while trying to repair the camera.

## A three-shot hypothetical exchange

Begin with a wide view establishing a fighter, an opponent, and a wall beyond the opponent. Move to a closer view that preserves the attack direction and the intended target. End with a consequence shot showing where the opponent travels relative to that wall. The second shot can compress space for emphasis, but it should not erase every landmark and reverse the apparent travel without explanation.

Now create a variant that crosses the relationship line at the second shot. Decide whether the disorientation serves a deliberate dramatic change. If not, try a bridging view that reveals the new arrangement, a camera move that makes the crossing legible, or a revised incoming angle. These are options to test, not automatic repairs. A neutral view can still be confusing if it hides both faces and the target.

For the high-jump spin, distinguish the actor's own rotation from the editorial reversal. A body turning through the air may naturally change which shoulder is visible. The camera should not create an additional unexplained reversal at the same moment unless that is the intended experience. Keep the striking hand and destination identifiable through the chosen landmarks.

## Props and effects are continuity witnesses

A weapon, shield, or recognizable architectural edge can help connect shots, but only if its position and ownership remain coherent. If a prop is hidden in the outgoing shot and appears in a new hand in the next, record whether the transfer actually occurs offscreen or is an error. Do not let a bright effect become the only cue connecting two incompatible poses.

Use effect residue carefully. Dust left near the ground can show where the previous contact happened. A lingering trail can establish travel direction. If those residues reset at every camera cut, the scene may lose spatial memory. Retaining them indefinitely creates a different problem by cluttering later action. Their persistence needs a scene-level decision, linked to the state-outcome study.

## A comprehension exercise

Prepare a rough three-shot sequence and ask a reviewer to draw where the two fighters and wall are after each cut. Do not show the top-down diagram first. Compare the sketches with the intended relationship. If the reviewer reverses the target or loses the hazard, identify the earliest cut where the map diverged. Fix that cut rather than adding general camera shake or lengthening the entire scene.

Then review at normal speed with and without effects. A freeze-frame comparison can show matching poses but cannot prove that the edit reads fluently. Preserve the final intended aspect ratio; a crop can remove the landmark that made a transition understandable in the wide version.

## Acceptance and limits

The viewer should understand who acts, toward whom, and where the result occurs without reading a script. Intentional disorientation should be stated in the brief and followed by whatever reorientation the next action requires. No candidate sequence, reviewer test, or spatial measurement was performed here. The study supplies a falsifiable directing exercise, not a certified continuity solution.
''')

sources = [
 dict(id='S01', title='Wayne Gilbert — What Makes or Breaks a Good Body Mechanics Shot', url='https://www.animationmentor.com/blog/animation-tips-tricks-what-makes-or-breaks-a-good-body-mechanics-shot/', state='primary practitioner article body read', scope='force, turning jump decisions, lead/follow and breakdown sections', anchor='Gilbert treats body mechanics as visible causes and sequencing, and explicitly discusses the decisions required for a turning jump.', derived_word_budget=200),
 dict(id='S02', title='Joseph White — Animating Pushing and Pulling Motions', url='https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/', state='primary creator tutorial article body read; embedded video not watched', scope='reference, thumbnails, blocking, contact, breakdown and polish sections', anchor='The tutorial article describes reference study, contact-aware blocking, designed breakdowns before splining, and correction of unintended keys.', derived_word_budget=200),
 dict(id='S03', title='Chris Hurtt — Anticipation', url='https://www.animationmentor.com/blog/anticipation-the-12-basic-principles-of-animation/', state='primary practitioner article body read; embedded examples not watched', scope='anticipation purpose, superhero speed, unintended anticipation sections', anchor='Hurtt relates anticipation to preparing the viewer and warns about both inadequate preparation and reactions that begin before an impact.', derived_word_budget=200),
 dict(id='S04', title='Derek Lieu — How to Think About Pacing in a Trailer', url='https://www.derek-lieu.com/blog/2020/11/16/how-to-think-about-pacing-in-a-trailer', state='primary practitioner article body read; trailer not watched', scope='sections, information, pace and contrast discussion', anchor='Lieu discusses time spent on ideas and sections, with contrast and breathing space as parts of trailer rhythm.', derived_word_budget=200),
 dict(id='S05', title='Derek Lieu — Editing a Trailer in Story Chunks', url='https://www.derek-lieu.com/blog/2019/2/9/editing-a-trailer-in-story-chunks', state='primary practitioner article body read; embedded visual examples not inspected', scope='grouping and ordering meaningful chunks before detailed editing', anchor='Lieu groups dialogue, images and sound by the story or feeling they communicate before arranging the detailed edit.', derived_word_budget=200),
 dict(id='S06', title='Derek Lieu — Questions to Ask When You Are Stuck', url='https://www.derek-lieu.com/blog/2019/4/15/questions-to-ask-when-youre-stuck', state='primary practitioner article body read', scope='shot purpose, audience relevance, conveying play experience', anchor='Lieu evaluates material through purpose, audience relevance and the experience of playing, rather than assuming quantity communicates value.', derived_word_budget=200),
 dict(id='S07', title='Quantic Dream — Hot Tech Popcorn', url='https://blog.quanticdream.com/hot-tech-popcorn-2/', state='studio-authored article body read; embedded video not watched', scope='camera team staging and proprietary camera/sequencer workflow', anchor='Quantic Dream describes choosing cinematic angles and movement over captured performances using its in-house PopCorn camera and sequencing tool.', derived_word_budget=200),
 dict(id='S08', title='Existing Forge creator and runtime contract dossier', url='https://github.com/zilibobi/forge-vfx', state='reuse of earlier source-code and creator-doc audit; no fresh runtime test', scope='existing local dossier and pinned runtime audit', anchor='Use the existing dossier for pinned source, installed-file evidence, runtime/export mismatches and lifecycle caveats; active plugin version remains unverified.', derived_word_budget=200, local='13 Tools and Plugins/Tool Research/Art Animation and Media/23 VFX Forge existing plugin and runtime export contract'),
 dict(id='S09', title='GANG IESD interview — The Mix in The Last of Us', url='https://www.audiogang.org/wp-content/uploads/2014/09/GANG-IESD-BEST-MIX-2013-INTERVIEW-NAUGHTY-DOG-THE-LAST-OF-US.pdf', state='primary interview text read; no audio playback', scope='dynamic mix context plus cinematic/gameplay matching and ambience perspective passages', anchor='Naughty Dog audio staff describe matching cinematic mixes to gameplay and considering ambience perspective across camera changes.', derived_word_budget=200),
 dict(id='S10', title='Existing Eclipse Blender and video bridge dossiers', url='https://github.com/riftkuro/eclipse-blender', state='reuse of earlier creator repository audit; no new tool connection or interchange test', scope='sampling, camera/FOV caveat, source/destination distinctions', anchor='The earlier audit records creator bridge behavior and an experimental camera-FOV release note; compatibility still needs a short receiving test.', derived_word_budget=200, local='13 Tools and Plugins/Tool Research/Art Animation and Media/14 Eclipse Blender bridge with explicit direction and outputs'),
 dict(id='S11', title='Derek Lieu — Quality Control Check List for Game Trailers', url='https://www.derek-lieu.com/blog/2022/7/11/quality-control-check-list-for-game-trailers', state='primary practitioner article body read', scope='export review, overlays, mixed rates, flash frames, sync, framing', anchor='Lieu identifies export defects including accidental flash frames, overlays, mixed frame rates, audio sync and aspect-ratio mistakes.', derived_word_budget=200),
 dict(id='S12', title='Epic — Keeping or Restoring Changes Made by Sequencer, 4.27', url='https://dev.epicgames.com/documentation/unreal-engine/keeping-or-restoring-changes-made-by-sequencer?application_version=4.27', state='versioned primary vendor documentation body read', scope='track persistence versus restoration and global restore override; historical comparative engine behavior', anchor='The versioned guide separates retained and restored track outcomes and warns that a global restore option overrides local retention. These are Unreal concepts, not Roblox API calls.', derived_word_budget=200),
 dict(id='S13', title='Adobe — The 180-degree rule in filmmaking', url='https://www.adobe.com/uk/creativecloud/video/discover/what-is-the-180-degree-rule.html', state='vendor instructional article body read, including attributed filmmaker advice', scope='relationship axis, continuity and deliberate crossing; linked film examples not watched', anchor='The article explains preserving screen relationships through an action axis and treating a crossing as an intentional choice rather than an accidental reversal.', derived_word_budget=200),
 dict(id='S14', title='Epic — Sequences, Shots, and Takes', url='https://dev.epicgames.com/documentation/en-us/unreal-engine/sequences-shots-and-takes-in-unreal-engine', state='primary vendor documentation body read', scope='shot/subsequence organization, editing and alternate takes; no Unreal implementation test', anchor='Epic documents separately editable shots and alternate takes within larger sequences. This is comparative workflow evidence, not a proposal to replace Eclipse.', derived_word_budget=200),
]

def fm(title, typ='study'):
    return '---\ntitle: '+json.dumps(title,ensure_ascii=False)+'\ndate: '+DATE+'\ntype: '+typ+'\ntags:\n  - smash-universe\n  - cinematics\n  - r6-animation\n  - studio-mastery\n---\n\n'

def wl(name): return '[['+BASE+'/'+name+']]'

for i,n in enumerate(notes,1):
    refs='\n'.join('- '+wl(notes[j-1]['name']) for j in n['peers'])
    src='\n'.join('- ['+s['id']+' — '+s['title']+']('+s['url']+')' for s in sources if s['id'] in n['sources'])
    if i in [3,4,6,14]:
        refs+='\n- [[01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies/01 Haymaker reference - preserve the airborne action]]'
    text=fm(n['title'])+'# '+n['title']+'\n\n'+n['body']+'\n\n## Sources\n\n'+src+'\n\n## Related\n\n'+refs+'\n- '+wl('INDEX')+'\n- [[Rules/Owner preferences]]\n'
    (ROOT/(n['name']+'.md')).write_text(text,encoding='utf-8')

evidence_body='''# Sources and evidence limits

This batch contains original proposed production procedures supported by narrow primary-source anchors. It is research and writing, not a runtime implementation or a claim that Claude has permanently learned a professional skill. The source capsules below are intentionally short; most note text consists of new SMASH scenarios, exercises, review questions and failure diagnoses. No source is reproduced wholesale.

## Reading and review states

Twelve fresh primary articles/interview/vendor-documentation sources were read in relevant body sections, including three sources for the follow-up boundary/continuity studies. Two existing creator/runtime dossiers were reused. Embedded videos on those articles were not watched. No audio was reviewed. The Sony Imageworks Spider-Verse page was opened during discovery and checked during independent review, but root owns its source synthesis and fresh visual study; it is not summarized in this lane.

Two existing owner-reference contact sheets were visually inspected as still grids: the first covers 5.38–5.88 seconds and the second 5.90–6.43 seconds. Their legacy filenames contain interpretation labels and must not overrule the owner's correction that the action jumps high and spins. Visible body/ground separation supports an airborne reading. The grids do not prove exact world height, complete spin angle, fluidity, audio, or all carry details. Root owns the fresh full-source visual analysis; these observations are not counted as a second independent full study.

Local still receipts:

- [[02 R6 Animation/References/spider-x-punch-20261024/01_runup_lunge_5.38-5.88.jpg]] — existing sampled grid inspected, no continuous viewing.
- [[02 R6 Animation/References/spider-x-punch-20261024/02_connect_carry_5.90-6.43.jpg]] — existing sampled grid inspected; effects obscure parts of the body.

The original source supplied by the owner is `C:/Users/hayks/Videos/Desktop/Desktop 2026.10.24 - 23.11.25.01.mp4`, relevant interval 5.38–7.40 seconds. This child agent did not play that video continuously. No new media was downloaded or copied.

## Independent review supplement

After the first batch, this agent read root's eight Visual Evidence and Character Studies notes and independently inspected eight of their existing sheets: three owner haymaker sheets, three Wuyang dense sheets, and the Sony dense and overview sheets. These were sampled-image checks, not continuous video or audio review. The read-only critique is recorded in `Records/root-evidence-review.json`; root files were not edited. This review does not count the same media as a second download or a second continuous study.

## Current constraints used

Rigid blocky R6 applies to female and male heroes. Matching catalog/UGC hair is required. Approved BZ1 Movement Pack322 and flying locomotion remain unchanged. Eclipse is primary for animation and cameras; Forge for effects; Blender for modeling or justified interchange. Energy/atmosphere effects use non-mesh spatial presentation except Green Lantern constructs; physical props may be meshes. Theme089/Inked Steel is preserved.

Owner preferences override older blanket combat shorthand: the Spider-Man X carry/pin exception is about 0.6 seconds before knockback, not knockdown; the general brief X/C/V hold rule remains otherwise scoped. Latest M1 recovery is 1.1 seconds. Batman glide requires holding Space and has no release flip. These are research context and are not live implementation changes. Current preferences remain authoritative if they change.

## Source ledger

'''
for s in sources:
    evidence_body+='### '+s['id']+' — '+s['title']+'\n\n'
    evidence_body+='['+s['title']+']('+s['url']+'). Review: '+s['state']+'. Read scope: '+s['scope']+'.\n\n'
    evidence_body+=s['anchor']+'\n\n'
    if s.get('local'): evidence_body+='Existing dossier: [['+s['local']+']].\n\n'
evidence_body+='## Related\n\n- '+wl('INDEX')+'\n- '+wl('Future gap queue')+'\n- [[Rules/Owner preferences]]\n'
(ROOT/'Sources and evidence limits.md').write_text(fm('Sources and evidence limits','evidence-ledger')+evidence_body,encoding='utf-8')

gaps='''# Future gap queue

## High-value evidence to obtain next

1. Complete normal-speed and frame-focused study of the original owner haymaker clip. Root owns this work. Resolve spin axis and event sequence without inheriting legacy lunge labels; retain uncertainty about metric height unless calibrated evidence exists.
2. Inspect an actual current Claude-generated R6 animation artifact against the reference. Record the source, output, interval and exact defect. Research alone cannot verify that footwork or twitching improved.
3. Produce a short authorized isolated Eclipse/Blender receiving witness with a plant, airborne turn, camera transform/FOV and named contact event. No such test was run in this batch.
4. Review a complete directed scene at normal speed and with sound. Still images are insufficient for judging rhythm, synchronization and perceived force.
5. Test Forge effect export/version behavior and scoped cancellation in an isolated authorized environment. Reuse the existing runtime contract dossier; do not reinstall or duplicate the runtime without need.
6. Compare a body-only and final-effects cut at the intended display size. Record what becomes obscured and which layer causes it. Do not assign arbitrary screen-coverage thresholds before examining the actual shot.
7. Build a trailer paper cut from verified available game capture. Mark planned or unavailable shots and avoid presenting concept footage as implemented gameplay.
8. Conduct a small independent comprehension review using neutral questions about event order, action identity and consequence. No user-study results are claimed by these notes.

## Expansion directions with distinct value

Later studies can address asymmetric combat geography, multi-character eyeline chains, environmental destruction continuity, authored camera collision, dialogue staging with rigid R6 bodies, scene interruption and accessibility alternatives. These should be grounded in new evidence or specific production problems rather than repeating the present notes under new titles.

## Stop conditions

Do not add footage merely to increase storage or create a note for every trivial property. Do not treat a passed metadata audit as animation approval. Do not modify the live game, approved locomotion, current combat rules, UI, hair policy, or unrelated E-RIDE project. If the source or active tool version is unknown, record that gap and retrieve it when a concrete implementation requires it.

## Related

'''+ '\n'.join('- '+wl(x) for x in ['INDEX','Sources and evidence limits','13 Diagnose twitching with controlled comparisons','14 A director packet Claude can execute and falsify'])+'\n'
(ROOT/'Future gap queue.md').write_text(fm('Future gap queue','research-queue')+gaps,encoding='utf-8')

index='''# Cinematics and R6 Combat — first research batch

Sixteen original production studies focus on readable, unhurried cinematics and the R6 body mechanics that make their action convincing. The first fourteen studies are followed by two distinct boundary/interruption and spatial-continuity studies. Cutscene direction, staging, effects, sound, interchange and trailer delivery dominate the lane; three studies concentrate on rigid-body action and contact. These are proposed procedures and exercises, not tested animation or live-game changes.

Start with information release, camera coverage, and the director packet when planning a scene. Use the coil, support and two-actor studies when diagnosing the high-jump spinning haymaker. Use the timing and export studies before accepting a finished handoff. Read evidence limits before treating any reference observation as continuous viewing.

## Studies

'''
for n in notes: index+='- '+wl(n['name'])+'\n'
index+='\n## Evidence and next work\n\n- '+wl('Sources and evidence limits')+'\n- '+wl('Future gap queue')+'\n\n## Related\n\n- [[Rules/Owner preferences]]\n- [[Workflows/Reference-first creation and visual acceptance]]\n- [[02 R6 Animation/Studio Practice/Animation Studio Methods/INDEX]]\n- [[13 Tools and Plugins/Tool Research/Art Animation and Media/INDEX]]\n- [[01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies/01 Haymaker reference - preserve the airborne action]]\n'
(ROOT/'INDEX.md').write_text(fm('Cinematics and R6 Combat — first research batch','index')+index,encoding='utf-8')

# Persist the project's required relative Markdown syntax. The draft strings above
# retain their canonical vault targets; this conversion changes syntax only.
conversion=[]
for p in ROOT.glob('*.md'):
    before=p.read_text(encoding='utf-8')
    count=[0]
    def convert(m):
        embed,raw=m.group(1),m.group(2)
        target,sep,alias=raw.partition('|')
        base,anchor_sep,anchor=target.partition('#')
        options=[V/base,p.parent/base]
        options=[x if x.suffix else x.with_suffix('.md') for x in options]
        destination=next((x for x in options if x.exists()),None)
        if destination is None:raise ValueError('Unresolved canonical target: '+target)
        relative=os.path.relpath(destination,p.parent).replace('\\','/')
        url=urllib.parse.quote(relative,safe='/')
        if anchor_sep:url+='#'+urllib.parse.quote(anchor,safe='-')
        label=alias if sep else target
        count[0]+=1
        return embed+'['+label+']('+url+')'
    after=re.sub(r'(!?)\[\[([^\]]+)\]\]',convert,before)
    after=after.replace('## Related\n','Related:\n')
    p.write_text(after,encoding='utf-8')
    conversion.append(dict(file=p.name,wikilinks_converted=count[0],labels_preserved=True,body_prose_unchanged=True))
(ROOT/'Records'/'link-format-conversion.json').write_text(json.dumps(conversion,indent=2),encoding='utf-8')

now=datetime.datetime.now(datetime.timezone.utc).isoformat()
(ROOT/'source-ledger.json').write_text(json.dumps(dict(date=DATE,sources=sources,review_limits={'continuous_video':False,'audio':False,'live_implementation':False,'new_media_downloaded':0,'initial_existing_still_grids_inspected':2,'additional_parent_sheet_inspections_for_read_only_review':8,'independent_review_record':'Records/root-evidence-review.json'}),indent=2,ensure_ascii=False),encoding='utf-8')
entries=[]
for p in sorted(ROOT.glob('*.md')):
    t=p.read_text(encoding='utf-8');body=t.split('---',2)[-1]
    n=next((n for n in notes if p.stem==n['name']),None)
    entries.append(dict(path=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),body_words=len(re.findall(r"\b[\w'-]+\b",body)),original_study_words=len(re.findall(r"\b[\w'-]+\b",n['body'])) if n else 0,kind='study' if n else 'support',source_ids=n['sources'] if n else [],evidence='original proposed procedure; source-body reading; no implementation test'))
manifest=dict(generated_utc=now,date=DATE,studies=len(notes),markdown_count=len(entries),body_words=sum(e['body_words'] for e in entries),study_body_words=sum(e['body_words'] for e in entries if e['kind']=='study'),original_study_words=sum(e['original_study_words'] for e in entries),word_count_method='Regex word tokens; original_study_words excludes frontmatter, title, Sources and Related lists; source-anchor paragraphs remain included.',entries=entries,claims={'live_changes':False,'runtime_tested':False,'continuous_video_review':False,'audio_review':False,'new_media':0})
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
issues=[]
for p in ROOT.glob('*.md'):
    t=p.read_text(encoding='utf-8')
    for field in ['title:','date:','tags:']:
        if field not in t.split('---',2)[1]: issues.append({'file':p.name,'missing':field})
    if not re.search(r'^Related:',t,re.M): issues.append({'file':p.name,'missing':'Related:'})
    if '[[' in t:issues.append({'file':p.name,'issue':'remaining wikilink'})
    for target in re.findall(r'!?\[[^\]]*\]\(([^\n]+?)\)',t):
        if '://' in target or target.startswith(('#','mailto:')):continue
        if ' ' in target:issues.append({'file':p.name,'unencoded_space':target})
        path=urllib.parse.unquote(target.split('#')[0])
        if Path(path).is_absolute():issues.append({'file':p.name,'absolute_local_link':target})
        if not (p.parent/path).resolve().exists():issues.append({'file':p.name,'unresolved':target})
index_targets={(ROOT/urllib.parse.unquote(u.split('#')[0])).resolve() for u in re.findall(r'!?\[[^\]]*\]\(([^\n]+?)\)',(ROOT/'INDEX.md').read_text(encoding='utf-8')) if '://' not in u}
for p in ROOT.glob('*.md'):
    if p.name!='INDEX.md' and p.resolve() not in index_targets:issues.append({'unreachable':p.name})
hash_mismatches=[e['path'] for e in entries if hashlib.sha256((ROOT/e['path']).read_bytes()).hexdigest()!=e['sha256']]
validation=dict(checked_utc=now,markdown_count=len(entries),metadata_links_reachability_pass=not issues,issues=issues,hashes_generated=True,hashes_verified=not hash_mismatches,hash_mismatches=hash_mismatches,format='relative Markdown links with URL-encoded spaces and literal Related: line',review_scope='static metadata/local links/index reachability; not animation acceptance')
(ROOT/'validation.json').write_text(json.dumps(validation,indent=2),encoding='utf-8')
print(json.dumps(dict(studies=manifest['studies'],markdown_count=manifest['markdown_count'],body_words=manifest['body_words'],study_body_words=manifest['study_body_words'],original_study_words=manifest['original_study_words'],source_records=len(sources),issues=issues),indent=2))
