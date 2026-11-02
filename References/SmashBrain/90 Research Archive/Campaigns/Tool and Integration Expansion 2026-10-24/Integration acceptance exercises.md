---
title: "Integration acceptance exercises"
date: 2026-10-24
tags: [tools, integrations, research, production]
---

# Integration acceptance exercises

Related: [Research index](INDEX.md) · [Current audit](Current%20connection%20audit.md) · [Adoption plan](Priority%20and%20adoption%20plan.md)

These are proposed practical tests for selecting tools. They are not completed demonstrations. Each produces evidence that another session can inspect without rereading the whole research catalog.

## A. Reference to animation to playback

Choose a five-to-eight-second R6 action with a planted support foot, a weight shift, a contact beat and recovery. Use a clear reference interval with recorded timestamps. In Eclipse, identify the major poses and root path before adding secondary motion. If Blender participates, declare the direction of transfer and the exact rig mapping; do not invent knees or elbows for rigid R6 limbs.

Export a small witness, import into a disposable destination and capture the same camera view at the same playback speed. Compare planted-foot drift, root displacement, contact frame, orientation, pose silhouettes and end-state restoration. Review continuous playback as well as selected frames. Mark audio review separately. Keep a source-side and destination-side artifact so a bad export cannot be blamed on the original animation without evidence.

The pass condition is preserved intended motion and a usable revision loop. It is not 'the file imported' or 'the animation is smooth.' Smooth motion can still have incorrect weight, sliding feet or muddy contact. See [R6 transfer workflow](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/W2%20R6%20animation%20improvement%20through%20a%20short%20transfer%20witness.md) and [evidence handoff](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/W05%20Animation%20and%20VFX%20evidence%20that%20survives%20handoff.md).

## B. Spatial nonmesh VFX from authored image to gameplay read

Choose a small effect with three distinct phases: anticipation, impact and decay. Author the image sequence or mask, then assemble spatial emitters, beams, trails and attachments in Forge as appropriate. Record effect origin, orientation, phase timing and the space it occupies. Review from the attacker's camera, an opponent's camera and an oblique side view.

The same effect must survive low graphics settings, interruption, rapid repeated use and cleanup. Measure visible lifetime and whether the effect hides the target or the next legal action. Keep effect scale and hit timing separate from cosmetic brightness. A beautiful still that becomes an unreadable cloud in combat fails this pilot.

Compare any new paint or material tool on this one effect before installing several alternatives. The core question is whether it improves authored control and iteration speed without changing the approved design. See [nonmesh authoring workflow](../../../13%20Tools%20and%20Plugins/Tool%20Research/Art%20Animation%20and%20Media/W3%20Non-mesh%20VFX%20authoring%20from%20silhouette%20to%20spatial%20behavior.md).

## C. Profiling without changing the workload

Define a repeatable encounter, camera route, player count, graphics setting, device, warm-up and capture duration. Record both the original game build and the effect/quality configuration. Use Studio's available profiling interfaces only in the proper execution context. A method appearing in a service does not mean a runtime query is meaningful in Edit mode.

Inspect CPU, GPU and lifecycle evidence before choosing a fix. Distinguish waiting from active work and avoid summing nested or concurrent scopes as though they were frame duration. Compare repeated captures of the same scenario. Retain poor frames and report first-use stalls separately from steady-state behavior.

The existing performance-review utility accepts prepared frame-duration samples; it is not a parser for every profiler format. Any adapter must preserve units, missing-data labels and sample scope. A faster run with fewer effects or a different camera is a changed workload, not proof of equal-quality optimization. See [frame-time workflow](../../../10%20Optimization%20and%20QA/Tool%20Research/Roblox%20Engineering%20and%20Optimization/Workflows/W02%20Frame-time%20investigation%20across%20combat%20horror%20FPS%20and%20realistic%20scenes.md).

## D. Documentation retrieval under adversarially similar names

Prepare ten questions whose answers depend on version, publisher or engine identity. Include Blender4.4 versus current APIs, a creator-owned Roblox source versus a community mirror, and a method available only under plugin permissions. Test ordinary official search, local notes and a new documentation connector on the same questions.

Record whether each result directly supports the answer, whether its code matches its description and whether the agent notices uncertainty. An HTTP200 response is only an access success. Require the correct source/version before implementation. Do not score an answer as correct because it is fluent or has a citation attached.

## E. Public-source intake with fidelity and limits

Collect a bounded set containing tables, code, images and version warnings. Verify extraction against the rendered source for a sample. Keep canonical URLs, retrieval dates, licenses, hashes and failed pages. Do not create a note for every navigation link. A revised source should produce a revision record rather than a duplicate pretending to be new knowledge.

Use an explicit request/page cap and stop on a quota limit or access denial. The pilot should report useful notes per reviewed source, cleanup effort and extraction failures. The number of scraped pages alone does not establish useful research. See [Firecrawl assessment](../../../13%20Tools%20and%20Plugins/Tool%20Research/Connections%20and%20Knowledge/C02%20-%20Firecrawl%20structured%20research%20intake.md).

## F. Native QA versus browser QA

Use browser automation for an actual web interface, such as a support dashboard or landing page. Use native Studio testing for Roblox controls, camera, physics, replication, animation and rendered GUI. A Figma design and a browser mockup can inform native UI work but cannot certify it.

For multiplayer QA, use a disposable test environment and include late messages, repeated inputs, respawn, cancellation and a participant leaving. Confirm that test startup and shutdown do not overwrite the working place or leave an unwanted process. For a web interface, check keyboard navigation, visible focus, zoom, error states and representative screen sizes. Report the surface actually tested. See [native combat QA](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/W01%20Native%20combat%20QA%20from%20contract%20to%20player%20evidence.md) and [web handoff gates](../../../10%20Optimization%20and%20QA/Tool%20Research/Production%20Testing%20and%20Services/W02%20Web%20design%20handoff%20with%20behavior%20and%20accessibility%20gates.md).
