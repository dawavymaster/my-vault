from pathlib import Path
from urllib.parse import quote, unquote
import json, re, os
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT.parents[3]
ENC = ROOT.parents[1]
NOTES = [
{
'file': '01 Build an R6 punch from support through recovery.md',
'title': 'Build an R6 punch from support through recovery',
'tags': ['r6', 'combat-animation', 'punch', 'contact', 'production-lab'],
'sources': ['gilbert-body-mechanics'],
'body': r'''## Evidence and the production question

How can a rigid R6 arm deliver a convincing punch without an elbow, wrist, or detailed hand? Treat the strike as a coordinated change in the whole silhouette, with a deliberate contact event and a legible recovery. This note proposes an authoring exercise. No punch animation, gameplay clip, or native engine test was produced or viewed for this exercise.

Wayne Gilbert's [written body-mechanics explanation](https://www.animationmentor.com/blog/animation-tips-tricks-what-makes-or-breaks-a-good-body-mechanics-shot/) emphasizes consistent forces and breakdowns that explain how and why a body moves between poses. The application here is original: make the support, directional commitment, and recovery of an R6 strike visible through its available rigid segments. Human examples in that article do not supply extra joints to this rig.

## Establish the specimen before posing

Work in an isolated authoring specimen that uses the real destination proportions and hierarchy. Record the actual shoulder, hip, neck, and root relationships, including local axes and rest transforms. A Blender control rig can provide convenient handles, but its extra controls must not be confused with exported articulation. Classic R6 does not gain an elbow because an authoring handle has that label. Inspect the destination joint contract before choosing any channel.

Choose one uncomplicated strike first. State whether it is a straight forward commitment, a sweeping whole-arm blow, or an upward attack. The names describe an intended visual path rather than a promise of anatomically detailed technique. Identify the visible striking end of the rigid arm and mark a diagnostic witness there. Mark the target's intended contact region independently. A witness is a review aid, not a new gameplay hitbox.

Write the existing move duration, permitted player movement, and authoritative hit timing beside the specimen. If these facts are unknown, label the exercise as an offline proposal. Do not invent a hit window, anchor the character, or change travel distance merely to make the pose look grounded. Approved Loco190 locomotion, Theme089/Inked Steel UI, and the G-only opponent control-denial rule remain protected.

## Give every phase a physical job

Create a short phase ledger: entry, preparation, travel toward contact, contact presentation, follow-through, and recovery. The preparation tells the viewer which side will act and where the force will go. Travel makes the direction legible. The contact presentation locates the meeting of attacker and target. Follow-through shows that the attack had commitment. Recovery returns the body to a usable state. A phase can be brief, but it should have a reason to exist.

For each phase, state which foot is supporting, whether support is transferring, and whether a visible slide is intentional. Do not label every interval planted. A planted witness means a selected point on the bottom of the rigid leg should remain near its intended support location for that interval. It does not mean the entire leg can simultaneously rotate around every corner without movement. When a pivot is intended, name the pivot region and let the remaining sole change position coherently.

Now draw the body's commitment independently from the striking arm. A torso turn can reveal the attacking side, while the opposite arm preserves a recognizable guard silhouette. The head can keep attention on the target without copying every torso change. These are optional staging choices to compare, not a universal sequence of body parts. A heavy character may benefit from a broader transfer than a compact fighter. Relevant character references must justify that choice before it becomes a character claim.

## Build a small set of meaningful poses

Start with the entry silhouette and the contact silhouette. Put the target in the actual gameplay relationship, rather than moving it to wherever the arm happens to end. Check the rigid arm's reach from the real shoulder. If reaching the target requires stretching a limb, passing the arm through the torso, or shifting the whole character beyond permitted travel, redesign the staging. Reachability failure is not a problem to hide with a flash.

Add a preparation pose that creates directional contrast without making the attacker unrecognizable. A whole-arm drawback, changed torso attitude, and asymmetric shoulder line may communicate what a detailed rig would express with an elbow bend. Keep the action readable when rendered as a flat silhouette. At gameplay distance, a tiny shoulder change hidden behind the torso may contribute almost nothing even if it looks sophisticated in the editor.

Add one or more breakdowns only where they explain a path or resolve an overlap. Watch the striking witness in both side and three-quarter views. Its projected path should agree with the intended strike direction, while its depth path should avoid accidental body penetration. A mathematically smooth curve can still describe the wrong attack. Conversely, a deliberately large spacing change can be appropriate when the major poses and timing make its purpose clear.

Design recovery before polishing the strike. The rigid arm needs a deliberate exit from the target region, and the body needs a believable route back toward the approved entry state. Do not reverse the entire attack automatically. An exact reversal can suggest that force simply rewinds, and it can make the return as visually emphatic as the hit. Compare an economical recovery that preserves readiness with a larger recovery that communicates effort.

## Use controlled timing variants

Keep the same approved total duration and contact event while testing two or three spacing arrangements. One proposed variant can spend more of the available preparation interval establishing the pose before a concentrated travel phase. Another can begin moving earlier and reserve more change near contact. A third can simplify the follow-through. These are controlled experiments; none is declared superior without playback at the real viewing distance.

Avoid adding tiny alternating keys to suggest energy. First inspect the arm witness, torso direction, and support witness over the problematic interval. If they reverse without an intended action, remove or redesign the cause. Do not simply smooth all channels, because that may erase the contrast that made the strike readable. Preserve deliberate holds and accents while correcting unexplained direction changes.

Evaluate the strike without particles, trails, sound, camera shake, or target recoil first. Then add presentation layers one at a time and compare the perceived contact event with the actual body relationship. A non-mesh trail should clarify the arm path, not imply a reach the body never achieves. A flash may emphasize the event, but it should not be the only evidence that attacker and target occupy compatible positions.

## Test misses and handovers

Create an offline miss preview using the same attacker animation and an absent or displaced target. The action should still show intention and commitment. If it only reads when the victim shakes violently, the attacker performance needs more work. Do not add ordinary-move stun or forced knockdown to compensate. Only the protected G behavior may deny opponent control under the current project rules.

Check entry from representative approved locomotion phases and return into those same states when implementation is later authorized. Preserve the locomotion assets. The new attack's channel ownership and blend must cooperate with them. A perfect stationary preview does not prove a moving transition, and a longer blend does not automatically eliminate foot sliding. If runtime testing is unavailable, leave these cases explicitly untested.

## Claude construction and review prompt

“Read the current vault rules and relevant reference receipts. Inspect the destination R6 hierarchy and state which channels are available. Build an isolated punch study with a support ledger, a visible arm-end witness, a target contact region, and meaningful entry, preparation, contact, follow-through, and recovery poses. Preserve authorized movement and hit timing. Compare at least two timing arrangements without changing their total duration. Show normal-speed and slowed reviews from the gameplay view and an orthogonal diagnostic view. Identify the first unsupported support change, unreachable contact, silhouette loss, or unexplained reversal. Repair the largest defect, then repeat the same review. Do not add elbows, wrists, limb stretch, new opponent control denial, or camera noise to conceal a failure. Report proposals, rendered observations, and native tests separately.”

Acceptance requires a readable intention, plausible contact, deliberate recovery, and an explicit support story. It does not require photographic human biomechanics from a rigid character. If a stylized pose intentionally violates a physical expectation, identify the departure and demonstrate that it improves the intended read without breaking the game's actual constraints. “Perfect” and “anime quality” are not substitutes for the review evidence.
''',
'related': [
('Rigid-leg kick construction', '02 Design rigid-leg R6 kicks without imaginary knees.md'),
('Rhythm and combination design', '03 Compose anime fight rhythm without jitter.md'),
('Evidence-based quality audit', '04 Audit R6 combat animation with reproducible evidence.md'),
('Actual R6 joint contract', '../../Animation Research/01 Audit the actual R6 joint contract before migration.md'),
('Contact reachability', '../../Animation Research/09 Evaluate R6 contact reachability before adding IK.md'),
('Joint ownership during combat', '../../Animation Research/04 Design a per-joint blend matrix for combat.md'),
('Prior combo staging foundation', '../../../R6 Animation and Non-mesh VFX 2026-10-17/Direction and VFX/R6 combo contact and recovery staging.md'),
('Reference-first acceptance', '../../../../Workflows/Reference-first creation and visual acceptance.md')]
},
{
'file': '02 Design rigid-leg R6 kicks without imaginary knees.md',
'title': 'Design rigid-leg R6 kicks without imaginary knees',
'tags': ['r6', 'combat-animation', 'kick', 'support', 'production-lab'],
'sources': ['kelly-body-first'],
'body': r'''## Evidence and the adaptation problem

A classic R6 leg is a rigid segment. A convincing kick must communicate a preparation, a directional leg action, a support relationship, and a recovery using the rig that actually exists. It cannot depend on a knee chamber, ankle articulation, or toe roll that the destination body does not possess. The following exercises are original production proposals, not observations of a completed R6 kick or a tested animation asset.

In his [body-first blocking tip](https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html), Shawn Kelly credits Glen McIntosh with temporarily hiding legs while establishing the body's motion. Used carefully, this can expose a weak body performance. For R6, restore the legs immediately for reachability and support checks; the technique does not excuse impossible limb placement. No embedded media was viewed for this note.

## Establish the support and target contract

Begin with the real rig, not a generic human diagram. Record each leg's dimensions, hip transform, visible bottom face, and relationship to the torso and root. Inspect any authoring controls separately from the exported joint hierarchy. A control named knee does not prove the destination can bend there. The torso is also rigid; do not describe a chain of animated lumbar joints unless the inspected custom rig actually contains one.

Choose the intended target region before maximizing the leg's angle. Ask whether the rigid leg can reach that region while the other leg maintains a credible support relationship. There may be no exact solution at the chosen character spacing. The correct response is to revise the original proposed pose or staging within authorized movement, or report the conflict. Do not solve it by silently lengthening the leg, moving the victim, or changing the player's travel system.

Mark a review witness near the visible striking end of the attacking leg. Mark a separate support witness on the other leg. These are not gameplay collision definitions. During the exercise, show their paths against a simple ground reference. State which intervals are supported, transferring, intentionally sliding, or airborne. A jump kick is a different support story from a standing kick and should be planned as such, not introduced accidentally when the root rises to escape a collision.

## Translate the intention into available shapes

For a forward-directed kick proposal, compare a compact torso preparation with a clearer backward torso attitude while the rigid attacking leg changes its orientation. Neither is a literal human knee chamber. Select the version that communicates the attack without making the head and torso disappear behind the leg from the gameplay camera. The leg should point toward a meaningful target region rather than merely rotating to a visually dramatic extreme.

For a lateral sweep proposal, plan the arc of the rigid leg and the torso's facing relationship together. A wide leg arc can become unreadable when it passes behind the body or directly toward the camera. Compare alternate body orientations, maintaining the same gameplay intent. The camera should not be responsible for inventing a coherent path that is absent in the body motion.

For a side-directed strike proposal, examine the silhouette of the supporting leg and torso as carefully as the attacking leg. A long horizontal leg can look weightless if the rest of the body remains in an unrelated idle pose. A small, purposeful shift in the body's attitude may communicate commitment better than a large root displacement. These are artistic hypotheses to render and compare, not universal solutions for every character.

Use a small diagnostic set of poses: preparation, release from support, largest directional commitment, recovery clearance, and replant. Add breakdowns where the path or support transfer requires explanation. Avoid filling the timeline with arbitrary keys before these major relationships work. More keys can make a bad support story harder to identify without making it more convincing.

## Make pivoting and footwork explicit

A rotating rigid support leg cannot keep every point of its sole fixed on the floor. Choose the intended contact region and permit the remaining geometry to move consistently with that pivot. Do not label a visible pivot as a planted full-sole lock. If the intended motion requires contact that the rigid geometry cannot maintain, simplify the body turn, change the original exercise's support interval, or acknowledge the stylization.

Watch the support witness in world space while also checking the whole silhouette. A numerically quiet witness can coexist with an ugly pose if the body is twisted into an implausible arrangement. Conversely, small intentional movement of a support point can be visually acceptable when it belongs to a clear transfer. The ledger exists to explain motion, not to award a pass for a single low number.

Inspect clearance through the entire sweep. A kick may look clean at preparation and impact but pass through the planted leg between them. Check the lower leg corners, the torso, and the ground plane. Diagnose whether the problem is path design, interpolation, or a mismatch between the authoring and destination pivots. Do not simply raise the entire character until the intersection disappears; that changes support and can create a more serious floating problem.

## Give retraction its own design

The attacking leg needs to leave the target region and return to a usable stance. For an R6 body, the available return path may be visually different from a detailed humanoid's bent-leg recovery. Compare a direct rigid-leg return with a deliberately routed arc that clears the support leg. Choose a path because it preserves readability and support, not because the curve editor makes it easy to mirror the outward motion.

Plan the replant as an event. Specify where the bottom of the rigid leg first becomes a support candidate, how body motion settles relative to that point, and when the move releases its authored channels. Do not keep sliding the same foot after labeling it replanted. If the character is allowed to continue moving, review the handover into approved locomotion instead of demanding an artificial stationary finish.

Keep the attack's mechanical timing separate from these proposed visual choices. Animation work does not authorize new stun, launch, knockdown, or anchoring behavior. Only G may impose the protected opponent control-denial behavior. Preserve the approved locomotion set and UI. An offline motion study can expose a design tension, but it cannot silently settle that tension by changing the live game.

## Run three bounded exercises

First, pose a stationary rigid-leg strike with a fixed diagnostic camera and no effects. Review contact reach and support before introducing dramatic timing. Second, preserve those major poses while trying two spacing arrangements within the same duration. Look for a clearer preparation-to-release contrast without adding unexplained reversals. Third, run the motion as a miss preview and as a proposed transition into the approved moving state. The third exercise remains untested until it is actually run in the relevant system.

For each exercise, capture a normal-speed view, a slowed review, and a side or three-quarter view that exposes depth. Record the phase of the first failure. “The footwork is weird” should become a concrete observation such as “the support witness moves outward during the interval labeled planted” or “the return path crosses the supporting leg.” Use real measured values only when a tool or manual measurement supplied them; do not invent a slip threshold after looking at the result.

## Claude construction and review prompt

“Inspect the actual R6 leg and torso hierarchy. Build an isolated kick study using only available rigid-segment channels. Choose a target region and document reachability before animation. Provide a support ledger, attacking-leg witness, support witness, and explicit replant event. Compare two pose adaptations for the same intent and two timing arrangements for the selected poses. Check ground clearance, self-intersection, gameplay silhouette, miss behavior, and recovery into the protected locomotion. Do not create knee, ankle, toe, or spine channels that are absent from the destination rig. Do not hide failures with camera cuts, target recoil, root drift, or particles. Report every untested integration case and identify the next concrete repair.”

Accept a kick when its purpose, direction, support, contact, and recovery can be explained from the animation itself. A stylized rigid-body adaptation can be convincing without reproducing every human anatomical detail. It fails when its missing articulation is concealed through unexplained teleporting, uncontrolled foot sliding, or invented rig capabilities.
''',
'related': [
('Punch support construction', '01 Build an R6 punch from support through recovery.md'),
('Fight rhythm and transitions', '03 Compose anime fight rhythm without jitter.md'),
('Quality audit', '04 Audit R6 combat animation with reproducible evidence.md'),
('Reachability before IK', '../../Animation Research/09 Evaluate R6 contact reachability before adding IK.md'),
('Retarget intent into R6', '../../Animation Research/08 Retarget the performance without inventing R6 joints.md'),
('Control rig versus export skeleton', '../../Animation Research/05 Separate Blender control rigs from the exported R6 skeleton.md'),
('Prior fighting-step diagnostics', '../../../R6 Animation and Non-mesh VFX 2026-10-17/Mechanics/05 Fighting steps pivots and stops need contact intent.md'),
('Support ledger foundation', '../../../../Knowledge/Development/Animation and rigging/A contact ledger for changing support.md')]
},
{
'file': '03 Compose anime fight rhythm without jitter.md',
'title': 'Compose anime fight rhythm without jitter',
'tags': ['r6', 'combat-animation', 'anime', 'timing', 'production-lab'],
'sources': ['kelly-timing-contrast'],
'body': r'''## Evidence and the distinction to preserve

Anime-inspired combat needs deliberate temporal contrast. It does not need random pose noise or a fast sequence of indistinguishable hits. This study proposes a rhythm laboratory for classic R6. It contains no claim that a particular anime scene, fighting-game clip, or Roblox showcase was watched here. Actual visual studies elsewhere must retain their own viewing receipts before they are used to justify character-specific choices.

Shawn Kelly's [timing-contrast explanation](https://newsletters.animationmentor.com/newsletter/1006/feature_geek.html) describes how equal spacing of action beats can produce a flat rhythm, and how contrasting buildup, pauses, and release can give a sequence a clearer emphasis. The exercises below adapt that idea to an interactive rigid-body character. They do not import a fixed frame recipe or require every move to have the same dramatic structure.

## Separate three timelines

Write three aligned rows before composing the action. The first is the authoritative gameplay row: existing input acceptance, hit opportunities, movement permissions, and recovery rules. The second is the body-animation row: preparation, directional travel, contact presentation, follow-through, support transfer, and return. The third is the presentation row: camera, sound, non-mesh accents, and other approved effects. Their relationships should be intentional, but they are not interchangeable systems.

An animation marker can help label a semantic event; it is not automatically the authority for damage. A visually held pose does not automatically pause simulation, a remote opponent, or the entire character controller. If an ordinary move is only authorized to present contact, do not create opponent control denial to make it feel heavier. The current G-only restriction remains in force, along with approved Loco190 locomotion and Theme089/Inked Steel UI.

When an exercise lacks verified move data, use a clearly labeled offline timing proposal. Keep the duration and event locations recorded so later reviewers know what was assumed. A beautiful offline rhythm can still be unsuitable for the actual move's input and recovery contract. Identifying that mismatch is a useful result; silently rewriting gameplay to fit the animation is not.

## Compose a readable phrase

Choose the main purpose of the phrase. It might establish a compact opener, reverse the apparent direction, or finish with a broad commitment. There is no requirement to use three hits or a particular sequence. Name the dominant visual beat and the supporting beats. If every action receives maximum pose size, maximum flash, maximum shake, and maximum pause, the viewer has little hierarchy left to read.

For each strike, state what changes from the previous one: support side, attacking side, target height, direction, distance, or silhouette. Do not change all of them by default. A deliberate repeated strike can communicate persistence, but a repeated animation offset by a few frames may simply look mechanical. The body needs enough continuity that a viewer understands how one commitment creates the next opportunity.

Block the phrase with only major poses and support transitions. Examine the silhouette without materials or effects. If the attacking arm repeatedly disappears inside the torso from the gameplay camera, alter the pose or staging before increasing speed. If the support alternates without a visible transfer, solve the footwork before polishing a barrage. R6's limited articulation makes these larger relationships especially important.

## Test contrast without prescribing a frame count

Create two versions that preserve the same mechanical event schedule. In the first, distribute body changes more evenly within each allowed phase. In the second, concentrate more of a phase's change into a deliberate release after a clearer preparation. Compare them at normal speed. A third version can reduce one secondary movement to see whether the main beat becomes easier to read. These are original proposed experiments, not measured conclusions.

Record timing in seconds and annotate the authoring frame rate when frames are used. A pose held for a number of authored frames has a duration determined by that rate. Display capture, playback rate, and runtime sampling can further change the apparent result. Do not report “two frames” as a universal anime rule without stating the context. Inspect the exported and played result when those stages become available.

Intentional limited motion should still have a coherent trajectory. A crisp transition between designed poses differs from an unexplained one-frame reversal in the shoulder or root. Use a witness path to expose the difference. Ask whether the sudden change expresses a contact, direction change, or pose accent that the viewer can understand. If no reason exists, investigate keys, interpolation, ownership, or export rather than relabeling the defect as style.

## Preserve the causal chain of contact

Review each contact as a relationship between the attacker, target region, and subsequent motion. The visible attacking endpoint should approach the relevant region coherently. Any target response used for presentation must comply with the actual mechanics and must not become a disguised ordinary-move stun. If the move misses, the attacker should still communicate its own commitment and recovery.

Use an effects-off pass to locate the body event. Then introduce a restrained non-mesh accent, such as a brief world-space particle burst or a trail that follows the authored path. Check whether its position and timing clarify the same event. An effect that appears before the body approaches can imply a different attack; an oversized ring can imply a larger range than the mechanic provides. These may be intentional designs only when the move contract supports them.

Give each accent a job. A short directional streak can explain travel, an impact burst can locate contact, and a decaying residue can separate recovery from the strike. They do not all need to peak together. Keep the silhouette visible during the phase when the player needs to read the action. This is a coordination proposal, not a claim that any renderer or particle configuration was tested here.

## Add camera language after body language

Begin with a stable gameplay view. If the phrase only reads through rapid cuts, diagnose whether its poses or spatial relationships are weak. A cinematic camera can then emphasize an already coherent action. Record the intended subject, screen direction, target relationship, and return-to-gameplay orientation for each proposed cut. Do not rely on a cut to hide a support failure that remains visible during ordinary play.

Different camera distances change what information survives. A tiny recoil may read in a close-up and vanish in the gameplay view. A broad rigid-arm pose may be clear from the side but point directly into the lens from another angle. Compare at least a normal gameplay view and a diagnostic side or three-quarter view. The goal is not to make every viewpoint equally dramatic; it is to know which relationships the camera is emphasizing and which failures it might conceal.

## Claude rhythm construction prompt

“Read the current animation and move constraints, then select relevant references with truthful viewing receipts. Align gameplay, body, and presentation timelines. State the phrase's dominant visual beat and the support transition between every strike. Block the sequence without VFX or camera shake. Compare two spacing arrangements while preserving authorized duration and contact timing. Identify unexplained reversals, silhouette mergers, ambiguous contact, repeated metronomic accents, and recovery that cannot hand back to the approved baseline. Add non-mesh accents only after the body read is accepted, and verify that each accent communicates the same event. Do not invent new opponent control denial, extra R6 joints, or universal anime frame rules. Provide normal-speed comparisons and label all native or remote cases not yet tested.”

Acceptance means a reviewer can describe the phrase's intention, direction changes, contact events, and recovery without relying on the effect layer. The result may be fast, restrained, exaggerated, or deliberately abrupt. The important distinction is that those choices are authored and reviewable, while uncontrolled twitching is diagnosed as a defect.
''',
'related': [
('Punch construction', '01 Build an R6 punch from support through recovery.md'),
('Rigid-leg kicks', '02 Design rigid-leg R6 kicks without imaginary knees.md'),
('Quality review workflow', '04 Audit R6 combat animation with reproducible evidence.md'),
('Curve representation and anime timing', '../../Animation Research/07 Preserve anime timing through curve representation changes.md'),
('Interruptions and state handovers', '../../Animation Research/12 Test interruptions as animation state transitions.md'),
('Time-based rhythm foundation', '../../../R6 Animation and Non-mesh VFX 2026-10-17/Mechanics/06 Use time-based rhythm without smoothing away impact.md'),
('Effect timing across an attack', '../../../R6 Animation and Non-mesh VFX 2026-10-17/Direction and VFX/Animate the effect across the whole attack.md'),
('Semantic animation markers', '../../../../Knowledge/Development/Animation and rigging/Animation markers as semantic production cues.md')]
},
{
'file': '04 Audit R6 combat animation with reproducible evidence.md',
'title': 'Audit R6 combat animation with reproducible evidence',
'tags': ['r6', 'combat-animation', 'quality', 'claude', 'production-lab'],
'sources': ['delotto-polish-summary'],
'body': r'''## Evidence and the standard of proof

“Make the animation perfect” does not identify a repair. A useful review names the exact phase, view, symptom, likely boundary, and evidence needed to confirm improvement. This note proposes a repeatable quality audit for Claude and human reviewers. It is a workflow specification; no animation asset, native runtime, network session, or continuous footage playback was tested while writing it.

Animation Mentor's [written summary of Nicholas De Lotto's polishing tutorial](https://www.animationmentor.com/blog/tutorial-how-to-polish-your-animation/) presents polish as refinement of an established performance, including technical cleanup, continued reference use, and evaluation in motion. The embedded tutorial was not watched here. The audit below is original and maps only applicable ideas to a rigid R6 destination, without importing the source rig's extra articulation.

## Begin with a bounded claim

State what the current revision is supposed to improve. “Reduce the planted-foot slide during the first punch's preparation” is testable. “Upgrade everything to AAA” is not. Record the exact asset or scene revision, destination rig, viewing setup, and input sequence. Preserve the baseline so the reviewer can compare the same event under the same conditions after a repair.

Read the current vault rules, owner preferences, relevant animation notes, and the move's actual contract before editing. The vault is a reference system, not proof that an agent has learned every file or watched every stored video. Select the sources needed for the specific defect and create a receipt stating what was read, which frames were inspected, or which playback interval was reviewed. A thumbnail cannot establish timing, and a downloaded file cannot establish any visual conclusion by itself.

Inspect the actual rig and animation ownership before assigning a diagnosis. Classic R6 has rigid limbs and torso; do not request elbow, knee, wrist, ankle, or articulated-spine corrections unless the real destination hierarchy contains those channels. Preserve approved Loco190 locomotion, Theme089/Inked Steel UI, and the G-only opponent control-denial rule. Research and critique do not authorize live-game changes.

## Locate the first boundary that fails

Separate the source authoring scene, exported file, imported editor preview, local runtime, and remote observer result. Each stage can introduce a different discrepancy. If the source preview already has a foot slide, changing network behavior will not solve that original defect. If the source is clean and the imported pose differs, compare export hierarchy, transforms, interpolation, and destination proportions before reanimating the performance blindly.

When implementation is authorized, isolate track and procedural ownership using the existing animation research protocol. Compare the action alone, approved locomotion alone, their intended combination, and relevant procedural layers independently. Record actual active tracks and weights if the diagnostic tools expose them. Do not infer that a track is harmless because its target weight is zero while a fade is still in progress.

Do not combine several speculative repairs into one revision. Raising priority, changing the fade, adding keys, adjusting root motion, and retiming contact simultaneously can produce an apparent improvement without revealing the cause. Choose the smallest intervention that addresses the observed boundary, then rerun the same specimen. If two repairs are inseparable, explain that dependency explicitly.

## Make contact and support inspectable

For each major action, mark a striking-end witness, a relevant target region, and the support witnesses needed to understand the feet. Use actual rigid geometry and joint transforms. Classify intervals as supported, transferring, airborne, intentionally sliding, or released. A support label must match the intended motion rather than being applied afterward to excuse whatever happened.

Evaluate witness paths together with the whole silhouette. A support witness may remain nearly stationary while the torso twists into a poor shape. An arm endpoint may reach its target while the rigid arm intersects the body. Numeric checks are useful evidence, but they are not a complete artistic judgment. Review contact direction, body commitment, visibility at gameplay distance, and recovery readiness alongside any measurements.

Write measurements with their units and sampling method. If a threshold is an original proposed tolerance, say so before testing. Do not invent precise slip values or claim a frame-perfect contact from a low-resolution still. When only sampled frames are available, describe the visible poses and the gaps in evidence. Continuous behavior between those samples remains unknown until reviewed.

## Use complementary review passes

Run a normal-speed gameplay-distance pass to judge intention and rhythm. Run a slowed pass to locate the first defective transition. Use a side or three-quarter diagnostic view to expose depth and reach. Add an effects-off pass to verify that the body carries the action, then an effects-on pass to evaluate whether the accents clarify or obscure it. These passes answer different questions; none substitutes for all the others.

Inspect the highest-risk intervals first: entry from an asymmetric locomotion pose, rapid direction change, contact, replant, cancellation, and return to the baseline. A clean middle section can coexist with a severe first-frame pop or final-frame snap. For a looping or repeated action, inspect more than one cycle; an accumulated offset may appear only after repetition. For networked behavior, local success remains local until remote observers are tested.

Distinguish deliberate style from accidental discontinuity. A held pose, sudden spacing change, or sharp directional accent can be intentional. Ask for the semantic reason and compare it against the normal-speed read. A one-frame shoulder reversal with no purposeful action is a candidate defect. Calling it an anime smear or impact frame does not make it coherent, especially when the actual rig cannot deform in the claimed way.

## Produce useful criticism and a repair order

Every criticism should include a location, symptom, consequence, and next test. For example: “During recovery, the attacking leg crosses the support leg in the side view; the return reads as a collision; compare a revised return arc while preserving the contact and duration.” This is an illustrative diagnosis, not an observation from a file reviewed here. It tells the author what to inspect and what must remain stable.

Prioritize structural failures before decoration. Wrong rig assumptions, unreachable contact, conflicting ownership, or broken support should be repaired before subtle overlap or extra effects. Then refine silhouette and rhythm. Only after those work should the review spend time on small secondary accents. This order is a proposed efficiency strategy, not a rule that every project must use identical passes.

Keep a compact defect ledger with status values such as observed, hypothesis, repaired in source, verified in export, verified locally, and verified remotely. Avoid one broad “fixed” flag that hides the boundary of the evidence. A source repair can be real while its destination behavior remains untested. Record remaining risks in concrete terms rather than promising that no bugs remain.

## Claude audit and completion prompt

“Read the current vault constraints and identify the actual asset, rig, move contract, and reference receipts. State one bounded defect to repair. Preserve a reproducible baseline and inspect the first boundary where the defect appears. Use contact and support witnesses where relevant. Review normal-speed gameplay framing, slowed motion, an alternate diagnostic view, and effects-off versus effects-on presentation. Name the exact phase and consequence of every failure. Change the smallest justified set of controls, repeat the same review, and test the affected transitions. Preserve approved locomotion, UI, and G-only opponent control denial. Do not claim that references were watched, that a native test passed, or that a remote observer is correct unless that work actually occurred. Finish with measured improvements, verified boundaries, unresolved defects, and the next required test.”

Completion requires evidence appropriate to the claim. A written proposal can be complete as a proposal. An animation repair is not complete merely because its prompt is long, its reference folder is large, or its isolated editor preview looks attractive. The author must show which real result improved and which integration cases remain unknown.
''',
'related': [
('Punch construction specimen', '01 Build an R6 punch from support through recovery.md'),
('Kick construction specimen', '02 Design rigid-leg R6 kicks without imaginary knees.md'),
('Rhythm comparison specimen', '03 Compose anime fight rhythm without jitter.md'),
('Source-to-preview fault isolation', '../../Animation Research/10 Separate editor preview changes from runtime regressions.md'),
('Three-observer replication proof', '../../Animation Research/03 Prove animation replication with three observers.md'),
('Interruption matrix', '../../Animation Research/12 Test interruptions as animation state transitions.md'),
('Existing falsifiable repair benchmark', '../../../R6 Animation and Non-mesh VFX 2026-10-17/Mechanics/07 A falsifiable R6 animation repair benchmark.md'),
('Reference-first creation rules', '../../../../Workflows/Reference-first creation and visual acceptance.md'),
('Current animation quality workflow', '../../../../Workflows/Animation quality workflow.md')]
}
]

SOURCES = [
{'id':'gilbert-body-mechanics','url':'https://www.animationmentor.com/blog/animation-tips-tricks-what-makes-or-breaks-a-good-body-mechanics-shot/','author':'Wayne Gilbert','publisher':'Animation Mentor','title':'Animation Tips & Tricks: What Makes or Breaks a Good Body Mechanics Shot?','publication_date':'2014-07-14','access':'Primary author written explanation read; article identifies earlier newsletter origin. No embedded media viewed.','bounded_claim':'Believable motion reflects consistent forces; breakdowns explain the cause and transition between poses.','application':'Original R6 support, contact, pose and recovery exercise; human anatomy examples are not destination joint claims.'},
{'id':'kelly-body-first','url':'https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html','author':'Shawn Kelly, crediting Glen McIntosh','publisher':'Animation Mentor','title':'Forget About the Legs','publication_date':'2006-06','access':'Opening body-first blocking explanation read. No embedded media viewed; no claim that every part of the full page was inspected.','bounded_claim':'Temporarily hiding the legs can help establish body motion before coordinating leg placement.','application':'Optional diagnostic applied with immediate R6 reachability and support checks, not permission to ignore ground contact.'},
{'id':'kelly-timing-contrast','url':'https://newsletters.animationmentor.com/newsletter/1006/feature_geek.html','author':'Shawn Kelly','publisher':'Animation Mentor','title':'Animation Tips and Tricks — timing contrast','publication_date':'2006-10','access':'Written timing-contrast explanation read; no media playback.','bounded_claim':'Contrasting buildup, pauses and release creates clearer emphasis than evenly spaced action beats.','application':'Original fixed-contract R6 rhythm comparison; no universal frame formula or copied sequence.'},
{'id':'delotto-polish-summary','url':'https://www.animationmentor.com/blog/tutorial-how-to-polish-your-animation/','author':'Animation Mentor written summary of Nicholas De Lotto tutorial','publisher':'Animation Mentor','title':'Tutorial: How to Polish Your Animation','publication_date':'2026-07-07','access':'Publisher written tutorial summary read; embedded tutorial video not watched.','bounded_claim':'Polish refines an established performance through technical cleanup, reference use and evaluation in motion.','application':'Original falsifiable R6 quality audit; no extra rig articulation or universal offset recipe imported.'}
]

def link(label, dest):
    return f'[{label}]({quote(dest, safe="/.-_")})'

def body_words(body):
    body = re.sub(r'^#{1,6} .*$', '', body, flags=re.M)
    body = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', body)
    body = re.sub(r'https?://\S+', '', body)
    return len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b", body))

for n in NOTES:
    front = '\n'.join([
        '---', f'title: {n["title"]}', 'date: 2026-10-17',
        'tags: [' + ', '.join(n['tags']) + ']',
        'status: researched-production-guidance', 'evidence: primary-text-and-existing-vault',
        'implementation: false', 'native_tested: false', 'media_viewed_for_this_note: false',
        'scope: isolated-original-exercise', '---', '', f'# {n["title"]}', ''
    ])
    related = '\n\n## Related\n\n' + '\n'.join('- ' + link(label, dest) for label,dest in n['related']) + '\n'
    (ROOT/n['file']).write_text(front+n['body'].strip()+related, encoding='utf-8')

index = '''---
title: R6 Combat Animation Production Lab
date: 2026-10-17
tags: [r6, combat-animation, production-lab, index]
status: researched-production-guidance
implementation: false
---

# R6 Combat Animation Production Lab

Four original practical studies convert the current animation research into bounded punch, kick, rhythm, and review exercises. They use primary written animator explanations and current vault engineering guidance. No new combat footage was viewed, no animation asset was created, and no Studio or remote-observer test was run for these pages.

Start with a single action. Establish the actual R6 joint contract, support story, contact region, and authorized move timing. Compare small controlled variants before adding camera motion or effects. Classic R6's rigid segments do not gain knees, elbows, wrists, ankles, or an articulated spine through a prompt. Current locomotion, Theme089/Inked Steel UI, and G-only opponent control denial remain protected.

## Studies

'''
for n in NOTES:
    index += '- ' + link(n['title'], n['file']) + f' — {body_words(n["body"]):,} body words.\n'
index += '''
## Evidence and use

The cited sources support narrow principles: body mechanics and breakdowns, body-first blocking, timing contrast, and polish. The detailed R6 exercises, audit sequence, and prompts are original proposals requiring review on the actual destination. Reading an article is not watching its embedded video. A stored reference is not automatically inspected.

'''
index += '- ' + link('Animation Research index', '../../Animation 90 Research Archive/Campaigns/INDEX.md') + '\n'
index += '- ' + link('Reference-first workflow', '../../../../Workflows/Reference-first creation and visual acceptance.md') + '\n'
index += '- ' + link('Source receipts', 'Records/source-receipts.json') + '\n'
index += '- ' + link('Content manifest', 'Records/manifest.json') + '\n'
index += '- ' + link('Validation report', 'Records/validation.json') + '\n'
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')

receipts = {'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'Primary written source research for four original R6 combat-animation exercises. Timestamp records artifact generation, not playback duration.','sources':SOURCES,'local_context':[str(ENC/'Animation 90 Research Archive/Campaigns/INDEX.md'),str(ENC/'Animation Research/04 Design a per-joint blend matrix for combat.md'),str(ENC/'Animation Research/07 Preserve anime timing through curve representation changes.md'),str(ENC/'Animation Research/08 Retarget the performance without inventing R6 joints.md'),str(ENC/'Animation Research/09 Evaluate R6 contact reachability before adding IK.md'),str(VAULT/'02 R6 Animation/Production Guides/Animation quality workflow.md')],'media_review':{'new_downloads':0,'sampled_frames':0,'continuous_video_viewing':False,'audio_review':False},'tested_implementation':False,'source_derivation_policy':'Each primary article supports one brief bounded paragraph and a short receipt; the remaining exercises are original proposals. No verbatim quotes; fewer than 200 derived words from each individual web source.'}
(ROOT/'Records/source-receipts.json').write_text(json.dumps(receipts,indent=2,ensure_ascii=False),encoding='utf-8')

manifest = {'title':'R6 Combat Animation Production Lab','date':'2026-10-17','note_count':len(NOTES),'body_word_count_method':'Remove headings, retain link label but exclude URL; Unicode word tokens including internal apostrophes/hyphens. Excludes YAML, title and Related lists.','body_word_total':sum(body_words(n['body']) for n in NOTES),'minimum_body_words':min(body_words(n['body']) for n in NOTES),'notes':[{'path':n['file'],'body_words':body_words(n['body']),'source_ids':n['sources'],'related_note_links':len(n['related']),'status':'original-proposed-exercise; primary-text-researched; no native tests or footage review'} for n in NOTES],'primary_source_urls':[s['url'] for s in SOURCES],'new_media_downloads':0,'media_viewing_claims':0,'live_game_edits':0,'limitations':['No animation asset authored or native-tested by this lab.','No continuous playback or newly sampled combat frames in this writing assignment.','Detailed move-specific and character-specific timing remains subject to actual references and live contract inspection.','Cross-boundary export, runtime, locomotion integration and remote-observer results remain untested.']}
(ROOT/'Records/manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')

bad=[]
count=0
metadata_errors=[]
for p in ROOT.glob('*.md'):
    data=p.read_text(encoding='utf-8')
    if not data.startswith('---\n') or '\n---\n' not in data[4:]: metadata_errors.append(str(p))
    for raw in re.findall(r'\[[^\]]*\]\(([^)]+)\)',data):
        if re.match(r'^(?:https?://|mailto:)',raw): continue
        count+=1
        dest=unquote(raw.split('#')[0])
        if not (p.parent/dest).resolve().exists(): bad.append({'source':p.name,'target':raw})
validation={'notes_validated':len(NOTES),'markdown_files_validated':len(list(ROOT.glob('*.md'))),'local_links_checked':count,'broken_local_links':bad,'metadata_errors':metadata_errors,'minimum_body_words_required':800,'body_word_counts':{n['file']:body_words(n['body']) for n in NOTES},'word_floor_pass':all(body_words(n['body'])>=800 for n in NOTES),'scope':'Owned Production Lab only; no assertions about native tests or sibling note completeness.'}
# This report is itself an indexed artifact; validate its link after writing.
(ROOT/'Records/validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
validation['broken_local_links']=[x for x in bad if x['target']!='Records/validation.json']
(ROOT/'Records/validation.json').write_text(json.dumps(validation,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'words':manifest['body_word_total'],'minimum':manifest['minimum_body_words'],'local_links':count,'broken':validation['broken_local_links'],'metadata_errors':metadata_errors},indent=2))
