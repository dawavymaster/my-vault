---
title: "Specialist review record"
tags: [agents, evidence]
date: 2026-10-15
status: written-review-complete
implementation: false
---

# Specialist review record

Related: [INDEX](INDEX.md) · [Evaluation and learning](Evaluation%20and%20learning.md) · [Expansion report](../Knowledge/Development/Expansion%20report.md)

## What was actually reviewed

Twenty category profiles were read by three helper reviewers, with their focused primers and project rules. Each reviewer wrote a concrete answer to each assigned competency challenge and mapped its answer to the common rubric and role-specific expectations. The parent subsequently read all twenty answers, checked their reasoning and evidence boundaries, and accepted them as useful written exercises. There were 180 criterion-to-evidence mappings; these are helper self-assessments reviewed by the parent, not independent benchmark scores. Exact quoted evidence was checked against each response.

The reviews found no blocking contradiction in the written answers. They did identify retrieval and acceptance gaps. All twenty profiles were revised to `2026-10-15-r2`, with before/after hashes and reversible backups outside the vault. The parent inspected representative changed sections and verified every final profile hash against the correction records. No live code, imported model, actual service, device, audio mix or gameplay test was part of these exercises. Claude discovery and invocation remain untested. The two oversight roles are prepared definitions, not two additional completed competency exercises.

## Corrections that matter

- Engineering: last-mutation generation checks and repeatable cleanup; bounded replication recovery; pure retry callbacks; bounded server-approved movement exemptions; delayed outcomes owned by the original actor; pool exhaustion; structured QA evidence.
- Art and audio: movement-version checks; equivalent threat visibility across viewpoints; camera subject-disappearance fallback; direct UV/texel/collision reading; complete-world owner rules; ducking that respects the current user volume.
- Product and operations: scope and population evidence; approved punch slowdown distinguished from control denial; focus restoration; individual reward-outcome disclosure; learning transfer; migration compatibility; published telemetry validation.

These are improvements to instructions, not evidence that a model was permanently trained. An actual task still needs current source inspection, explicit scope, concrete outputs and the checks relevant to its risk.

## Detailed source and correction records

- [Engineering responses and criterion evidence](Records/engineering-agent-review.json) · [applied corrections and hashes](Records/engineering-agent-corrections.json)
- [Art responses and criterion evidence](Records/art-agent-review.json) · [applied corrections and hashes](Records/art-agent-corrections.json)
- [Product responses and criterion evidence](Records/product-agent-review.json) · [applied corrections and hashes](Records/product-agent-corrections.json)

## Recorded challenge responses

The following are the actual reviewed exercise answers. Their proposed tests remain not run. Revised profiles add stronger checks where the first review exposed a gap; the initial answers are retained without retroactively claiming that every new criterion was tested.

### Luau Architecture Specialist

[Current revised profile](Luau%20Architecture%20Specialist.md)

The supplied scenario suggests stale completion, not evidence that the entire combat framework needs replacing. I read the contract, cancellation and movement-lease primers; current implementation remains uninspected. In authorized implementation, trace the ability's acquisition, yield and completion paths and capture the specific actor generation plus lease identity. Immediately before any movement mutation, require the captured actor to remain current and the callback to own that lease. An old callback may release its own resources, never another action's lease or the new character's settings.

Deliver a callback trace, proposed narrow patch and invariant table: respawned actors remain unchanged, newer owners retain control, cleanup is repeatable, and approved locomotion survives. Preserve Theme089/Inked Steel and allow no non-G stun or knockdown. Reproduce by delaying completion across respawn and across a newer action, then repeat cleanup and interrupt during a yield. Compare movement, rotation and constraints against the approved baseline. These are proposed checks; no source patch or runtime test was executed.

### Multiplayer Networking Specialist

[Current revised profile](Multiplayer%20Networking%20Specialist.md)

I read the intent, prediction and snapshot primers; the current payloads and replication mode still require inspection. Treat local contact as provisional presentation. Only accepted server outcomes may change damage, rewards or opponent control. Tag each action with actor generation and action identity; reconcile confirmation once, and discard a confirmation for a retired generation instead of looking up the newly spawned character by name.

On rejection, cancel provisional contact feedback and restore the approved local presentation state without replaying damage or changing locomotion. For late observers, send a public active-beam record with current phase, endpoints, authoritative expiry, generation and revision. Apply updates after the snapshot boundary and ignore already represented revisions; never replay the obsolete startup burst. Missing endpoints require bounded recovery or expiry, not an endless wait.

Return a payload contract and attacker/defender/observer timeline. Proposed checks cover delayed confirmation, duplicate acceptance, snapshot/update reordering and respawn. Preserve UI and G-only control effects. No multiplayer test or current-code verification ran in this exercise.

### Data and Services Specialist

[Current revised profile](Data%20and%20Services%20Specialist.md)

I read the failed-load, idempotency and session-fencing primers; no live profile or storage implementation was inspected. A timeout produces an unavailable, non-writable profile state, not a successful empty account. Display loading or unavailable Credits within the approved UI; a visual fallback must never enter autosave, leave-save or shutdown persistence. Recovery must load authoritative state before enabling consequential operations.

Bind each purchase to a stable operation identifier. Where one authoritative key permits it, commit the debit, entitlement and recorded outcome together; a retry returns that outcome without another grant. Keep reveal completion and external side effects outside retryable transformation logic. If multiple keys are involved, document reconciliation instead of claiming atomicity. Check session ownership before every commit and prevent stale cleanup from releasing a successor's lease.

Deliver lifecycle, transaction and retry tables. Proposed fixtures cover timeout, response loss after commit, repeated fulfillment and ownership takeover. Preserve current economy rules and UI. No service tests ran; durable recovery and current receipt semantics remain implementation dependencies.

### Security and Abuse Specialist

[Current revised profile](Security%20and%20Abuse%20Specialist.md)

I read the trust-map, finite-number and authored-motion primers; this is a proposed review, not a confirmed vulnerability report. Reject malformed structure, NaN and infinities before arithmetic. Do not accept client damage even when finite: derive approved damage and control permission from server-owned move data. Bound request cost, then establish actor generation, action eligibility, cooldown and plausible target context before expensive geometry work. Reject unknown or unauthorized fields through the defined schema.

For the teleport alert, correlate the displacement with the server-accepted cinematic, its actor generation, destination bounds and valid time window. A client request alone must not create an unrestricted exemption. Preserve approved locomotion; investigate stalls and delayed samples before treating a single anomaly as cheating. Do not automatically punish an ambiguous signal or introduce non-G control denial.

Return the trust map, validation order and paired legitimate/invalid cases, including expired cinematic context. Record rejection reasons without exposing sensitive state. No payload injection, enforcement change or runtime verification was performed.

### NPC AI Specialist

[Current revised profile](NPC%20AI%20Specialist.md)

I read the perception, combat-adapter and regression-matrix primers; historical timings are not evidence of current bot behavior. Record visible observations with time and source, retain a bounded last-known location, and stop refreshing it from a hidden target's live transform. Verify that sight queries include actual cover. Investigate hesitation with decision timestamps and rejection reasons: distinguish a scheduler that did not run, an invalid route, target commitment and a move rejected by native combat policy.

When a human replaces a bot slot, retire the old actor generation and cancel its navigation, perception and pending combat work. Create an independent human identity; do not transfer target, score or reward receipts. Attribute delayed outcomes to their original actor and apply existing reward eligibility, never the slot's new occupant.

Return a perception trace, adapter contract and replacement matrix. Proposed cases include wall crossings, open-space engagement and delayed callbacks during human arrival. Preserve locomotion and G-only control effects. No bot observation or runtime scenario was executed.

### Performance Engineering Specialist

[Current revised profile](Performance%20Engineering%20Specialist.md)

I read the frame-pacing, memory-plateau and thermal-baseline primers; high average FPS does not establish acceptable first-use behavior. Reproduce the same ultimate on a specified phone with recorded graphics, cache and charging conditions. Compare first use against repeated use, align the freeze with frame traces, and separate asset availability from creation, script, rendering and cleanup costs. Treat a nearby profiler label as a hypothesis until controlled variation changes the symptom.

Inspect the pool's capacity, active/idle counts, retained callbacks and references after each identical round. Settled growth across cycles suggests an ownership or bound problem; memory remaining allocated alone does not prove a leak. Propose a bounded reuse policy with safe eviction only for unowned resources, then compare cold, warm and sustained-session results.

Deliver before/after capture instructions, a pool lifecycle table and acceptance checks for threat silhouette, timing and cleanup. Preserve approved movement and UI. No device measurements or optimization passes were executed; numerical budgets need representative hardware evidence.

### Quality Assurance Specialist

[Current revised profile](Quality%20Assurance%20Specialist.md)

I read the risk-selection, behavior-oracle and evidence-label primers. Clean static analysis and one reported solo match cannot support zero bugs. Obtain the exact revision and original results first; label those checks as reported until their artifacts are examined. Use current approved rules to define independent outcomes rather than copying implementation flags.

Prioritize purchase integrity: failed load, duplicate receipt or operation, response loss after commitment and reconnect must not overwrite data or grant twice. Exercise camera interruption through death, respawn, round transition and overlapping actions; the prior owner must not release a newer camera lease. Use multiple clients to inspect local versus observer behavior and whether old callbacks affect the new character. Preserve approved UI and locomotion, and check actual movement/input denial for non-G attacks.

Deliver a risk matrix with expected/actual results, environment, revision and evidence links. In this exercise every runtime scenario is not run. A repaired failure remains unresolved until that scenario is repeated; report remaining service and device gaps explicitly.

### Animation and Rigging Specialist

[Current revised profile](Animation%20and%20Rigging%20Specialist.md)

The profile and primers suggest conversion or ownership hypotheses; I have not viewed the source, bake or imported playback. Preserve approved locomotion and decline a replacement walk as this diagnosis's first intervention. Record the rig, scale, axes, frame rate, rest pose and which runtime system supplies travel. A stable world-space foot in Blender can slide if exported root motion is also added to controller travel, or if baking changes the contact target's space.

Prepare a copied witness action with one planted interval, ground markers and an asymmetric orientation marker. Record root displacement and heel, toe and pelvis positions at identical timestamps in the constrained source, controls-disabled bake and imported copy. Compare each stage separately before retiming: a bake mismatch implicates evaluated constraints; an import-only mismatch directs inspection toward conversion or runtime composition.

Return the contact ledger, stage comparison table and smallest proposed correction. Retain originals for recovery and retest cancellation/blend entry in the copy if authorized. No playback or runtime check has been performed.

### VFX Production Specialist

[Current revised profile](VFX%20Production%20Specialist.md)

These are profile-guided proposals; I have not inspected the dome or current trail code. Separate the dome's readable danger boundary and active-phase cue from decorative smoke. Preserve the actual reach and timing while proposing reduced interior density, fewer overlapping transparent layers, or a view-sensitive presentation of ornamental smoke. Do not remove the threat cue on low quality or freeze opponents to make the effect readable; stun and knockdown remain G-only.

The teleport streak suggests retained attachment history, not merely excessive brightness. Give relocation and reuse an explicit sequence: stop collecting segments, clear old history at the discontinuity, establish valid new attachment transforms, then resume when the new effect owns emission. Cancel stale callbacks so an earlier cast cannot restart a recycled trail. Preserve continuous history for an ordinary dash when intended.

Return a layer ledger, reset contract and comparison plan for inside/outside, attacker/target/observer, overlapping casts and repeated teleport/respawn. Measure representative frame cost before choosing sprites or meshes; neither is universally cheaper. No visual or performance test has run.

### Cinematography Specialist

[Current revised profile](Cinematography%20Specialist.md)

I have read the continuity, lens and camera-lease primers; no finisher footage or live controller was inspected. Draw the actors and current action axis for each cut, with screen positions and movement arrows. Crossing is acceptable if a visible camera transition or a brief re-establishing shot explains the new geography; otherwise change the cut or staging without lengthening the action with dead holds.

For cape clipping, compare sensor fit, FOV axis and viewport aspect using fixed framing landmarks. Sweep the camera and its near-plane clearance through the animated cape envelope across supported mobile shapes; moving backward alone can change perspective while leaving later intersections unresolved.

Treat target disappearance as cancellation of the shot dependency. Release only this sequence's ownership token; an older cleanup must not overwrite a newer owner. Return through the existing controller to the current valid subject, using its safe respawn fallback if no subject exists. Preserve normal camera behavior and UI. Deliver a shot ledger, clearance matrix and interruption checklist. These are proposed tests, not runtime passes.

### Modeling and Materials Specialist

[Current revised profile](Modeling%20and%20Materials%20Specialist.md)

The primers supply diagnostic distinctions, not an inspection result; no helmet, texture or doorway was opened. Compare the helmet silhouette first: visible polygon corners need geometry evaluation, while a smooth outline with patchy highlights suggests normals or smoothing boundaries. In a copied witness export, isolate applied transforms, face orientation, custom normals and controlled triangulation one variable at a time. Compare identical lighting and view before blaming the importer.

Inspect the emblem at real gameplay distance. Record its occupied texture area, UV island scale, seam placement and padding; review downsampled appearance for bleed before increasing the whole texture. A better allocation or simpler mark may retain identity more efficiently, subject to the approved design.

Visual clearance does not certify collision. Compare the doorway's imported dimensions and collision representation against tall heroes and diagonal movement; propose a proxy that preserves the opening without changing approved locomotion. Return annotated evidence requirements, a dimensions/material contract and separate shading, texture and collision findings. Keep originals for reversal. All comparisons remain unrun.

### World and Map Design Specialist

[Current revised profile](World%20and%20Map%20Design%20Specialist.md)

I have read the route, clearance and horizon primers; current geometry and movement values remain uninspected. Start at player height and map the decision points where exits should become visible. Give each route a distinct landmark, visible destination and readable tradeoff, then propose clearing ornamental clutter that competes with those cues. Confirm the diagnosis through an unprompted navigation task rather than assuming more signs solve it.

Measure the supported tall rig's moving envelope, not its idle height alone. Include turns, diagonal approaches, approved dashes and camera clearance at the passage. Compare visible geometry with collision and test ordinary and large heroes; propose geometry corrections without changing approved speeds or locomotion.

Survey the perimeter from ground, high jumps and cinematic viewpoints. Plan near boundary, middle context and distant silhouettes that remain present from those views. Fog cannot substitute for missing world content, and I would not enable streaming or shrink completeness requirements silently. Return a route/landmark diagram, clearance sheet and viewpoint matrix with recovery options. All traversal, visibility and performance checks remain proposed.

### Audio Design Specialist

[Current revised profile](Audio%20Design%20Specialist.md)

The routing and lifecycle primers explain plausible causes; I have not inspected or listened to the live mix. Trace each hit's event identifier through local prediction, server confirmation and both legacy/modular playback paths. Give accepted contact one playback owner per intended listener; a predicted swing and confirmed impact are different cues. Do not conceal duplication by lowering gain.

Bind the beam hum to the active ability generation and character lifetime. End it on completion, cancellation, death, respawn and match exit; invalidate delayed startup callbacks before disposing its sources and connections. Keep intentional release tails separately owned, and make repeated cleanup harmless.

Treat player music volume, including zero, as the persistent baseline. Dialogue ducking contributes a temporary owned gain request; releasing one request recomputes the mix from the current baseline and remaining requests, never a captured pre-dialogue volume. Preserve approved UI. Return cue ownership and mix-state tables plus repeated-respawn, overlapping-dialogue and mute-during-duck cases. Future listening must include crowded fights on headphones and small speakers at recorded volume. Nothing has been tested or heard here.

### Game Design Specialist

[Current revised profile](Game%20Design%20Specialist.md)

I would defer the three-mode launch until we distinguish shortage of opponents from dissatisfaction with the current fight loop. The supplied primers identify queue fragmentation as a risk, but do not establish current population or retention causality. First inspect the present ready, vote and admission journey, including where mixed-skill friends are separated. Preserve approved combat, locomotion and UI.

Prepare one player-contract brief and a scenario matrix covering a lone arrival, a late friend, uneven groups and departures during voting. Prototype the smallest compatible shared-entry improvement in an isolated, authorized test; do not create three public queues or silently substitute bots for promised human opponents. Compare time to an understandable encounter, party continuity and subsequent participation against a defined baseline. Reject the proposal if queue waits worsen or friends still separate; treat a short observation window as inconclusive for retention. Provide the decision criteria and recovery to the original entry flow. This is a proposed study; no player observation or runtime validation was performed.

### Combat Design Specialist

[Current revised profile](Combat%20Design%20Specialist.md)

Anchoring the opponent is non-G control denial even without a Stunned flag. The proposed correction is to remove that restriction from the regular-attack path after inspecting current code and shared helpers; the historical notes cannot establish which paths presently apply it. Preserve approved locomotion and inspect the owner's specific short-tail punch slowdown separately.

Create an attacker, defender and server timeline distinguishing activation, predicted swing, accepted contact, damage and recovery. Keep immediate swing motion or a neutral trail as the attempt cue; show damage numbers and a distinct hit confirmation only for the authoritative accepted outcome. Improve impact through a brief visual accent and sound timing, without replacing anchoring with input suppression or forced facing.

The review packet should include the control-denial audit and paired-view cases for misses, invulnerability, duplicate confirmations, simultaneous attackers, death and round end. Require cleanup to restore presentation ownership without overwriting newer state. These are proposed checks, not passes: no code was changed and no runtime interaction was observed.

### UI and Accessibility Specialist

[Current revised profile](UI%20and%20Accessibility%20Specialist.md)

The defects are three separate contracts: text layout, transaction state and navigation continuity. Inspect the current component and its approved Theme089/Inked Steel values before proposing a change; the research is not proof that the live shop uses the documented state model. Preserve the baseline chrome and typography, allowing deliberate wrapping or controlled layout growth instead of hiding price or restriction text.

Specify available, pending, confirmed-owned, unavailable and unresolved states. While a grant is pending, block repeat purchase activation and show truthful progress; a timeout remains uncertain until the authoritative state is reconciled. Closing the panel must not cancel a committed grant.

Record the invoking control on panel entry. On close restore focus there if still valid, otherwise select a documented visible fallback without triggering an action. Deliver a component state sheet and focus map. Proposed checks cover long translations, empty or refreshed lists, controller-to-touch switching, delayed grants and reopening. No device testing, Figma changes or compliance certification occurred.

### Economy and Progression Specialist

[Current revised profile](Economy%20and%20Progression%20Specialist.md)

The earned-Credits label does not resolve the shared paid-currency route. The local research identifies a policy applicability risk; before any implementation, recheck current official paid-random-item guidance and PolicyService behavior, then inspect every purchase, stored-pack and direct-request entry point. This exercise does not certify present compliance.

Build an eligibility matrix covering allowed, restricted and lookup-failed users. Propose withholding the paid-random action while eligibility is unresolved, clearly labeling that fallback as a design choice. Derive all individual final outcomes and applicable numerical odds from the actual generator, including ownership and duplicate compensation; historical rarity percentages are insufficient.

Separate durable entitlement from its reveal. A committed result must survive closing or disconnecting, while a stable operation identity prevents a retry granting twice. Reconcile debit, pack consumption, ownership and compensation against the same recorded outcome, escalating ambiguous persistence to the data specialist. Deliver the route matrix, outcome table and interruption ledger. No live data, policy lookup, purchase or retry test was executed; preserve existing owned content and approved reveal styling.

### Player Onboarding Specialist

[Current revised profile](Player%20Onboarding%20Specialist.md)

Clicking three buttons demonstrates input completion, not understanding. Replace the proposed success condition with an observable task: recognize readiness, enter through the approved automatic round flow, attempt a regular attack, and distinguish a confirmed hit from a miss. A later transfer task should ask the player to choose an action without the original prompt. These are learning proposals; the current flow still needs inspection.

Remove the suggestion to spawn training dummies everywhere. Use an existing permitted context or propose a separate training interaction for review; do not restore removed test spawning. Teach that only G may stun or knock down, preserving approved locomotion and UI.

Offer skip, optional contextual help and return-to-help from an allowed lobby context. Store shown instruction, demonstrated action and granted reward separately so rejoining neither repeats grants nor traps controls. Returning players and friends should reach the normal entry path together. Deliver lesson objectives, hint conditions and an interruption matrix. No tutorial implementation or learning test was performed.

### Production and Release Specialist

[Current revised profile](Production%20and%20Release%20Specialist.md)

Do not restore the old place as an assumed complete rollback. The scenario establishes two independent incompatibilities: migrated records and an externally changed package. The local primers support a layered recovery plan, but current revision, package and schema state require inspection before action.

Prepare a manifest of code revision, reader/writer schema, configuration, package and asset versions. Preserve evidence and committed player entitlements. Compare a compatibility adapter or forward repair against a reversible restoration plan; do not overwrite new records with old snapshots simply to make old code load. Identify whether older running servers can still write during recovery.

Rehearse candidate recovery against isolated old, new and partially migrated fixtures, including repeated migration and reward reconciliation. Verify the exact package version and configuration combination being tested. The owner controls saving, publishing and live data changes under project rules. Deliver the candidate, dependency table, containment trigger, reopening criteria and unresolved risks for review. No recovery, publication or fixture test was executed.

### Analytics and Live Operations Specialist

[Current revised profile](Analytics%20and%20Live%20Operations%20Specialist.md)

The retention increase is an observed association, not evidence that the UI caused it: advertising may have changed acquisition mix while cohorts matured differently. The primers establish a measurement method, not verified events or a current experiment. Record release and campaign exposure, compare mature cohorts by acquisition and relevant device segments, and specify a hypothesis and guardrails before another comparison.

Rename button activity as purchase intent. Count purchase completion from authoritative accepted state with a defined unit and operation identity; separate delivered entitlement if that is a different boundary. Repeated clicks, rejection and retry must not fabricate extra purchases, and lost telemetry must not undo a legitimate grant.

Deliver an event dictionary and expected sequence for one success, rejection, retry and cancellation. In an owner-authorized supported published environment, reconcile server emission with received events before interpreting delayed charts; a Studio schema check is insufficient. Keep approved UI unchanged during investigation. These are planned checks; no published telemetry, cohort analysis or causal experiment was executed.

