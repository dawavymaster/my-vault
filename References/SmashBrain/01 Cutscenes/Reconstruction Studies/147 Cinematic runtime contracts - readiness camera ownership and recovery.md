---
title: 147 Cinematic runtime contracts - readiness camera ownership and recovery
date: 2026-10-26
tags: [cutscenes, engineering, streaming, camera, testing, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 147 Cinematic runtime contracts - readiness camera ownership and recovery

## Why this accompanies visual research

A rendered cutscene can look polished while its in-game version starts without the set, loses the subject or leaves the player unable to move. This note is an original engineering acceptance plan, informed by the newly inspected film compositions and current Roblox documentation. No live game was changed and no runtime test was performed in session034. Existing implementation must be inspected before adopting any architecture described here.

The [official streaming guide](https://create.roblox.com/docs/workspace/streaming) explains that Workspace content can load and unload dynamically. It also notes that local property changes can be lost after stream-out and return. The [official Camera source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Camera.yaml) states that each client has its own camera, and that Scriptable camera use requires the controller to maintain Focus; Focus affects graphical prioritization rather than camera orientation. These are API facts, not proof that a particular SMASH controller follows them.

## Readiness is a condition, not an arbitrary delay

List the minimum objects the first shot requires: performer, target, critical prop, stage anchor and the surfaces needed to understand the composition. Distinguish required items from decorative background. A fixed wait can expire before essential content arrives or waste time after it is ready. Build a bounded readiness check around the actual dependencies, with a fallback when they cannot be obtained.

Do not solve every streaming problem by making an entire cinematic map persistent. That can defeat the memory benefit the streaming design was meant to provide. Evaluate the smallest necessary group and its lifetime. If a remote stage is used, test scene preparation under latency and memory pressure. A local render with all assets loaded is not an equivalent test.

## One owner for each controlled property

Create an ownership table before implementation. Identify who writes the camera transform, field of view, Focus, actor root and animation tracks during the cinematic. Also identify the normal gameplay owner. Conflicting writers can produce jitter that an animator cannot repair with better keys. The ownership transition should be explicit at entry, interruption and exit.

Use a generation or session identity so callbacks from an earlier cinematic cannot change the new one. This is a proposed design pattern, not a statement that the current game lacks it. Inspect current code first. If the game already provides a camera lease or action controller, integrate with that contract rather than adding another independent manager.

Keep gameplay authority separate from visual presentation. A local camera cut must not decide whether an attack hit. A cinematic receiver pose must not silently grant a new stun duration. Preserve the current dated combat exceptions, approved movement, flying behavior and UI decisions. A dramatic reference is not authorization to change balance or replace controllers.

## Recovery must survive interruption

Capture the required prior state at the correct scope. On completion or cancellation, restore the currently valid gameplay subject, camera behavior and input state. The original Humanoid may no longer exist after a respawn, so blindly restoring a stale reference is insufficient. Restoration must account for character replacement and any newer action that now owns the same resource.

Test skip during preparation, contact, reveal and aftermath. Test death, target removal, camera replacement, loss of a critical stage object, rapid replay and two overlapping requests. The expected result is not merely “no error.” State what the player can do, what remains visible, and which temporary objects must be gone. Record surviving connections or stale visual effects as failures even when the scene looks normal afterward.

## Performance and evidence

Use a matched comparison with the same camera path and scene state. Report device, resolution, quality setting, active actor count and effect concurrency. Compare frame times and memory behavior across repeated runs, including the first run when loading cost may differ. An average FPS alone can hide the single bad frame that ruins an impact or camera transition.

Separate an artistic acceptance from a technical acceptance. The former checks staging, contact and emotional rhythm; the latter checks state ownership, cleanup, readiness and measured cost. Both matter. A technically stable but unreadable scene is unfinished, and a beautiful scene that traps the player is unfinished.

For efficient Claude execution, retrieve the existing controller notes and the relevant current scripts, then propose the smallest isolated test scene. Do not reread the whole vault or paste historical code into the live project. [145 Eclipse review passes - diagnose timing before adding keys](145%20Eclipse%20review%20passes%20-%20diagnose%20timing%20before%20adding%20keys.md) addresses animation diagnosis, [146 Nonmesh cinematic VFX - luminous shapes without losing the actor](146%20Nonmesh%20cinematic%20VFX%20-%20luminous%20shapes%20without%20losing%20the%20actor.md) effect ownership, and [148 Claude direction contract - a forty-five-second R6 rehearsal](148%20Claude%20direction%20contract%20-%20a%20forty-five-second%20R6%20rehearsal.md) combines the required evidence into a short production contract.
