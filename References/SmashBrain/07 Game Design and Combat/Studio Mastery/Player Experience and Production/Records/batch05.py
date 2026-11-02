from author import add

add(15,'Give horror spaces an acoustic identity with reliable boundaries',['S13'],r'''
## Primary anchor

SOMA audio director Samuel Justice describes deliberately contrasting underwater and air environments, recording material in real spaces, and making room context affect playback. The article also includes dialogue-production commentary. The body was read; its audio examples and recording video were not played. The following small-environment experiment is original, not a claim that SOMA's implementation exists in Roblox. [Developer account](https://frictionalgames.com/2015-09-soma-behind-the-sound/).

## Original problem: atmosphere becomes a false alarm

A horror room needs more than a low drone. Its sound can imply size, material, machinery, safety or danger. If every creak sounds like an approaching enemy, a player may stop trusting the information. If every room has the same acoustic treatment, the environment can lose identity. The design task is to define what changes when the player crosses a boundary and which meanings remain stable.

Create a hypothetical three-space exercise: a compact service room, a larger turbine hall and a narrow flooded passage. Do not build a complete horror game to test this question. Assign each space a persistent identity, a small set of player-generated sounds, and one event that demands action. Describe those jobs before selecting recordings. The turbine's mechanical rhythm might establish location; a latch opening behind the player might communicate a new route or threat. The two should not accidentally use the same distinctive cue.

Write an acoustic boundary contract. It should say where a sound originates, whether it belongs to the room or follows the player, and what should happen when the door closes or the listener moves away. This is a production specification, not an assertion about current engine behavior. Have engineering confirm the actual supported behavior before implementation. A visually sealed wall with an unchanged nearby source can break the intended relationship even if the individual recording sounds excellent.

## Proposed review procedure

Review an authored route that passes through each space and then returns. Keep the route and event sequence fixed for the first comparison. Ask listeners to identify when the environment changed and which event suggested a response. Do not ask whether the sound was “scary enough” first; that broad question can conceal a failure to understand space.

Next repeat without the action-demanding event. If listeners still consistently infer an approaching threat from routine machinery, decide whether that uncertainty is intentional and sustainable. A false alarm can be a deliberate dramatic beat, but constant accidental warnings impose a tax on every later cue. Record the interpretation and the context; do not infer prevalence from one person's reaction.

Test transitions at different movement speeds and while turning the camera. A transition that works during a slow cinematic walk may be abrupt during normal traversal. Examine the return trip too: entering a room from a different doorway can reveal that the assumed source location was wrong. This is particularly important when an effect is authored for one showcase route and then reused in an explorable environment.

For a SMASH application, use the method only when a cinematic or arena subspace actually calls for environmental audio. Preserve combat cue priorities and the current voice subtitle treatment. Atmosphere should not mask the information needed for a competitive response. This research does not authorize adding horror mechanics or altering a live map.

## Failure signatures and acceptance

- **Room identity follows the camera:** the environment sounds unchanged after crossing a meaningful boundary. Inspect source ownership and transition conditions.
- **Every ambience is a warning:** routine sound repeatedly implies a threat that never arrives. Separate dramatic uncertainty from accidental misinformation.
- **One-way polish:** the intended entrance sounds convincing but the return route exposes abrupt changes. Review the complete traversal.
- **Processing replaces direction:** heavier distortion is added without a defined spatial or dramatic purpose. Return to the boundary contract.

Pass an early design review when each space has a distinct intended job and transitions can be tested reproducibly. Accept an implementation only after actual listening in the delivered environment. A source article, waveform or asset count cannot establish the result. No such listening or game test occurred here.

## Claude prompt

“Define the acoustic identity of these spaces and distinguish atmosphere from actionable information. Write source ownership and boundary behavior before requesting more assets. Propose a repeatable out-and-back route, a no-threat comparison and concrete listening questions. Label unknown engine behavior and preserve approved combat and subtitle rules.”
''',[4,10,14,22])

add(16,'Synchronize weapon readiness with animation and sensory feedback',['S14'],r'''
## Primary anchor

Riot's weapon-art article describes recognizable animation and audio beats that communicate weapon state, plus different first-person and third-person effect treatment. Its body was read and its muzzle-flash concept sheet was inspected. The account concerns VALORANT's historical design, not a Roblox implementation specification. [Primary article](https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/).

## One concept sheet actually inspected

The [existing vault reference sheet](../../Studio%20Practice%20Expansion%202026-10-24/Second%20Pass/Art%20and%20World%20Production/Sources/VALORANT_Muzzle_Concepts.jpg) pairs side-profile weapon views with first-person views in two horizontal groups. White flash shapes vary between narrow rays, broader starbursts and softer smoke-like forms against a gray background. The pairing makes viewpoint differences inspectable. It does not reveal effect duration, audio, firing cadence or shipped gameplay behavior; those require other evidence. This session inspected the image again for a distinct readiness question; a byte-identical temporary copy was removed rather than counted as new reference storage.

## Original production experiment

A gun can look ready before the game accepts an input, or look busy after it has become usable. Both discrepancies can feel unresponsive even when the programmed duration is intentional. Define the semantic events first: input received, action committed, resource changed, next input accepted, and recovery complete. Then map visible and audible events to those meanings. Do not use an attractive animation beat as an implicit gameplay contract.

Use a hypothetical reload as the test object. Review a normal reload, an interrupted reload, an empty-resource attempt and a rapid return to aiming. For each, record what the player is allowed to do and what the presentation implies. A magazine entering the weapon may be a useful cue, but it is not automatically the moment the actual game becomes ready. The chosen relationship must be consistent and learnable.

Test first-person and observer views separately. The player's hands can carry detailed handling information that an opponent cannot see at distance. An opponent may need a broader pose or sound to recognize the same phase. Equivalent information does not require identical effects, and a first-person flash that looks satisfying in isolation may obscure the next aiming decision. Compare in the intended view with the target present.

## A state-boundary capture

Request a short delivered recording with a small event trace aligned as accurately as the environment permits. Ask an observer to mark when they believe the weapon is ready before showing the trace. Compare that mark with the actual input-acceptance event. If the clocks cannot be aligned, preserve that uncertainty; do not invent frame-precise conclusions from separate recordings.

Repeat with action cancellation and input near the state boundary. Look for a success sound that plays despite the action failing, a stale animation that continues after interruption, or a resource indicator that updates before the committed change. These cases can explain complaints that are mistakenly attributed to low frame rate or slow animations.

For an arena fighter, the same method can review a charged strike, prop preparation or recovery pose. Keep the current post-M1 recovery and scoped exceptions intact. The exercise identifies a communication or integration defect; it is not permission to shorten approved timings. R6 limitations require readable torso and rigid-limb staging rather than invented joints.

## Failure signatures and acceptance

- **Ready-looking lockout:** the pose and sound announce completion while input remains unavailable. Investigate the semantic mismatch.
- **Interrupted success:** cancellation leaves a completion cue or resource change behind. Review ownership and cleanup.
- **Viewpoint inequity:** the user sees a clear phase while an opponent receives no useful signal. Evaluate the intended information contract.
- **Flash hides the task:** the effect conceals the target or next cue at normal cadence. Test in context rather than approving the concept sheet alone.

Pass when the relevant state meanings agree across actual behavior and the tested presentation channels. Fail if the review offers only a still or a source quotation as proof of responsiveness. This note contains a visual concept inspection and proposed tests, not runtime or listening results.

## Claude prompt

“List the real action-state boundaries and compare them with animation, sound and UI cues. Inspect normal, interrupted and boundary-input cases from player and observer views. Preserve approved timing. Diagnose a specific semantic mismatch before changing speed or effect density, and separate concept-sheet evidence from delivered gameplay evidence.”
''',[1,2,9,10,12,22])

add(17,'Teach cooperation through reciprocal responsibilities',['S15'],r'''
## Primary anchor

Hazelight founder Josef Fares introduces It Takes Two as a co-op experience whose mechanics and narrative are intended to support one another, with variety serving that relationship. This is a primary creative-intent account, not a measured learning study. The article body was read; its trailer was not watched. The teaching protocol below is original. [Developer introduction](https://blog.playstation.com/2020/12/10/introducing-it-takes-two-the-wildest-co-op-ride-of-your-life/).

## Original problem: two players but one learner

Putting two players in a room does not guarantee cooperation. One player may solve the task while the other waits, repeats an instruction or follows a veteran without understanding. Review the dependency between roles: what each person knows, what each can change, and why both contributions matter. A task requiring two simultaneous button presses can still contain little meaningful collaboration.

Create a hypothetical cooperative training room with a movable barrier and a receiver that must be reached. Player A can change the barrier's configuration; player B can observe a route detail that A cannot see from the control station. This is a proposed teaching fixture, not a new SMASH mode. Specify how the pair can communicate through supported in-game signals so the exercise does not assume voice chat or an existing friendship.

Draw a dependency table with four columns: information available, available action, visible consequence and partner opportunity. Every role should have something meaningful to notice and something useful to do. The table also reveals accidental deadlocks, such as a control that can only be operated after the other player has passed through the blocked route.

## Three learning passes

In the first pass, let each player safely explore their own action and see a consequence. Do not force immediate simultaneous timing before they understand the controls. In the second pass, create a clear reason to combine those actions. In the third, change one relationship—perhaps which side sees the route—and observe whether the pair adapts without a full repeated explanation.

Record communication as part of the evidence. Who notices the problem? Who proposes the solution? Does the second player understand the reason, or merely obey? A successful completion can hide a poor learning experience. Ask each participant separately to explain their role afterward; disagreement is a useful diagnostic rather than proof that one person played badly.

Include asymmetric experience levels. A veteran may naturally take over and make the sequence appear easy. Review whether the novice has a protected opportunity to understand and contribute without being patronized. The answer is not necessarily a forced pause; it may be a clearer role consequence, a safer retry or an interaction that the expert cannot perform on their behalf.

## Recovery and absence

Test what happens when one player makes a mistake, leaves the task or changes focus. A cooperative teaching space should expose how to recover. If one error forces both people to replay a long explanation, the lesson may become frustrating before the intended skill is learned. Conversely, automatically correcting every mistake may hide the causal relationship.

For a future SMASH cooperative exercise, preserve actual combat and movement rules and keep it distinct from competitive balance. The current game does not gain a new mode from this note. A character's support action should be judged by what opportunity it creates for another player, not only by its particle count or healing number.

## Failure signatures and acceptance

- **Passenger role:** one participant waits while the other performs all meaningful work. Inspect the dependency table.
- **Communication monopoly:** the design works only when a veteran dictates every action. Test supported nonverbal information and role clarity.
- **Fragile sequence:** one mistake produces an unexplained deadlock. Design a readable recovery state.
- **False transfer:** the second challenge repeats identical instructions and is counted as independent learning. Change a relevant relationship.

Pass a teaching prototype when both participants can explain and perform their contribution in the changed situation. This does not establish long-term cooperation, accessibility or enjoyment across all groups. No player session occurred here; the output is a proposed protocol with clear observation questions.

## Claude prompt

“Map each co-op role's information, action, consequence and partner opportunity. Identify passengers, deadlocks and voice-chat assumptions. Design safe individual discovery, combined use and one changed transfer situation. Record who understood the relationship, not only whether the pair finished. Preserve existing game rules and label the exercise as proposed.”
''',[7,11,14,18,20])

add(18,'Make assistance boundaries understandable in racing and simulation',['S16'],r'''
## Primary anchor

Turn 10 describes Forza Motorsport's driving assistance as configurable features developed with relevant players. Its account separates informational audio from combinations of steering, braking and throttle assistance, and acknowledges that learning the cues takes practice. The article body was read; the demonstration was not played or listened to. These are historical design precedents, not proof of any Roblox feature. [Primary account](https://news.xbox.com/en-us/2023/04/27/forza-motorsport-accessibility-features-blind-driving/).

## Original production problem

An assist can make an action possible while leaving a player unsure who caused the result. In a racing or simulation game, distinguish information support, input transformation and automated control. A cue that helps the player judge a corner is different from a system that turns the vehicle for them. Both may be valuable, but the player needs an understandable contract.

Create a control-responsibility table for a hypothetical vehicle. For steering, acceleration, braking and gear selection, record what the player requests, what the system may change, when it intervenes and how the player learns that intervention occurred. Do not infer the implementation from a setting name such as “easy driving.” Inspect actual behavior before claiming what it does.

Use a short practice route with a straight, a broad turn, a tighter turn and a safe recovery area. This is a general genre exercise and is unrelated to E-RIDE. The purpose is to reveal the control relationship, not to imitate a specific commercial track. Test one assist combination at a time before exploring interactions among several options.

## A proposed intervention test

Ask the participant to predict what will happen before entering each segment. Then compare prediction, input and delivered movement. A mismatch can arise because the setting is unclear, because the cue is misunderstood, because the assist behaves inconsistently, or because the underlying vehicle model is unfamiliar. Those explanations require different revisions.

Include deliberate edge cases: releasing the control, reversing an input, entering a turn too quickly, returning after a pause and recovering from a stop. Record whether the assist yields smoothly, continues acting unexpectedly or leaves the player in an unclear state. A lap completed with assistance does not by itself establish understandable control.

Test configuration as part of the experience. Can the player discover what the setting changes, try it in a safe context and restore a previous configuration? A dense menu of independent toggles can create combinations the team never evaluated. Group settings by their role and explain dependencies without hiding meaningful choice. Keep a small set of tested combinations documented alongside open cases.

## Learning and competitive implications

For an informational cue, verify that the player can connect its meaning to an action. For automated assistance, verify that the boundary is predictable and that the player retains the intended decisions. Do not pretend these are identical evaluations. Also review whether a setting changes competition, matchmaking expectations or recorded results. This is a design review question, not an instruction to punish players for using access features.

In SMASH, the general lesson is relevant to any proposed aiming, camera or movement assistance. It does not override the approved Batman hold-Space glide contract or existing locomotion. A developer must surface a proposed behavior change explicitly instead of importing a racing accessibility convention into an unrelated character system.

## Failure signatures and acceptance

- **Invisible takeover:** the system acts while the player believes their input has sole control. Explain and test the intervention boundary.
- **Setting-name certainty:** reviewers assume behavior from a label without inspecting it. Replace the assumption with evidence.
- **Combination blind spot:** individually acceptable assists conflict when enabled together. Maintain a combination test matrix.
- **Completion-only approval:** finishing the route hides confusion about cause and effect. Ask for prediction and explanation.

Accept a prototype when its control responsibilities are understandable under the tested cases and meaningful configuration changes can be recovered. Actual players and delivered behavior are required for a release decision. No driving, accessibility or runtime test was performed here.

## Claude prompt

“Separate informational cues, transformed inputs and automated actions. Map control responsibility and test release, reversal, overspeed, pause and recovery cases. Explain settings in terms of behavior, record evaluated combinations and preserve existing project controls. Do not equate assisted completion with understanding or claim accessibility from documentation alone.”
''',[5,7,11,17,19,21])
