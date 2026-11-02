---
title: "Installed capability and evidence boundaries"
tags: [studio-practice, animation, blender, evaluation]
date: 2026-10-24
status: applied-research-and-bounded-tests
---

# Installed capability and evidence boundaries

Related: [Track index](INDEX.md) · [Toolkit](../../../../Blender/SmashProductionToolkit/README.md) · [Artifact identity](../../../10%20Optimization%20and%20QA/Studio%20Practice/Engineering%20and%20Reliability/10%20Blender%20artifact%20identity%20and%20review%20gates.md)

The owner asked for Blender capability in addition to broad studio research, not as a replacement for engineering, player experience, art, VFX, audio or animation direction. This installation therefore adds a practical local workflow without modifying a character, map or live script. It improves what Claude can retrieve and execute. It does not change the model's weights or prove expert performance on a future task.

## What was actually installed

The official fSpy 1.0.3 Windows portable distribution was installed under the user's local Programs/SmashTools directory. Its official 1.0.3 Blender importer was installed into Blender 4.4's add-on folder and enabled. Existing enabled add-ons were preserved. The old user preferences were copied into the research output directory before the change. Release URLs and SHA-256 hashes are in the toolkit's installation record. No paid generator, extra MCP server, asset library or additional Python dependency was needed.

The source basis is [fSpy's own site](https://fspy.io/) and its [official importer repository](https://github.com/perarnia/fSpy-Blender). The tool solves camera parameters from a suitable image setup; it does not reconstruct the object. That distinction matters because a camera fit can make a rough volume align from one angle while leaving its depth entirely wrong. Installation is useful only when the modeling workflow preserves that uncertainty.

A synthetic project with a known camera was imported using the official operator in Blender 4.4.3. The operator finished; location was (1, 2, 3), the horizontal camera angle was approximately pi/2, the output resolution was 64 by 64 and a background image slot existed. This proves that narrow importer path with a deliberately supplied camera. Interactive calibration of a real photograph was not tested. A correct synthetic import is not evidence that a future artist chose valid vanishing lines.

## Tools that execute locally

The new toolkit evaluates explicit mesh and motion witnesses, captures named camera views, compares deliberate masks/landmarks and runs a regression lab. These are executable Python files, not a collection of aspirational instructions. The scripts use existing Blender, NumPy and Pillow installations. A source file is opened in a disposable background process; the capture tool refuses a live UI process. No changed source scene is saved by the evidence tools.

Claude's existing Blender MCP configuration was present. Blender itself was closed during the live connection check, so that connection was unavailable. Background Blender ran successfully. These are different facts: do not call the MCP broken because the app is closed, and do not claim the MCP is live because a separate background process worked.

Two project-local Claude Code skills now route modeling and animation work to these tools and focused procedures. They live in the RobloxGames project's `.claude/skills` directory. [Anthropic's skills documentation](https://code.claude.com/docs/en/skills) describes project skills and on-demand bodies. A running session's loaded state was not inspected. Cloud/Cowork loading differs from local Claude Code; files on disk alone do not prove every Claude interface sees them.

## How to accept the upgrade

For the next actual model request, require a saved candidate, a reference packet, an unchanged comparison camera and a reviewed multi-view result. For the next animation request, require a short complete take and a diagnosed failure interval. If the new tools are never called, or their outputs are not opened, more instruction text has not improved the process. Evaluate actual artifacts, not the size of the vault.

Retain a short installation/evidence receipt with the task. Reinstalling the same tools or adding overlapping plug-ins is not the default response to weak art. First determine whether the failure is missing reference inspection, poor shape decisions, faulty coordinate spaces, broken export or an unavailable capability. Only add software when that missing capability is identified.
