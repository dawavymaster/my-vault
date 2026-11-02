from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote, unquote
import re, json, hashlib, os

ROOT = Path(__file__).resolve().parents[1]
COMBAT = ROOT.parent
ENC = COMBAT.parent
VAULT = ENC.parents[1]
NOW = datetime.now(timezone.utc).isoformat()

notes = [
{
'name': '01 Direct intentional anime timing without excusing twitch.md',
'sources': ['martinsen', 'burgess'],
'body': '''## The judgment to make

An abrupt change is not automatically a mistake. The useful question is whether the change communicates a deliberate action and leaves a readable result. A held preparation followed by a large displacement can look forceful. Several tiny reversals around a supposedly stable guard can look indecisive. Both may contain discontinuities, but they perform different jobs. Claude must explain the intended job before proposing smoother curves, more keys, or a different playback rate.

This is an original direction protocol for R6 combat, not a tested animation implementation. It uses inspected contact sheets as limited visual evidence and primary written animation explanations as principles. The sheet inspections cannot establish exact drawing exposure, audio synchronization, engine frame pacing, or the motion between samples. The source title mentioning twenty-four frames per second is especially unsuitable as a Roblox playback prescription. A fictional speed conceit and a video title do not establish an authoring rate.

## Evidence worth transferring

The sampled Naoya sequence separates recognizable poses and changes viewpoint, while the sampled Jin Mori sequence includes repeated-looking kick compositions interrupted by spectator shots. Those images support a discussion of pose emphasis and editorial framing. They cannot prove how long the original animation holds each drawing. Consult the linked source studies before making a stronger claim.

[Animation Mentor's written summary of Jason Martinsen's tutorial](https://www.animationmentor.com/blog/tutorial-animate-with-timing-and-spacing-in-mind/) connects timing and spacing with perceived weight and style. [Dave Burgess](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/) describes comparing alternative holds and transitions while respecting the shot's intended duration. The practical transfer here is controlled comparison, not copying their numerical examples. Neither article proves which timing will suit an untested SMASH move.

## Give every suspicious interval a name

Use five working categories. An **accent** is a deliberate concentration of change around a meaningful event. A **hold** preserves a useful pose long enough to register. A **transition** carries the action toward another useful pose. **Settling** resolves energy into a stable state. **Unexplained motion** is a visible change for which the current design has no defensible purpose. These are review labels, not engine states. A single interval can contain a held torso with a traveling arm; do not demand that the entire rig share one category.

Ask Claude to point to the body feature that carries the idea. For a preparation, it may be the relation between the torso and striking arm. For a change of direction, it may be the root orientation and head facing. If the explanation is merely “anime is snappy,” the design has not been justified. Request the before pose, the intended after pose, and the audience inference connecting them. Remove decorative motion that does not serve that inference before changing the main accent.

## Separate a visual symptom from its cause

| Visible symptom | Plausible competing explanations | Evidence needed before choosing a repair |
| --- | --- | --- |
| Shoulder flickers near guard | Authored overshoot, blend conflict, discontinuous transform | Isolated action and combined-layer previews of the same interval |
| Entire body seems to snap | Camera cut, root motion, pose change, dropped capture frames | Fixed camera and reliable time labels |
| Leg vibrates beside a planted foot | Support compensation, curve oscillation, changing support ownership | Ground witness and separate root/leg views |
| Impact feels soft despite fast travel | Weak silhouette, no readable destination, premature effect peak | Effect-free contact and recovery views |
| Held pose looks dead | No clear intent, excessive duration, mechanical lock of all channels | Alternative hold length with pose and camera unchanged |

The matrix prevents a style critique from becoming an invented technical diagnosis. An effect-free preview cannot identify a competing script by itself. A clean curve plot cannot establish good acting. Route the observed fault to the appropriate existing engineering or production note; report unresolved alternatives instead of selecting the explanation that sounds most sophisticated.

## Concrete revision: the vibrating cross

Suppose a proposed cross has a strong extension, then the arm-end jumps inward, outward, and inward again while the torso makes a small opposing wobble. The first revision should not slow the entire move. Mark the extension as the accent, choose one return destination, and remove unexplained reversals between them. Keep the main outward travel intact. Let the guard recover on a clear path while the torso finishes a smaller, purposeful settle. This preserves aggression while reducing indecision.

Next compare the same action with and without the late torso settle. If removing it makes the return look switched off, reintroduce a restrained change with a visible purpose: restoring facing or transferring to the next stance. Do not add oscillation simply because an animation principle mentions follow-through. In a rigid R6 body, a little torso movement affects the silhouette of every attached limb. Judge that combined silhouette, not each channel's isolated elegance.

## Concrete revision: the evenly timed flurry

A sequence can look jittery even when its curves are mathematically continuous. Imagine three identical punches with identical travel distances and identical returns, all packed into a short interval. The viewer receives repeated directional changes without a clear hierarchy. First designate a lead, a response, and a finishing accent. Give the lead a compact preparation, the response a different body level or direction, and the finish a distinct destination. Keep all timings provisional until viewed.

Create two revisions rather than changing everything. In revision A, retain the poses and change only the spacing of the major beats. In revision B, retain timing but strengthen the pose contrast. Compare these against the original at the intended gameplay camera. This reveals whether rhythm or pose design is doing more work. It does not provide statistical proof from one viewer; retain the chosen version and the concrete reason for choosing it.

## Do not hide the repair behind presentation

Review a fixed, unobstructed view before adding the intended camera and effects. Then restore presentation to check whether it supports or reverses the earlier judgment. A flash that covers a weak return is concealment, not evidence that the return was repaired. A camera change can be a valid cinematic choice, but it must be acknowledged as a change in what the viewer can assess. Ordinary gameplay still needs a readable action from its actual permitted cameras.

Preserve Loco190 locomotion and Theme089/Inked Steel UI. A punch accent does not authorize a global freeze, target anchoring, launch, stun, or knockdown. Opponent control denial remains G-only. Any proposed hit stop must state exactly which visual channels pause and remain within existing approved gameplay behavior. If the effect cannot be isolated safely, leave it as a proposal requiring implementation review rather than silently changing combat rules.

## Direct instruction to Claude

“Read the linked evidence and inspect the local reference sheets before proposing changes. Identify the three most distracting intervals in my preview. For each, provide the visible symptom, intended pose purpose, competing explanations, and one controlled revision. Preserve intentional accents. Do not invent R6 elbow, knee, wrist, ankle, or spine channels. Do not claim to know unsampled timing. Deliver an unchanged-camera comparison and an evidence receipt. Reject a revision if it merely hides the fault with effects, changes protected gameplay, or replaces all timing contrast with uniform easing.”

The acceptance statement should be specific: the return no longer contains the previously observed reversal; the guard remains readable; the final pose connects to the next action. “Perfect,” “anime quality,” and “zero twitch” are not substitutes for those observations. If the review lacks sufficient playback, say which temporal judgment remains untested.
''',
'links': [
('Compare sources fairly', ROOT/'04 Compare combat references without false quality scores.md'),
('Punch direction', ROOT/'02 Give compact R6 punch combinations a clear vocabulary.md'),
('Kick direction', ROOT/'03 Critique rigid-leg kicks through support and return.md'),
('Naoya sampled speed staging', COMBAT/'Anime and Fighting Games/06 Naoya - speed staging without invisible gameplay.md'),
('Jin Mori sampled kick exposure', COMBAT/'Anime and Fighting Games/05 Jin Mori - kick silhouettes and intentional exposure.md'),
('Construction exercise: rhythm', COMBAT/'Production Lab/03 Compose anime fight rhythm without jitter.md'),
('Curve representation changes', ENC/'Animation Research/07 Preserve anime timing through curve representation changes.md'),
('Animation layer ownership', VAULT/'02 R6 Animation/R6 Production/Mechanics/03 Diagnose twitching by separating animation owners.md'),
]},
{
'name': '02 Give compact R6 punch combinations a clear vocabulary.md',
'sources': ['riot-illaoi'],
'body': '''## Direct a fighter, not a collection of arm swings

A compact fighter should remain identifiable when effects, clothing detail, and camera shake disappear. The direction question is what the fighter repeatedly chooses: short direct entries, guarded pressure, evasive angles, low body attacks, or emphatic rising finishes. Those choices should form a vocabulary. A combination then reads as a purposeful sentence assembled from that vocabulary. This is an original critique framework for SMASH R6, not a claim that every fighter needs realistic boxing or that a particular stance guarantees balance.

Begin with three traits and their visible consequences. For example, “economical” may mean small preparatory travel; “watchful” may mean a recognizable nonstriking-arm guard; “committed” may mean the torso clearly participates in the selected heavy accent. Do not choose contradictory instructions such as constant maximum motion and effortless economy without explaining when the performance switches between them. A character can change strategy, but the change should have an identifiable cause.

## What the inspected material actually supports

Steve Fox's targeted sheets begin with close-ups; the ordinary side view appears around 37.52 seconds. The visible sequence contrasts guarded punches, lower body levels, and a rising finish. These images motivate a vocabulary study, not exact punch timing or competitive frame analysis. The Naruto/Sasuke sheets provide a different comparison: changing hand relationships and close framing emphasize an exchange between two performers. Neither sample proves an R6 implementation.

[Riot's 2022 Illaoi development article](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) describes defining character direction, exploring poses, and testing movement studies on a rough model from the game perspective. The transfer is to test whether the desired identity survives the actual proportions and camera. It is not permission to import that character's mechanics, scale, or knockdown behavior into SMASH.

## Define guard as an intentional state

The nonstriking arm needs a job that remains legible at the chosen distance. It may cover the head region, keep a compact chest silhouette, prepare the next attack, or counterbalance a committed rotation. In R6, one rigid arm cannot reproduce a bent human forearm wrapped around the face. Translate the protective shape using available shoulder orientation and torso presentation. A rectangle disappearing into the torso is not an acceptable substitute for an elbow bend.

Use at least three distinct guard intentions when the character calls for them: a neutral ready shape, a compressed transition during commitment, and a recovered shape that can branch. They may be visually similar; their relationship to the next action matters more than exaggerated difference. Do not force an extra guard pose between every punch. A meaningful continuation may flow directly into another preparation while still keeping the fighter's facing and balance intent understandable.

## Critique the combination's grammar

For each beat, write a short verb phrase: probe, commit, redirect, recover. Then identify what changes between beats. A combination with three “commit” labels may lack contrast, but it is not automatically wrong; the director must explain why repeated commitment is the desired identity. A combination with no recovery intention is incomplete for interactive use even if its final still looks impressive.

Distinguish preparation from accidental retreat. If the torso leans backward before every punch and both arms swing away, the fighter may appear surprised by their own attack. Revise one beat into a smaller preparation while retaining the other as the major commitment. Distinguish recoil from indecision too: a single controlled return can read as reset, while repeated direction changes near the same pose can erase the fighter's confidence.

## Concrete revision: mirrored hands

Imagine a left-right combination in which both arms move symmetrically outward on the first hit, cross the chest together, and reverse on the second hit. The silhouette becomes a rotating windmill. Preserve the intended striking-arm endpoint first. Reduce the opposite arm's excursion and place it in a deliberate guarding or preparatory relationship. Let the torso connect the two attacks instead of asking both arms to describe the whole rhythm.

The revision should still work from a rear three-quarter gameplay view, where a forward arm may overlap the torso. Test a small change in torso facing or arm separation before increasing the swing amplitude. If the shape only reads from a dramatic side camera, keep that limitation explicit. Do not solve gameplay readability by forcing an unapproved camera on every opponent.

## Concrete revision: every punch reaches the same place

Suppose a lead, cross, and rising strike all finish at the same height with the same torso angle. Different effect colors will not create a convincing physical vocabulary. Give the lead a compact destination, let the cross express a different degree of body commitment, and give the rising accent a visible lower preparation and a distinct endpoint. These are relative design differences, not fixed angles or durations.

Now remove the target and inspect the miss. The attacker should complete the chosen action without requiring a target teleport to make the arc plausible. Reintroduce a passive target for visual alignment, while keeping hit authority and opponent response separate. The reference's dramatic launch is a presentation observation, not authorization for ordinary attacks to deny control. Only approved G behavior may introduce stun or knockdown.

## Failure matrix for a direction review

| Failure | First revision to compare | What would invalidate the apparent improvement |
| --- | --- | --- |
| Hands read as equal competing accents | Give the nonstriking arm a smaller clear role | Main attack becomes hidden by the new guard |
| Combo feels like one loop repeated | Change one beat's level, facing, or commitment | Change exists only in effects or camera cuts |
| Fighter seems to lose the opponent | Recheck head/torso facing through transitions | Tracking creates a new neck snap or torso twitch |
| Finish collapses into idle | Author a purposeful recovered stance | Recovery changes approved locomotion or introduces a forced pause |
| Punch looks powerful only on hit | Review the same authored miss | Target manipulation is still necessary to hide the path |

Each comparison should isolate one direction decision. A table entry is not a diagnosis of the current game. The reviewer must attach an actual preview interval before marking it as present. If a body part is obscured, mark the criterion unobservable rather than inferring success from sparks.

## Recovery carries personality

The return is often where an AI-authored fighter loses character. A fast linear snap to generic idle makes a guarded boxer, a heavy brawler, and a precise martial artist converge on the same mechanical ending. Specify the destination and its meaning: ready to repeat pressure, disengage, or redirect. Keep the return compact if that is the chosen identity, but make its path and final orientation deliberate.

A recovered pose is not necessarily motionless. It is a pose from which the next approved action can begin without an unexplained correction. Compare interruption into the existing locomotion and permitted follow-ups. Do not rewrite Loco190 to accommodate a badly directed attack. Preserve Theme089/Inked Steel and all current combat control rules. The direction study proposes animation changes only; it does not certify runtime blending or replication.

## Direct instruction to Claude

“Use the local Steve and hand-to-hand studies to explain one transferable visual principle each. Define this fighter's three visible traits, then review my combination without effects. Label every main beat and assign the nonstriking arm a role. Supply one revision for the weakest silhouette and one for the least purposeful return. Keep the actual rigid R6 joint contract. Show the same camera, target setup, and timing in each comparison unless timing is the variable being tested. Report what was inspected, what was only inferred, and which transition still needs a native preview.”

Accept vocabulary that is observable across more than one move and does not destroy individual move identity. Reject generic claims that the result now “looks like Tekken.” The useful result is a defensible set of choices that Claude can apply consistently, then challenge when a new attack demands different behavior.
''',
'links': [
('Intentional timing versus twitch', ROOT/'01 Direct intentional anime timing without excusing twitch.md'),
('Rigid-leg direction', ROOT/'03 Critique rigid-leg kicks through support and return.md'),
('Comparison protocol', ROOT/'04 Compare combat references without false quality scores.md'),
('Steve Fox corrected visual study', COMBAT/'Anime and Fighting Games/02 Steve Fox - punches with a stable guard.md'),
('Naruto and Sasuke visual study', COMBAT/'Anime and Fighting Games/04 Naruto and Sasuke - purposeful hand-to-hand choreography.md'),
('Punch construction lab', COMBAT/'Production Lab/01 Build an R6 punch from support through recovery.md'),
('Per-joint blend matrix', ENC/'Animation Research/04 Design a per-joint blend matrix for combat.md'),
('Ryu staging study', COMBAT/'Anime and Fighting Games/03 Ryu - clean staging and a legible attack chain.md'),
]},
{
'name': '03 Critique rigid-leg kicks through support and return.md',
'sources': ['kelly-body-first'],
'body': '''## A good kick is more than a high leg

The direction problem is to make a rigid body appear to choose and complete a demanding action. A leg reaching an impressive height does not establish support, commitment, or a useful return. The reviewer must distinguish what the pose communicates from what its mechanics would require. This note proposes visual critique and revision methods for the existing R6 contract. It does not add knees, ankles, toe joints, a segmented spine, or unapproved deformation.

Use the whole silhouette. If the striking leg occupies the upper half of the image while the torso, arms, and lower leg have no coherent relationship, increasing extension will amplify the confusion. First decide whether the kick reads as planted, stepping, jumping, spinning, or deliberately stylized beyond ordinary balance. Each choice has different evidence requirements. Do not criticize an airborne pose for lacking a planted foot, and do not describe a floating support foot as a jump unless the surrounding action communicates takeoff and landing.

## What was inspected

Hwoarang's targeted sheets contain extended kicks, leaning torso shapes, and returns toward guard. Sparks and camera changes limit contact judgments. Janxt's inspected kick-detail sheet shows a block-bodied performer lowering, leaning, and extending a rigid-looking leg toward the other performer around the labeled 15.15–15.20 second samples. It does not reveal the rig or certify that a support point stays planted between samples. These are silhouette references, not proof of compatible animation data.

[Shawn Kelly's body-first discussion](https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html) credits an exercise in which body motion is evaluated before the legs are restored. For R6 direction, use that as a way to identify the main body intent, then restore the legs and check whether the actual rigid chain can support the proposal. Hiding the legs is a diagnostic exercise, not permission to ignore them in the finished move.

## Name the support witness correctly

The corrected Hwoarang study states an important distinction: hip or root translation alone does not establish foot sliding. A chosen contact witness may remain fixed while a rigid support leg rotates. Conversely, a nearly stationary root does not guarantee that the chosen witness remains planted. The test concerns the witness relative to its support, together with reachability and the intended contact interval.

For a proposed planted kick, choose a specific visible or debug point on the supporting limb and a corresponding point or region on the supporting surface. State when that relationship is expected to hold and when it is allowed to release. Do not require the entire rectangular sole to remain flush through every rotation. If the intended contact rolls or pivots, identify that change instead of silently treating one witness as universal. This is a proposed review convention, not an assertion about hidden source-game collision.

## Counterrotation is a choice, not a magic correction

A torso leaning away from an extended leg can create a readable opposition of masses. That does not mean every kick needs the same counterrotation or that an equal-and-opposite angle is physically correct. In a spinning kick, the torso may carry rotation into the strike; in a compact front action, excessive backward lean may weaken the attack's direction. Start with the intended line of force and viewing silhouette, then compare alternative torso relationships.

In R6, describe the relationship using available whole-body and hip/shoulder orientations rather than imaginary waist or spinal segments. Where this note says torso counterrotation, it means the available torso/root relationship within the verified rig contract. Do not introduce a new joint to satisfy a prose instruction. If the needed shape cannot be achieved without unacceptable penetration or detachment, choose another pose design.

## Concrete revision: the high kick with a wandering support

Imagine a kick whose striking leg clearly reaches the target, but whose lower leg drifts sideways through the planted interval. The first task is to establish whether the design intends a pivot, step, slide, or fixed contact. If the intention is fixed contact, revise the relationship between torso travel and support-leg orientation while checking reachability. If a pivot is intended, show its beginning and release instead of disguising it as a frozen plant.

Do not repair this by freezing the root indiscriminately. That can force the upper body into a different and equally unconvincing motion, or conflict with gameplay movement authority. Compare an animation-space revision with the same approved movement setup. If the design requires new displacement behavior, report that dependency for separate review. The animation review must not secretly expand movement range or alter collision.

## Concrete revision: the scissor return

Suppose a strong extension is followed by both legs snapping through one another before the character becomes upright. The failure is in the return path, not necessarily in the accent. Identify a route for the striking leg back into a reachable stance and decide whether the supporting limb remains support, releases, or trades roles. Test the return without the opponent or impact flash. This reveals whether the apparent contact was hiding a difficult transition.

Let the torso recover in a relationship with that return rather than resetting all channels simultaneously. A returning leg may lead the body into a new facing, or the torso may settle first while the leg follows into readiness. Choose one intention and verify the silhouette from the gameplay view. Do not add multiple little settling bounces to suggest weight; they can recreate the owner's complaint about twitchy footwork.

## Failure matrix for kick direction

| Observable problem | Direction question | Controlled revision |
| --- | --- | --- |
| High leg reads like a detached prop | Does the torso participate in a clear action? | Compare one coherent torso relationship without raising the leg further |
| Support seems to skate | Which point is meant to stay on which surface? | Track the declared witness and revise only its unexplained drift |
| Return passes through the body | Is there a viable route back to stance? | Redesign the return arc before changing the impact pose |
| Spin loses the target | Where should facing become readable again? | Add a purposeful orientation destination, not continuous head tracking |
| Landing feels switched on | How does motion resolve into the next permitted action? | Compare a supported recovery that preserves existing locomotion |

Use “unobservable” when effects, cropping, or skipped frames hide the relevant point. A confident verdict from an occluded foot is worse than a clear request for a better review view. The matrix helps Claude choose the next comparison; it cannot certify biomechanics from a contact sheet.

## Make the return safe for the existing game

Here, safe return means a visually coherent transition that does not require unapproved gameplay behavior. It is not a claim about real-world exercise safety. Preview interruption into the approved Loco190 locomotion and allowed action states. Keep target reaction separate from attacker animation. A source kick launching its opponent does not authorize SMASH ordinary kicks to launch, stun, anchor, or knock down targets. Control denial remains G-only.

## Direct instruction to Claude

“Inspect the linked Hwoarang and Janxt sheets. State what each reveals and what it hides. Classify my kick's support intention, nominate a contact witness where appropriate, and show the worst three silhouette or return failures. Propose one change to the body relationship and one change to the return path. Keep R6 limbs rigid and preserve approved movement ownership. Do not confuse root travel with foot sliding. Supply fixed-camera, effect-free comparisons and label any native-runtime or temporal judgment that remains untested.”

Accept a kick when its chosen intention, direction, and return are legible in the available evidence. Do not claim that a more extreme angle is automatically better. The desired improvement is a coherent action that survives its return to play.
''',
'links': [
('Timing critique', ROOT/'01 Direct intentional anime timing without excusing twitch.md'),
('Punch vocabulary', ROOT/'02 Give compact R6 punch combinations a clear vocabulary.md'),
('Comparison criteria', ROOT/'04 Compare combat references without false quality scores.md'),
('Corrected Hwoarang support study', COMBAT/'Anime and Fighting Games/01 Hwoarang - kick support and readable recovery.md'),
('Janxt rigid-looking kick study', COMBAT/'Roblox Combat/01 Janxt - staged counters and a rigid-limb kick.md'),
('Rigid-leg construction lab', COMBAT/'Production Lab/02 Design rigid-leg R6 kicks without imaginary knees.md'),
('R6 contact reachability', ENC/'Animation Research/09 Evaluate R6 contact reachability before adding IK.md'),
('Actual joint contract', ENC/'Animation Research/01 Audit the actual R6 joint contract before migration.md'),
]},
{
'name': '04 Compare combat references without false quality scores.md',
'sources': ['riot-illaoi', 'burgess'],
'body': '''## Compare a claim, not an entire franchise

“This anime looks better than this Roblox animation” combines too many variables to guide a repair. Replace it with a bounded question: which image makes the attack direction clearer; which return preserves a recognizable guard; which sequence reveals enough of the supporting leg to judge it? A useful comparison identifies one quality, the evidence available for that quality, and the constraints under which the result will be used. It does not rank whole games from selected promotional footage.

This protocol is original production guidance. It draws on six anime/fighting-game sheet sets inspected during the preceding review and three Roblox detail sheets inspected for this direction pass. These are sampled image reviews. There was no continuous playback, audio review, native Studio test, frame-time measurement, or examination of the source animation rigs. Existing source-study pages contain the fuller provenance. A screenshot's professional appearance does not reveal how its underlying system was built.

## Establish the reference's job

Assign each source a primary job before comparing it. Anime can be a reference for pose emphasis, composition, and editorial contrast. A fighting-game side view can help study how silhouettes relate across a shared ground plane. A Roblox showcase can reveal how block proportions and the chosen camera affect visible overlap. These are opportunities, not guaranteed properties. A source belongs to a category because of its provenance; its useful evidence still has to be inspected.

The saved Ryu study includes a relatively stable grid-stage view, but text covers part of the lower image. Steve's sample range opens with close-ups before returning to a side view. Janxt's sequence is an authored animation showcase, not proof of playable networked combat. Tze's clip describes an early unreleased Jujutsu Shenanigans version, so it must not be presented as the current game's animation standard. Record these limitations beside each use.

## Write a comparison card

Each card needs the source URL and title, source date where available, local evidence path, requested sample interval, camera character, visible body regions, effect interference, and review mode. Add a single transfer question and an explicit exclusion. For example: “Transfer question: does the leaning torso clarify the extended leg? Exclusion: this crop cannot establish sole contact.” This forces the reviewer to decide what the evidence can actually support before producing a verdict.

Where timestamps come from decoder seeks, call them requested positions, not certified engine frames. Repeated-looking samples may reflect an authored hold, repeated video frames, decoding behavior, or small changes that are hard to see at sheet scale. Without further evidence, describe the repeated-looking composition and stop. Do not convert a sample interval into a claim about original keyframe spacing or frame data.

## Use criteria with observable anchors

| Criterion | Observable anchor | Frequent reason to mark it unresolved |
| --- | --- | --- |
| Intent | Preparation and destination suggest a recognizable action | Only one isolated pose is visible |
| Silhouette | Main striking limb separates enough to read its direction | Foreshortening, overlap, or dark values hide it |
| Support | Declared witness relationship can be followed | Feet cropped, blurred, or obscured |
| Continuity | Facing and body relationships connect across a visible interval | Cuts or sparse samples omit the transition |
| Recovery | Action resolves into a purposeful next state | Source ends at impact or changes shot |
| Presentation | Effects and camera reinforce the chosen focal event | Base action is hidden, preventing separation of causes |

Use states such as clear in this evidence, questionable with a stated reason, not observable, and not applicable to this design. A numerical score can organize a team's opinion only if its anchors are declared; it is not a measured percentage of animation quality. Do not average an unobservable support criterion into a flattering total. Retain the specific disagreements and the next view that would resolve them.

## Compare like with like, then examine the difference

Start with similar functions: a compact punch against a compact punch, a planted kick against a planted kick, or a recovery against a recovery. A screen-filling ultimate is a poor direct comparator for an ordinary neutral attack. Match viewing distance as closely as practical when evaluating readability, and explicitly note when the source uses a composition unavailable to gameplay. Never silently crop away the weak part of the candidate while giving the reference its best angle.

After the constrained comparison, examine the presentation difference on purpose. A close-up may make a face or fist more emotionally dominant. A wide view may reveal spatial relationships that the close-up hides. Neither is automatically superior. Decide whether the intended SMASH use is a controlled cinematic or ordinary interactive combat, then preserve the constraints of that use. A cinematic trick should not become an unannounced forced gameplay camera.

## Worked comparison: a kick and a rotating rush

The newly inspected Janxt detail sheet makes the gray performer's lean and extended limb easy to notice near its labeled kick samples. That is useful silhouette evidence, but the view does not prove an exact planted contact. The Heroes Battlegrounds turbine detail sheet reveals an approach, a low rotated body, bright rings, and a later separation from the target. The rings hide important body detail around the accent. These are different actions with different evidence gaps.

Therefore do not award one a higher overall animation score. Ask two narrower questions of a SMASH candidate: does its base pose communicate its chosen direction as clearly as the unobscured pose reference, and does its effect envelope restore body readability after the accent? Inspect the candidate with and without effects. This produces actionable changes without pretending that either reference proves the desired runtime behavior.

## Worked comparison: an impact that overwhelms the body

In the inspected Tze close-exchange sheet, cyan light grows near the arm region and the labeled 28.60 second sample contains a bright square-like burst that obscures much of the interaction. Later images expose fragmented ground. This supports a discussion of focal brightness and environmental aftermath. It does not prove accurate hand contact, exact impact timing, or the quality of the concealed recovery.

For an original candidate, separate those questions. First judge contact and recovery in an effect-free view. Then restore the burst and ask whether its dominant interval is justified by the move's role and whether the relevant actors become readable afterward. Keep a strong visual accent if it serves the intention, but do not use it as evidence that hidden animation is correct. The same distinction applies to anime cuts and fighting-game hit sparks.

## Turn criticism into a small revision experiment

Record the weakest supported criterion, one proposed change, the protected properties, and the comparison setup. Change one major variable at a time. [Riot's account](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) of testing movement studies from the game perspective reinforces why the viewing setup belongs in this record. [Burgess's discussion](https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/) of timing alternatives supports retaining multiple versions rather than treating the first retime as objectively correct. These source principles inform the protocol; they do not validate a specific candidate.

Protect Loco190, Theme089/Inked Steel, and G-only opponent control denial. Do not import a reference's launch, stun, or forced camera simply because it looks effective. Keep unknown rig structure, physics, replication, and audio outside the verdict. A strong visual study should make its remaining implementation questions easier to identify, not conceal them beneath a confident quality label.

## Direct instruction to Claude

“Read the relevant vault studies and inspect their linked images before authoring. Select three references for three different learning questions. Provide comparison cards and mark every quality criterion with an evidence-backed state. Identify one transferable principle per source and one feature that must not be copied into this R6/gameplay context. Revise the candidate's weakest observable quality, retain the original for comparison, and report exactly what was reviewed. Do not call sampled inspection continuous viewing, infer source rigs from appearance, or claim that reading the vault trained model weights.”

The deliverable is a better candidate plus a reviewable reason for preferring it. If evidence is insufficient, request or create the necessary view during authorized implementation. Honest uncertainty is part of useful direction; unsupported certainty cannot improve the next animation.
''',
'links': [
('Intentional timing', ROOT/'01 Direct intentional anime timing without excusing twitch.md'),
('Compact punch direction', ROOT/'02 Give compact R6 punch combinations a clear vocabulary.md'),
('Kick support direction', ROOT/'03 Critique rigid-leg kicks through support and return.md'),
('Reproducible audit lab', COMBAT/'Production Lab/04 Audit R6 combat animation with reproducible evidence.md'),
('Ryu fixed-view study', COMBAT/'Anime and Fighting Games/03 Ryu - clean staging and a legible attack chain.md'),
('Janxt showcase study', COMBAT/'Roblox Combat/01 Janxt - staged counters and a rigid-limb kick.md'),
('Tze early-version study', COMBAT/'Roblox Combat/02 Tze - early Jujutsu Shenanigans impact readability.md'),
('Heroes Battlegrounds study', COMBAT/'Roblox Combat/03 Heroes Battlegrounds - approach rotation and recovery.md'),
('Reference-first workflow', VAULT/'14 Studio Production/Workflows/Reference-first creation and visual acceptance.md'),
]}
]

sources = {
 'martinsen': {'url':'https://www.animationmentor.com/blog/tutorial-animate-with-timing-and-spacing-in-mind/', 'title':'Tutorial: Animate with Timing and Spacing in Mind', 'date':'2025-09-20', 'creator':'Animation Mentor written summary of Jason Martinsen tutorial', 'evidence':'Primary publisher text read; embedded tutorial not watched', 'claim_scope':'Timing and spacing affect perceived weight/style; compare timing variations. No fixed Roblox rate inferred.'},
 'burgess': {'url':'https://www.animationmentor.com/blog/timing-the-12-basic-principles-of-animation/', 'title':'Timing: The 12 Basic Principles of Animation', 'date':'2017-07-03', 'creator':'Dave Burgess', 'evidence':'Original animator writing read', 'claim_scope':'Compare holds and transitions against shot intention; author examples not universal numerical recipes.'},
 'riot-illaoi': {'url':'https://www.riotgames.com/en/news/dev-illaoi-in-project-l', 'title':'Dev: Illaoi in Project L', 'date':'2022-08-01', 'creator':'Riot Games Illaoi development team', 'evidence':'Primary developer text read; embedded media not reviewed for this source', 'claim_scope':'Character brief, pose studies and rough-model tests from game perspective. Historical account, not current gameplay specification.'},
 'kelly-body-first': {'url':'https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html', 'title':'Animation Tips and Tricks: body-first blocking discussion', 'date':'2006-06', 'creator':'Shawn Kelly, crediting Glen McIntosh exercise', 'evidence':'Original animator text read in preceding Production Lab work and reused', 'claim_scope':'Temporarily isolate body intent, then restore limbs and check actual R6 constraints; no claim source teaches R6.'},
}

def rel(path, source=ROOT):
    return quote(os.path.relpath(path, source).replace('\\','/'), safe='/')

def words(body):
    body = re.sub(r'^#+[^\n]*$', '', body, flags=re.M)
    body = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', body)
    body = re.sub(r'https?://\S+', '', body)
    return len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b", body))

ROOT.mkdir(parents=True, exist_ok=True)
manifest = {'title':'R6 Combat Animation Direction', 'created_at_utc':NOW, 'scope':'Original direction and critique protocols; no live implementation', 'notes':[], 'sources':sources, 'continuous_playback':False, 'audio_review':False, 'native_implementation_tested':False, 'protected':['Loco190 approved locomotion','Theme089/Inked Steel UI','G-only opponent control denial/stun/knockdown'], 'word_count_method':'Unicode words including apostrophes/hyphens; exclude YAML, headings, Sources and Related sections; original proposed guidance plus brief evidence explanations.'}

for n in notes:
    title = Path(n['name']).stem
    head = f'''---\ntitle: "{title}"\ndate: 2026-10-17\ntags: [research, r6, combat-animation, animation-direction, claude-workflow]\nevidence: primary-text-and-sampled-image-inspection\ncontinuous_review: false\naudio_review: false\nimplementation_tested: false\n---\n\n# {title}\n\n'''
    citations = '\n## Sources and evidence\n\n' + '\n'.join(f"- [{sources[s]['title']}]({sources[s]['url']}) — {sources[s]['evidence']}." for s in n['sources'])
    citations += '\n- [Inspection and source receipts](Records/source-receipts.json) — distinguishes reused sheet inspections from the three newly inspected Roblox sheets.\n'
    related = '\n## Related\n\n' + '\n'.join(f'- [{label}]({rel(path)})' for label,path in n['links']) + '\n- [Animation Direction index](INDEX.md)\n'
    (ROOT/n['name']).write_text(head+n['body'].strip()+'\n'+citations+related, encoding='utf-8')
    manifest['notes'].append({'path':n['name'],'body_words':words(n['body']),'source_ids':n['sources'],'related_note_links':len(n['links'])+1,'status':'Original proposed direction; primary text and sampled sheet evidence; not native-tested'})

manifest['note_count']=len(notes)
manifest['body_word_total']=sum(n['body_words'] for n in manifest['notes'])
manifest['minimum_body_words']=min(n['body_words'] for n in manifest['notes'])

index = '''---
title: "R6 Combat Animation Direction"
date: 2026-10-17
tags: [index, r6, combat-animation, animation-direction]
evidence: primary-text-and-sampled-image-inspection
continuous_review: false
audio_review: false
implementation_tested: false
---

# R6 Combat Animation Direction

Four direction studies explaining how to judge and revise visible fighting animation quality. These complement the construction exercises in Production Lab: they emphasize critique, competing explanations, character vocabulary, controlled revision, and honest comparison across source types.

The guidance is proposed, not an implemented or tested change. Existing locomotion, UI and G-only control rules remain protected. The writer inspected six anime/fighting-game sheet sets during the preceding review and three Roblox detail sheets for this pass. No continuous playback or audio review is claimed.

## Studies

'''
index += '\n'.join(f"- [{Path(n['name']).stem}]({quote(n['name'])}) — {manifest['notes'][i]['body_words']} body words." for i,n in enumerate(notes))
index += '''

## Use with Claude

Choose the direction study matching the visible fault, inspect its cited local evidence, and create a small comparison before expanding the move. A source receipt is required; reading metadata is not viewing footage. Treat the note's recipes and quality criteria as proposals to validate, never proof that a native animation works.

'''
index += f"- [Production Lab]({rel(COMBAT/'Production Lab/INDEX.md')}) — construction exercises.\n- [Roblox Combat studies]({rel(COMBAT/'Roblox Combat/INDEX.md')}) — bounded showcase observations.\n- [Anime and Fighting Games studies]({rel(COMBAT/'Anime and Fighting Games/INDEX.md')}) — bounded comparisons.\n- [Manifest](Records/manifest.json)\n- [Source and inspection receipts](Records/source-receipts.json)\n- [Validation](Records/validation.json)\n"
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')

prior_review = Path('C:/Users/hayks/OneDrive/Documents/ChatGPT/Roblox Studio/outputs/SmashBrainEncyclopedia/reviews/combat-visual-review.json')
receipts = {'recorded_at_utc':NOW, 'source_texts':sources, 'source_paraphrase_policy':'Brief bounded paraphrases; original proposals dominate. No quoted passages. No embedded-source-video viewing claimed.', 'reused_inspections':{'record_path':str(prior_review),'mode':'18 original contact sheets inspected with view_image in preceding peer review; reused here, not counted as 18 newly reviewed sheets','sets':[{'id':i,'kind':k} for i,k in [('WAvVdlrHAKA','kick'),('Zc-yMi05vBA','punches'),('iAs1p3LVdAs','confirm'),('qi2rByJed-E','exchange'),('FSGa1pQWX44','taekwondo'),('nMImSlX845A','rush')]]}, 'new_sheet_inspections':[], 'continuous_playback':False,'audio_review':False,'native_test':False}
for ident,filename,claim in [
('1JEQCHBOfXo','kick-detail.jpg','Block-bodied gray performer lowers then leans with an extended rigid-looking limb near labeled 15.15–15.20; rig and planted-contact continuity unproven.'),
('TTN-C_7ErSY','close-exchange.jpg','Cyan arm-area accents precede bright square-like obscuring burst near labeled 28.60; later ground fragments visible; contact and recovery quality not established.'),
('dN_3hJdGB5o','turbine-detail.jpg','Approach, low rotated body, dominant rings and later separation from target; ring-obscured poses do not establish support or impact precision.')]:
    p=COMBAT/'Roblox Combat/Frames'/ident/filename
    receipts['new_sheet_inspections'].append({'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'mode':'view_image original detail; contact sheet inspection','youtube_url':'https://www.youtube.com/watch?v='+ident,'bounded_observation':claim,'continuous':False,'audio':False})

(ROOT/'Records/manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(ROOT/'Records/source-receipts.json').write_text(json.dumps(receipts,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
(ROOT/'Records/validation.json').write_text('{}\n',encoding='utf-8')
broken=[]; local_count=0; metadata_errors=[]
for p in ROOT.glob('*.md'):
    t=p.read_text(encoding='utf-8')
    for key in ['title:','date:','tags:','evidence:','implementation_tested:']:
        if key not in t.split('---',2)[1]: metadata_errors.append({'path':p.name,'missing':key})
    for dest in re.findall(r'\]\(([^)]+)\)',t):
        if dest.startswith(('https://','http://','#')):continue
        local_count+=1
        q=(p.parent/unquote(dest.split('#')[0])).resolve()
        if not q.exists():broken.append({'path':p.name,'target':dest,'resolved':str(q)})
validation={'validated_at_utc':datetime.now(timezone.utc).isoformat(),'note_count':len(notes),'body_word_total':manifest['body_word_total'],'minimum_body_words':manifest['minimum_body_words'],'local_links_checked':local_count,'broken_links':broken,'metadata_errors':metadata_errors,'implementation_tested':False,'word_target_met':all(900<=n['body_words']<=1400 for n in manifest['notes'])}
(ROOT/'Records/validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(validation,indent=2))
print(json.dumps(manifest['notes'],indent=2))
