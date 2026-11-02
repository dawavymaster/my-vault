---
title: "Claude handoff for tool use"
date: 2026-10-24
tags: [tools, integrations, research, production]
---

# Claude handoff for tool use

Related: [Research index](INDEX.md) · [Current audit](Current%20connection%20audit.md) · [Adoption plan](Priority%20and%20adoption%20plan.md)

Use this note as task-specific guidance when selecting or connecting development tools. It is a retrieval and execution policy for this project, not a claim of model-weight training.

1. Read the current project rules and the relevant production note. Search this catalog for the missing operation, not for the largest possible number of tools.
2. Inspect current code or the current visual artifact before applying historical research. Preserve approved behavior and identify which application owns the editable source.
3. Distinguish installed, configured, exposed, reachable, tested and production-verified. If a status response contains an error, report the operation as failed even if its outer wrapper says otherwise.
4. Prefer an existing working connector or local utility. Do not reinstall Rojo, Selene, StyLua, Figma or a Claude plugin solely because another client lists it differently.
5. Check the installed client/application version against the exact feature needed. Pin a reproducible release for a selected pipeline; do not assume 'latest' equals compatible.
6. Retrieve a small set of references and actually examine the material relevant to the task. Discovery, download, sampled visual review, continuous playback, audio review and tested implementation are separate evidence levels.
7. Run the smallest meaningful acceptance exercise. Use a disposable artifact for an integration test; do not use the production game as an installation demonstration.
8. Save editable sources, destination evidence and remaining limitations. A tool that produces a file but fails the intended visual or gameplay check has not completed the task.

## Task routing examples

For twitchy R6 animation, begin with the rig, root motion, support phase, animation ownership and reference timing. Use the Eclipse/Blender witness workflow only if transfer is involved. Do not add generic smoothing, a new rigging suite or more particles to conceal a motion defect.

For VFX quality, identify the effect's visual grammar, timing and occupied space. Use Forge plus a deliberate image-authoring lane. Check spatial orientation, attacker/opponent readability, cleanup and low-quality settings. Nonmesh does not mean flat screen graphics, and adding mesh geometry is not a default answer to every effect.

For optimization, use native evidence to establish the bottleneck and capture conditions. Separate frame pacing, memory growth, network behavior and rendering. Keep the workload comparable and record failed quality checks. A claimed speedup without matching conditions is an unverified observation.

For lower agent usage, retrieve focused notes and use deterministic local checks where they fit. Do not save tokens by skipping the evidence that determines correctness. Reuse a verified source/version result within a task, and revisit it when the dependency changes. New servers have maintenance and routing costs even when their wrapper is free.

## Connection limitations from this audit

Studio is reachable; its inspected analysis/profiling/testing members are visible, but runtime use was not tested. Blender's current status probe failed. Claude's installed build is2.1.283, so newer documented configuration features need a compatibility check. The Obsidian MCP remains the wrong route for SmashBrain. Use the current [connection audit](Current%20connection%20audit.md) and refresh only the facts required for the next task.

Read [skill packaging](../../../13%20Tools%20and%20Plugins/Tool%20Research/Connections%20and%20Knowledge/C06%20-%20Agent%20Skills%20packaging%20and%20existing%20Claude%20plugins.md) for avoiding duplicate instruction frameworks, and [acceptance exercises](Integration%20acceptance%20exercises.md) before adopting a new tool. No account setup, publishing, paid generation or player telemetry is implied by merely reading a candidate dossier.
