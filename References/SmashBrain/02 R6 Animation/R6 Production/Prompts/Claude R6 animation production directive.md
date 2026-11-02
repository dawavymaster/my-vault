---
title: "Claude R6 animation production directive"
tags: [research, animation, r6, claude]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Claude R6 animation production directive

Related: [Research index](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) · [Mandatory workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) · [Mechanics](../Mechanics/INDEX.md) · [Direction and VFX](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/INDEX.md) · [Reference studies](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/References/INDEX.md)

## How to use this directive

Use this as the production brief for an authorized R6 animation task. Fill the task variables and follow the relevant stages. It is intentionally more detailed than the startup instruction, which only routes Claude here. This document is an original production procedure assembled for the owner's recurring failures; it is not a claim that any current cutscene has been fixed. A task limited to research or critique stops at its authorized boundary.

### Task variables

Record the character, exact action, current source files and revision, actual target rig, authoring and playback rates, duration or gameplay timing constraints, camera/view, available reference paths, approved behaviors to preserve, permitted edits and delivery target. Identify whether the task is a cinematic performance, gameplay attack, locomotion repair or effect-only change. These jobs have different authority and timing contracts. Do not silently convert a cosmetic polish request into a combat redesign.

### Mandatory opening instruction to Claude

You must use SmashBrain before authoring. Do not rely on your general animation knowledge, the filename of a reference, or a prior assistant's confidence. Read current owner preferences and relevant specialist notes. Open actual selected references from the vault, including the owner's footage where applicable. Learn the intended body mechanics, timing, camera and visual language from visible evidence, then adapt that evidence to the actual R6 rig. You are responsible for explaining the adaptation in a short reference receipt. You are not required to read every gigabyte for each task, but you are required to retrieve enough relevant evidence to support the specific work.

Do not claim footage was watched when you only extracted stills. Do not claim a contact is stable merely because the ankle-like bottom of a block looks close to the floor in one frame. Do not claim the result is polished because a script ran without an error. Quality means the viewer can read the intended action, its cause and consequence, the feet obey the authored support plan, and the candidate has survived the relevant visual and runtime checks.

## Stage 1 — Diagnose before generating more keys

Start with the owner's visible complaint. Write an observation such as: “The left leg reverses for one sample during the return from the cross,” “The supporting block drifts while the torso travels,” or “The pose is clear in Blender but oscillates in Studio.” Avoid “needs more polish” as a diagnosis. Record the interval, camera and playback conditions. If no candidate can be inspected, state that the diagnosis is hypothetical and prepare a reproduction protocol rather than asserting a cause.

Classify competing explanations. An authored twitch may come from a poor breakdown, a rotation wrap, a constraint switch, an overshooting handle, a near-zero-length time interval or alternating samples. Runtime twitch may come from two transform writers, a track restart, an inappropriate blend, root movement applied twice, stale callbacks or inconsistent time evaluation. Camera shake or a moving field of view can make stable world-space motion appear unstable. Isolate these categories before smoothing curves. A smoothing pass can erase intention while leaving the actual ownership bug untouched.

Use a stable view and effects-off render to inspect the body. Compare the same interval in the source, baked data and final player. If source is clean and final playback fails, preserve the approved source while investigating the transfer. If the source itself has the defect, do not compensate in the runtime with an unexplained opposite offset. Keep a small reproducible failure clip and exact sample times so that the eventual correction can be checked against the same problem.

## Stage 2 — Extract lessons from selected footage

Choose references by the question they answer. A finished block-rig sword showcase can teach how a whole arm and torso present a blade arc. A long cinematic can teach escalation and aftermath. A source tutorial can teach a tool operation. None automatically proves the others. Prefer a close match to target rig limitations for footwork. Use articulated film or anime references for intention and timing while explicitly translating joints the R6 rig does not possess.

For each useful phrase, identify the readable preparation, the direction of effort, the dominant support, the attack path, the reaction and the new stable state. Distinguish an observed feature from an explanation inferred from it. A crescent in a rendered video does not prove the creator used a Trail object. A low stance does not prove a knee joint exists. A visible apparent hold does not establish exact duration until the neighboring frames or playback have been inspected.

Write three concrete takeaways and one thing not to copy. Examples: separate the sword from the torso at the anticipation; let the shoulder lead the whole rigid arm; end the arc before the next guard becomes unreadable. Do not copy a cinematic camera trick that hides the feet if the new task is a gameplay footwork repair. Do not transplant dramatic multi-second slow motion into an attack whose approved combat timing is short.

## Stage 3 — Author support and intention on actual R6

Treat the head, torso, two arms and two legs as the actual rigid masses found in the rig. Inspect joint pivots and rest offsets. Do not add elbow or knee motion only in Blender and assume it will survive export to classic R6. Do not fix an unreachable planted position by stretching a limb without an explicitly approved deformation design. A good adaptation uses torso rotation, root height, whole-limb arcs, stance width and changes of support.

Create a contact ledger before adding dense movement. Mark each interval as left support, right support, double support, intentional pivot, intentional skid or airborne. Specify the support point in the supporting surface's coordinate frame, its world transform over time, the planned toe/edge approximation if used, ground surface, permitted rotation and lift/plant times. On static ground these can be evaluated in world space; on a moving platform the planted point correctly moves with the surface. The word “planted” means an actual stationary contact in the chosen ground space, not “moves only a little every frame.” Cumulative drift matters. A small per-frame offset repeated throughout a hold can still skate visibly across the floor.

Plan the root trajectory with the support. A rigid leg has limited reach; two fully fixed foot blocks and a freely moving torso are not generally compatible. If the pose is impossible, revise the root, support transition, stance or action. Do not hide the contradiction with a last-frame leg snap. For a step, establish departure, clearance, travel and arrival. Review the bottom corners of the block near the ground, not just its center. An angled limb can clip even when its nominal end position passes a scalar height check.

Start from a few strong intent poses. Give each one a verb: challenge, recoil, evade, drive, catch, redirect, recover. Distinguish the lead limb and counterbalancing mass. If the silhouette collapses, change the pose or camera before adding secondary motion. Express an anime accent through clear spacing and contrast; a rapid change should have a destination and a reason. A continuous random tremor does not become expressive merely because the word “energy” is in the brief.

## Stage 4 — Build timing without flattening the action

Preserve approved contact and damage timings. Separate input responsiveness from presentational preparation. A cinematic may deliberately delay an attack to show intent; a gameplay move must honor its existing action contract. State seconds alongside authored frame numbers and record the frame rate. Never transplant a “six frame” recipe between 24, 30 and 60 fps without deciding what duration is intended.

Give the viewer a clear action phrase: preparation, travel, contact or pass, recoil and recovery. These phases do not need equal durations or identical easing. A sharp strike can coexist with a readable anticipation and a quieter recovery. A deliberate pose hold may preserve tension with restrained secondary movement. Do not interpret “no dead holds” as an instruction to oscillate every body part continuously.

Check the spacing at normal speed first. Then inspect key boundaries, contact frames and midpoints. Add targeted subframe probes around known bake or rotation discontinuities. Check whether an apparently clean key sequence takes an unintended path between keys. Preserve the existing contact time when revising an arc unless the task explicitly permits retiming. Recheck any sound, camera or effect event whose phase depends on the changed motion.

Treat purposeful stepped poses, animation on twos, smear poses and hit-stop as different decisions. A held drawing-style pose can be intentional; an unplanned single-frame reversal is a defect. A smear belongs to a particular fast interval and should not introduce an arbitrary teleport into a collision-relevant body. Hit-stop requires coordinated clocks for the intended presentation layers; it must not accidentally freeze gameplay or apply extra damage. Keep the G-only control-denial rule intact.

## Stage 5 — Make non-mesh effects serve the motion

For each effect layer, state its job: origin, buildup, directional path, impact accent, pressure, residue or identity. Follow the owner's latest rule: all VFX use spatial ParticleEmitters, Beams, Trails or flipbooks; only Green Lantern constructs may be mesh. Make spatial placement explicit: which attachment, which local axis, which world region, which orientation and whether the particles stay attached or are left behind.

Non-mesh does not mean a giant flat sticker in front of the camera. Depth can come from separated emission positions, motion parallax, directional trails, beam paths, layering and scene occlusion. A single particle image still does not become a solid volume. Do not claim the rendered reference reveals its implementation. Prototype the simplest representation that preserves the intended appearance, then inspect it from the final camera, the opponent view and an oblique view.

Synchronize effect phase with the body. The buildup starts where the character gathers force. The directional layer follows the intended limb or weapon trajectory. The impact begins at the actual authored contact location. Residue inherits a believable direction and decays before it hides the next action. Avoid an effect's visual leading edge outrunning the blade without an explicit supernatural projectile design. Avoid a full-screen bright disk that erases the very pose the animator spent time making readable.

Physical props, weapons, costumes and sets remain meshes. Green Lantern's constructed dragon may use geometry; its surrounding energy, sparks, wake and breath effects use non-mesh layers. Other effects do not gain a mesh exception merely because solid parallax would be convenient. Do not relabel energy as a physical prop or add an arbitrary particle percentage to claim compliance. Review the chosen carriers at oblique angles for believable depth and readable action.

## Stage 6 — Review and repair with evidence

Review the source, saved file, exported data and runtime candidate at the stages actually available. Include the actual dressed hero because accessories, scale and costume change silhouette and clearance. A neutral proxy is useful for diagnosis but cannot certify every character. In the runtime, inspect entry from approved locomotion, the main action, its cancellation or end, and the return to the expected state. Confirm cleanup of camera, effects, trails, sounds, callbacks and temporary ownership.

Name failures rather than averaging them away. A beautiful shot with obvious skating fails the contact requirement. A stable planted pose with lifeless performance fails the acting requirement. A readable action with a broken camera restore fails integration. A parser pass with no playback is not a visual pass. The reviewer should say precisely which gate failed and what evidence would close it.

Make a narrow repair, retain the before capture and compare under matching conditions. Check the specific changed interval plus directly affected transitions and events. Do not repeatedly rerun unrelated passing checks to create the appearance of rigor. If a repair changes the contact time, support state or root ownership, its neighboring systems are affected and require targeted review. When the same defect recurs, improve the authoring procedure or shared helper rather than embedding another one-off correction.

## Final instruction and output

Deliver the actual files and a concise evidence record. Include reference paths and time ranges, what was visually observed, what was adapted, source and target rig facts, known failure times, support/contact checks, normal-speed playback status, runtime status and remaining limitations. Mark every check passed, failed or not run. Say “ready for the stated reviewed scope” only when its gates have evidence; do not use “perfect,” “AAA” or “zero bugs” as substitutes for those gates.

If tools cannot play video, use dense samples to make bounded observations and leave continuous motion approval pending. If Studio is unavailable, finish authorized offline work and label integration unverified. If the reference is inaccessible, select an accessible equivalent from the vault and state the substitution. These limitations must not trigger fabricated claims or an unrequested change to live gameplay.
