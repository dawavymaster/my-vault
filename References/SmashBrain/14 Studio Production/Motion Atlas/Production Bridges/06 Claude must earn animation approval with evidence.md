---
title: "Claude must earn animation approval with evidence"
date: 2026-10-17
tags: [research, r6, production-bridge, evidence]
status: original-synthesis-and-proposed-exercise
implementation: false
---

# Claude must earn animation approval with evidence

[Reference-First Workflow](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [Owner R6 Standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Mocap](../../../02%20R6%20Animation/Motion%20Atlas/Real%20Motion/06%20Translate%20human%20and%20mocap%20reference%20into%20deliberate%20R6%20staging.md) · [Cases](../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/INDEX.md) · [Production](../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Production%20Sources/INDEX.md) · [Atlas](../../../90%20Research%20Archive/Campaigns/Motion%20Manga%20and%20Character%20Atlas%202026-10-17/INDEX.md)

## The purpose of this contract

The owner wants the vault used during creation, not mentioned after a generic result is produced. This note defines a practical retrieval and review contract for an animation task. It is an instruction set for using evidence and checking work; it does not train model weights or promise perfect animation. A large archive provides choices. The agent still has to select relevant material, inspect it and explain its adaptation to the actual rig.

Start with a concrete task sentence: actor, action, rig, presentation context, intended duration and preserved systems. Then retrieve the current owner rules, the relevant hero record, one motion study, one character/cinematic study and the engine or authoring reference needed for the specific mechanism. Read focused sections. Loading millions of words into a prompt is not a substitute for selecting the few passages that constrain the problem.

## Evidence before authorship

The response should identify which local media it actually opened, source IDs and timestamps, what was visibly observed, and what remains uncertain. Metadata discovery, downloading, sampled stills, continuous playback and audio review are different stages. A contact sheet can support pose and composition observations while missing a twitch between samples. If playback is unavailable, say so and keep smoothness acceptance unresolved.

Write three columns before implementation: source-observed, owner-required and proposed. A source might show an arm extending and returning. The owner might require a specific R6 kick phase and forbid non-G control denial. The proposed version might choose a stronger torso turn or a shorter recovery. Mixing those categories makes an invented number look authoritative. Keeping them separate makes revision possible.

The selected reference must answer a production question. “Looks cool” is a discovery reason, not a complete authoring instruction. Better questions are where the support changes, how the audience identifies the next destination, what object owns an effect, or how the final pose prepares the next action. State the question and the visible evidence that helps answer it.

## Author in passes that expose errors

First create a pose and event plan. Name support intervals, prop states, camera changes and recovery destinations. Classic R6 has rigid limb blocks, so human elbow, wrist, knee and ankle solutions cannot be copied literally. Use the owner's deliberate torso-leg overlap for tucked crouches and whole-body kick construction. Preserve the approved movement controller and UI; an animation brief does not authorize broad system replacement.

Second, build an effects-off offline blockout. Use fixed diagnostic cameras and the intended presentation camera. Check legibility, reach, clearance and continuity. A support report should include coordinate space and cadence, plus the witness being tracked. A temporary actor root for the offline demonstration is not automatically the live character's authoritative root. State how integration would eventually be handled before touching gameplay code.

Third, test the transitions. Include a normal completion, a miss, a cancellation where the owning system allows it, and an interruption/cleanup path for any authorized cinematic. The returned pose must be compatible with the existing state. An isolated attractive strike can still fail if its start assumes a different stance or its end snaps into locomotion.

Fourth, add spatial non-mesh effects to reinforce already readable action. Physical equipment, costumes and sets remain meshes; Green Lantern constructs retain the documented VFX exception. A larger glow must not become a repair for missed contact. Keep effect ownership, activation and residual lifetime visible in the event plan.

## Grade evidence and appearance separately

Use distinct review outcomes: source relevance, silhouette/acting, contact/support, temporal continuity, prop/effect ownership and runtime integration. Do not collapse them into a perfect numerical score. A source can be relevant while the adaptation is poor. A render can look attractive while using unsupported engine assumptions. A synthetic numeric test can pass while the movement feels weak.

Each rejection should point to an observable defect and a proposed correction. “Make it smoother” is too vague if the problem is a planted foot translating, competing transform writers or an intentional stepped pose that was sampled badly. Identify the interval, coordinate space and likely mechanism. Change one mechanism, regenerate comparable evidence and state whether the defect improved. Never declare success merely because more keys were added.

For comparative review, keep camera, clip duration, lighting and export settings stable unless one of them is the variable under test. Save the old version and the reason for the change. A before/after comparison with different framing cannot reliably show that the body performance improved. Review the actual produced files, not only the script that intended to generate them.

## Copyable task contract

Before authoring, read the current SmashBrain owner rules and the focused notes linked here. Retrieve actual relevant reference media and report what you opened. Separate observed evidence, project requirements and your original design. Build an offline R6 blockout with a phase ledger, support witnesses, prop/effect ownership and a named recovery destination. Use intentional tucked-leg overlap where the owner requires it; do not invent missing limb joints. Preserve approved locomotion, UI and balance, with opponent control denial exclusive to G. Evaluate the animation without effects from fixed and gameplay views, then add approved spatial non-mesh effects. Produce comparable before/after media, list failures and repair them, and distinguish sampled inspection from continuous playback and tested implementation. Do not claim perfection, native validation or footage review that you did not perform.

The contract should be attached to a concrete production task with its actual assets and permitted changes. It is not a reason to repeatedly request permission for reversible authorized work, nor to install tools or edit live systems outside scope. This research pass supplies the contract and linked evidence routes; it does not certify a newly produced animation.

[Production bridge index](INDEX.md)
