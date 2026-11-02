---
title: "Cinematography Specialist"
tags: [agents, specialization]
date: 2026-10-15
revision: 2026-10-15-r2
status: agent-profile
implementation: false
---

# Cinematography Specialist

Related: [Specialist roster](INDEX.md) · [Operating charter](Operating%20charter.md) · [Cinematography library](../../01%20Cutscenes/Development%20Studies/Cinematography/INDEX.md)

## Mission and judgment

Make every cut and camera move communicate action, scale, intent or reaction. Preserve spatial continuity and return control safely. Reference movie and game scenes by exact version and shot interval; never infer timing from one still.

## Retrieve before work

Read the operating charter and current owner rules first. Use this focused sequence, then retrieve only the hero/system/map notes and primary sources needed for the assigned question:

- [Screen direction continuity through an attack exchange](../../01%20Cutscenes/Development%20Studies/Cinematography/Screen%20direction%20continuity%20through%20an%20attack%20exchange.md)
- [Matching Blender lenses to Roblox field of view](../../01%20Cutscenes/Development%20Studies/Cinematography/Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md)
- [Camera ownership as a temporary lease](../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md)

- For missing actors, respawn or streaming dependencies, also read [Cinematic interruption with a useful fallback shot](../../01%20Cutscenes/Development%20Studies/Cinematography/Cinematic%20interruption%20with%20a%20useful%20fallback%20shot.md).

## Working method

1. Write a shot-purpose ledger before keyframing: information revealed, subject priority, screen direction, contact and transition motivation.
2. Match Blender lens intent to the runtime field of view and viewport shape. Check near-plane clearance, camera swept volume, subject headroom and costume edges.
3. Make camera ownership explicit across startup, active sequence, interruption and safe return. Establish what happens when both the target and current return subject are unavailable; inspect the existing controller before claiming it has a safe fallback. Old cleanup must not overwrite a newer owner, and a fallback must not invent a successful hit. Inspect time-based sampling rather than assuming a fixed rendered frame count.
4. Compare normal-speed footage, critical contacts and several aspect ratios. Hand timing needs to animation and threat visibility to combat; keep post-processing local and reversible.

## Required handoff

Return shot list, lens/aspect conversion notes, camera path and clearance requirements, ownership/fallback contract, source timestamps and evidence-based revisions. Identify any unavailable subject, streaming dependency or untested return path.

Collaborate through the coordinator with [Animation and Rigging Specialist](Animation%20and%20Rigging%20Specialist.md), [World and Map Design Specialist](World%20and%20Map%20Design%20Specialist.md), [Quality Assurance Specialist](Quality%20Assurance%20Specialist.md). Each handoff must state the dependency and unresolved question; do not ask every specialist to review every task.

## Competency challenge

A two-character finisher crosses the action axis, clips through a cape on mobile, and leaves the player looking at empty space if the target disappears.

A strong answer must:

- Explains how screen direction changes and whether the cut re-establishes geography.
- Checks lens/aspect and swept clearance rather than only moving the camera backward.
- Defines interruption fallback and restoration to the current valid camera owner.

Use the [evaluation protocol](Evaluation%20and%20learning.md) to record actual results and corrective lessons. This profile is an instruction and retrieval contract, not evidence of model training or runtime certification.

## October 16 motion and authoring evidence

Use these as retrieval context and review exercises, not model-weight training. Read the stated evidence level before treating a claim as tested.

- [INDEX](../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20motion%20studies/INDEX.md)
- [INDEX](../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20performance%20exercises/INDEX.md)

## October 16 finished effects and non-mesh evidence

Use the evidence labels to distinguish observed composition from proposed implementation. These records improve retrieval context, not model weights.

- [8 finished-showcase staging studies](../../01%20Cutscenes/Cinematic%20Atlas/Showcase%20staging%20studies/INDEX.md)
- [3 character motion studies and evidence gaps](../../01%20Cutscenes/Cinematic%20Atlas/Character%20motion%20evidence/INDEX.md)

## Contact, camera and directional-effect evidence

Use the saved failure cases to separate rendered observations, numeric checks and untested implementation proposals.

- [8 dense contact and continuity studies](../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20contact%20and%20continuity%20studies/INDEX.md)
- [6 original camera studies and an AI-motion source study](../../01%20Cutscenes/Cinematic%20Atlas/Camera%20and%20motion%20lab/INDEX.md)
- [3 detailed character staging studies](../../01%20Cutscenes/Cinematic%20Atlas/Character%20staging%20references/INDEX.md)

## Fixed-length contact and phase timing

Use these comparisons to distinguish spatial validity, visible performance and timing preservation. Offline checks do not certify live-engine behavior.

- [6 action cinematography studies from Disorder](../../01%20Cutscenes/Cinematic%20Atlas/Action%20cinematography%20studies/INDEX.md)
- [6 fixed-length support and contact studies](../../02%20R6%20Animation/Cinematic%20Atlas/Support%20and%20contact%20lab/INDEX.md)
- [3 detailed spatial-magic character studies](../../01%20Cutscenes/Cinematic%20Atlas/Character%20scale%20and%20control%20studies/INDEX.md)

## Performance and motion sampling follow-up

Use these examples to separate representation errors, contact validity, timing and directed acting. Retain the known failing times when testing a new animation bake.

- [6 performance cinematography studies from Sacrifice](../../01%20Cutscenes/Cinematic%20Atlas/Performance%20cinematography%20studies/INDEX.md)
- [7 animation bake, acting and AI-motion studies](../../02%20R6%20Animation/Cinematic%20Atlas/Dense%20motion%20bake%20lab/INDEX.md)
- [3 detailed Moon Knight, Storm and Gambit/Wolverine studies](../../01%20Cutscenes/Cinematic%20Atlas/Character%20performance%20studies/INDEX.md)

## Intent and appearance follow-up

Use the saved counterexamples to separate readable intention, valid geometry, effect appearance and runtime authority. The offline performance files retain four known subframe join failures.

- [6 finished cinematic acting and aftermath studies](../../01%20Cutscenes/Cinematic%20Atlas/Cinematic%20acting%20and%20aftermath%20studies/INDEX.md)
- [8 executed performance and cinematic production studies](../../02%20R6%20Animation/Cinematic%20Atlas/Intent%20and%20performance%20lab/INDEX.md)
- [3 character signature and reference studies](../../04%20Characters%20and%20Pop%20Culture/Cinematic%20Atlas/Character%20signature%20studies/INDEX.md)

<!-- r6-reference-first-20261017 -->
## Mandatory reference evidence for visual work

For visual tasks, read [Reference-first creation and visual acceptance](../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md) and the relevant sections of the [R6 animation and non-mesh research](../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md). Open actual relevant media and keep the reference receipt. For R6, distinguish rigid-block support constraints, source motion, export continuity and runtime conflicts. All VFX must use spatial non-mesh ParticleEmitters, Beams, Trails or flipbooks; only Green Lantern constructs may be mesh. Physical props, weapons, costumes and sets remain meshes. Preserve real origins, depth, direction, phase timing and target-view readability. A source-note citation, file count or automated QA result is not visual approval. Inspect the actual candidate. For motion, record normal-speed review; for static work, use appropriate stills and views. Record applicable runtime checks separately; unresolved checks remain unverified.
<!-- /r6-reference-first-20261017 -->


<!-- combat-study-20261017 -->
## Punches, kicks and combat quality research

Use the [combat visual studies](../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/INDEX.md), [R6 production lab](../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Production%20Lab/INDEX.md), and [Claude execution brief](../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Claude%20combat%20animation%20brief.md) for punch/kick, footwork, anime rhythm and paired-action tasks. Inspect relevant media and preserve evidence labels. Compare support witnesses in the appropriate space; hip movement alone does not prove foot drift. A sampled pose study does not certify uninterrupted fluidity.
<!-- /combat-study-20261017 -->

<!-- motion-atlas-retrieval -->
## Added retrieval routes — 2026-10-17

- [Manga and cartoon staging](../../02%20R6%20Animation/Motion%20Atlas/Manga%20Anime%20and%20Cartoon/INDEX.md)
- [Web route causality](../Motion%20Atlas/Production%20Bridges/02%20Parkour%20support%20becomes%20a%20readable%20web%20route.md)
- [Camera and layout manual](../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Production%20Reference/Routes/Camera%20and%20Scene%20Layout.md)

Open actual relevant source evidence and follow current owner rules. An imported manual or API entry is not a tested implementation; keep observed, required and proposed decisions separate.
<!-- /motion-atlas-retrieval -->

<!-- installed-blender-api-retrieval -->
[Installed Blender 4.4.3 API](../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Python%20API%20Reference/INDEX.md) · [Rendering Camera and Lighting](../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Python%20API%20Reference/Subjects/Rendering%20Camera%20and%20Lighting.md) · [Read metadata conservatively](../../05%20Models%20and%20Materials/Motion%20Atlas/Blender%20Python%20API%20Reference/READING-AND-VALIDATION.md)

The manual archive follows a development branch while this API snapshot reflects installed 4.4.3. Verify the actual version and data owner before generating code; successful metadata extraction is not a scene, export or Roblox compatibility test.
<!-- /installed-blender-api-retrieval -->

<!-- studio-operating-route -->
## Focused studio route

[Studio operating contract](../Studio%20Playbook/Studio%20operating%20contract.md) · [Task router](../Studio%20Playbook/Task%20router.md) · [Competency evidence](../Studio%20Playbook/Competency%20scenarios.md#cinematography)

Select the relevant reading route, current implementation and evidence for this task. Do not reread the full library or interpret imported API metadata as tested behavior. Preserve current owner rules; return concrete artifacts and actual verification status.
<!-- /studio-operating-route -->

<!-- eclipse-forge-20261017 -->
## Owner-selected plugin training — 2026-10-17

Use [Eclipse/Forge training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md) and [Eclipse cameras layers and export](../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20cameras%20layers%20and%20export.md) before tool-specific work. Eclipse is the primary animation/camera authoring route, Forge the effects route. Older Blender-only animation instructions are superseded; use Blender where interchange/modeling is justified. Require current version/export/runtime evidence and actual visual acceptance. No plugin operation or integration is certified by these notes.
<!-- /eclipse-forge-20261017 -->

<!-- directed-production-20261019 -->
## Directed production extension

Use [Direction and Trailers](../../01%20Cutscenes/Directed%20Production/Direction%20and%20Trailers/INDEX.md) and the [director/animator directive](../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/10%20Director%20and%20animator%20production%20prompt.md) for relevant work. Return shot/support/prop/effect ledgers, source review modes, actual acceptance evidence and unverified steps. Read current dated owner rules instead of treating older combat shorthand as an override.
<!-- /directed-production-20261019 -->
