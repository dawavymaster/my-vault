from author import add

add(13,'Evaluate arena routes as opportunities with costs',['S11'],r'''
## Evidence boundary

Bungie's May 2024 map introduction explains its arenas through spawn positions, contested resources, longer and shorter sightlines, elevation and exposed approaches. That is a useful primary example of discussing a map through playable relationships. The map-pack section was read and one Eventide Labs callout diagram was viewed. The linked walkthrough was not watched and the arenas were not played. [Primary map introduction](https://www.bungie.net/7/en/News/article/twid-05-02-2024).

## One diagram actually inspected

The [official callout diagram](Records/References/Bungie-Eventide-Labs-callout-map.jpg) places Warehouse and A at the lower left, Ice Caves and C on the right, and Servitor and B toward the upper left. Dark obstacles break up a pale floor shape; the orange circular Generator is a conspicuous upper-right landmark. Pink initial-spawn symbols distinguish the Warehouse and Ice Caves sides, while purple and green diamonds distinguish ammo categories. These are observations of one resized still, not measured traversal or sightline results. The diagram alone cannot establish player-eye visibility or camera clearance.

## Original arena experiment

A map is not fair merely because both sides have the same number of doors. A route offers an opportunity and imposes costs: travel time, visibility, commitment, exposure, uncertainty or loss of another position. Before adding visual detail, describe those relationships for a hypothetical three-route arena. The purpose of this exercise is to test a design, not to prescribe three lanes for every genre.

Give the center route a direct approach, one side route a protected but longer approach, and the other a raised position with a constrained exit. These are proposed test fixtures, not changes to an existing map. Write down what makes each route worth choosing and what prevents it from dominating. If the elevated route is safer, faster, better for every character and easy to leave, its tradeoff exists only in the designer's description.

Evaluate the routes using several movement and attack profiles. A ground-based close-range fighter, a ranged character and an approved flying character can experience the same geometry differently. Preserve BZ1 locomotion and the existing flying exception during any eventual tests; changing movement to rescue a map would confound the comparison. Record which profile was used rather than averaging all traversal into one number.

## Controlled route review

First walk the route without combat and note what can be seen before committing. Identify the first decision point and the last safe opportunity to change direction. Then repeat with an opponent occupying each important position. The relevant question is not simply whether the route reaches the objective, but whether the player has a perceivable option when the route is contested.

Use a small scenario matrix: fresh spawn, returning after defeat, approaching while already under pressure, leaving after a successful exchange, and moving with a teammate. These scenarios reveal different problems. A route that works for an undisturbed approach can become a trap when returning players repeatedly enter an established opponent's sightline. A generous escape path can also become a risk-free harassment loop. Neither behavior is automatically wrong; it must match the intended match experience.

Inspect camera clearance and effect visibility along the same route. A third-person fighter needs enough visibility to read body poses and incoming actions. Decorative objects can obscure contact or hide the beginning of a jump. Conversely, stripping all structure can remove useful occlusion and spatial identity. Log the specific obstruction, view and action rather than making a global demand for either more detail or less detail.

For an FPS adaptation, record how long the player is exposed before reaching cover and what information is available before peeking. For a horror adaptation, separate a deliberately uncertain destination from an accidentally unreadable exit. For a social trend game, test whether new arrivals can find the active gathering point without following a veteran. These are distinct questions, not one universal map-quality score.

## Failure signatures and acceptance

- **Paper symmetry:** the plan looks balanced but one side sees an approach earlier. Compare actual player viewpoints.
- **Dominant route:** one path wins on every relevant cost. Identify the missing tradeoff before adding more paths.
- **Return trap:** defeated players repeatedly re-enter danger without useful information or alternatives. Inspect spawn-to-choice flow.
- **Camera tax:** a route's difficulty comes from clipping or occlusion rather than the intended tactical risk. Separate camera defects from deliberate cover.
- **Art camouflage:** attractive landmarks conceal missing route purpose. Require a one-sentence gameplay reason for each major space.

Pass an initial layout review when route choices have explainable costs, multiple supported profiles retain meaningful decisions, and bad states are recorded for subsequent playtests. Do not declare a map balanced from traversal alone. Match outcomes, repeated encounters and player interpretation remain untested. A professional report retains those gaps rather than treating an elegant plan as shipped evidence.

## Compact Claude review prompt

“Inspect this arena using current movement rules. For each route, identify opportunity, exposure, commitment and exit cost. Review spawn, return, pressure and retreat scenarios for ground, ranged and supported flying profiles. Capture actual viewpoints before claiming sightline or camera results. Propose the smallest geometry change that addresses one observed failure and preserves accepted landmarks.”
''',[1,2,3,5,7,14])

add(14,'Test replay variation without confusing it with fairness or fun',['S12'],r'''
## Evidence boundary

Michael Booth's Valve presentation explains Left 4 Dead's controlled encounter variation and an estimated intensity signal used for pacing. It distinguishes changing encounter frequency from changing difficulty. The replayability and pacing sections were studied as extracted slide text, including the stated limitations of the estimate. No presentation video, gameplay or audio was viewed. This historical production account is not proof of an appropriate Roblox algorithm. [Primary Valve presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf).

## Original experiment: three explanations for the same complaint

When a player says a mode feels repetitive, several different failures may be present. The decisions may repeat without new consequences. The pace may remain flat. The available strategy may collapse to one obvious answer. Adding random events addresses none of these automatically. Start by asking the player to describe the repeated moment, then inspect the relevant sequence rather than changing the whole mode.

Prepare a hypothetical cooperative training encounter with a fixed objective and several authored encounter opportunities. Keep a stable control version. In one alternative, vary where the next challenge is approached. In another, keep the location stable but vary the time available between challenges. In a third, change the required team coordination. Treat these as separate experiments first, so a positive response can be connected to an actual design variable.

Do not secretly add a director to competitive SMASH matches. Opponent agency and the information contract need their own review, and the project has not authorized a new live mode here. The cooperative fixture is a production exercise that could also inform survival, horror or a practice mode. In a competitive arena, much of the variation may come from players and roster interactions rather than externally generated threats.

## Make a repeated test reproducible

Record the scenario version, initial state, participant group, event selection and any random seed if the implementation exposes one. A seed alone is not a guarantee of identical results in a networked simulation, so log important actual events as well. Maintain one repeatable case for debugging and a separate set of varied cases for coverage. Reproducibility and variety solve different problems.

After each run, ask what changed the participant's plan, where they had time to reassess, and whether the result felt explainable. Compare those answers with the event timeline. An unexpected event can be exciting, confusing or unfair; the same surprise should not be credited as a success merely because the player reacted strongly. Likewise, a quiet interval can support planning or become empty waiting. Its value depends on the decisions available during it.

Use behavioral indicators as imperfect clues, not a direct emotional measurement. Repeated damage, delayed movement or frantic input can have competing explanations: challenge, unfamiliar controls, confusion, distraction or technical problems. Review qualitative observations alongside the trace. If an automated rule reacts to a noisy proxy, test its failure cases before interpreting the output as player understanding.

## Preserve authorship and operational limits

Define invariants that variation may not break. Examples for the hypothetical fixture include a traversable exit, reachable objective, understandable warning, valid participant state and an opportunity to recover from a failed attempt. A generated sequence that violates an invariant is defective even if some runs are entertaining. Keep the authored dramatic purpose visible: why this challenge exists and what it lets the player practice.

Also define a workload envelope and measure representative worst cases. Randomness can accidentally align expensive effects, enemies and sounds. A successful quiet run says little about that case. Performance measurement belongs to the eventual implementation; this document proposes the scenarios and does not report frame rates or memory results.

## Failure signatures and acceptance

- **Randomness as content:** events differ but the player's decision remains identical. Change the decision structure.
- **Unexplained punishment:** variation removes an expected response without a readable signal. Review the invariant and warning contract.
- **Proxy overconfidence:** a numerical intensity value is presented as a verified emotion. Restore the uncertainty label.
- **One lucky run:** a favorable sequence is used to approve the generator. Review adverse and repeated sequences.
- **Debugging loss:** a failure cannot be reconstructed because only an aggregate score was saved. Improve event evidence before more tuning.

Accept a prototype when it produces distinct, understandable decisions across recorded cases while preserving invariants. Fun, long-term replayability and fairness require player evidence beyond this proposed experiment. Do not claim they have been achieved by adding procedural logic.

## Compact Claude review prompt

“Identify whether repetition comes from decisions, pacing or dominant strategy. Propose one controlled variation experiment with a stable baseline, invariants and event evidence. Explain competing interpretations of any player-state proxy. Keep cooperative experiments separate from competitive rule changes. Report what was tested and what remains a hypothesis.”
''',[4,6,8,10,13])
