---
title: Helper agents
tags: [workflow, agents]
date: 2026-10-10
---
# Helper agents

Big jobs are split across parallel helper agents. Claude (the orchestrator) is the only one that touches Studio.

## How a job is split
1. Write a shared `BRIEF.md` in the job folder (style, palette, hard rules, map facts, return format). Examples: `Blender/Metro186/BRIEF.md`, `Blender/HoJ187/BRIEF.md`, `Blender/Gotham182/BRIEF.md`.
2. One agent per group, each working only in its own folder (`Metro186/DailyPlanet`, `Facades`, `BuildingsEast`, `Ground`, `Skyline`, `Props`, `FlatArt`...). Cutscenes used lead agents with animator, camera and VFX sub-helpers (`Ult188/<Hero>`, `Cine189/G1`..`G5`).
3. A separate reviewer grades each result against the references (e.g. Prime cinematography 4.5/10, Daily Planet 8/10) and the builder fixes the list.
4. Each agent returns a manifest and an `INSTALL.md` (sometimes `SPEC.md`, `REVIEW.md`, `README.md`).

## Installing their output
- Follow the `INSTALL.md`: back up every script first (`_preNNN`), copy Lua into the named ModuleScripts, import FBX, put meshes in the named folder, add config entries.
- Studio reads the files over the [local file server](../../13%20Tools%20and%20Plugins/Production%20Guides/Local%20file%20servers.md).
- Code falls back to plain parts when meshes are missing, so code can go in before the import.
- Run the [QAUlt188 harness](../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md) after installing a cutscene.

## Gotchas
- Agents can stall waiting on dead sub-helpers; check and restart them.
- Other AI sessions sometimes drive Studio too; don't delete their artifacts and verify your own edits.

Related: [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md), [Testing](../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md), [Workflows](INDEX.md)

<!-- development:specialists -->
## 2026-10-15 — Persistent specialist profiles

Use the [20-category specialist roster](../Agents/INDEX.md) for relevant SMASH work. The [coordinator](../Agents/Lead%20coordinator.md) assigns isolated ownership and integrates; the [reviewer](../Agents/Independent%20reviewer.md) checks concrete evidence. Profiles include focused reading, output contracts and competency challenges. Explicit user authorization for this expansion was obtained. Future dispatch must still follow the active session instructions and scope. [Runtime setup](../Agents/Activation%20and%20runtime.md) distinguishes native Claude definitions from portable Codex briefings.
<!-- /development:specialists -->
