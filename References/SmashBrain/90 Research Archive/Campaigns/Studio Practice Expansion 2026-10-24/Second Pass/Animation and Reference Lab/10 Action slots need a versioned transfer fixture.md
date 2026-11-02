---
title: "10 Action slots need a versioned transfer fixture"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 10 Action slots need a versioned transfer fixture

Related: [Lab index](INDEX.md) | [02 Rigid six-part export and reimport evidence](02%20Rigid%20six-part%20export%20and%20reimport%20evidence.md) | [04 Frame origins and motion sampling across tools](04%20Frame%20origins%20and%20motion%20sampling%20across%20tools.md) | [09 Rigging workshop as a control-design exercise](09%20Rigging%20workshop%20as%20a%20control-design%20exercise.md)

## Primary reference and inspected evidence

[Animation module presentation, Blender Conference 2025](https://video.blender.org/videos/watch/9ef9dc79-48d5-431f-ae4a-466b1fcdaa60). The official description identifies a progress report and future plans. Eight sampled frames show discussion of action slots, consistent slot naming, a two-object example, pose-library material, selection tools, frame display, and future workflow goals. The inspected slide at 1672.38 seconds explicitly references version 4.5. This machine's tested Blender is 4.4.3. A conference feature must therefore not be assumed available locally. Full talk and audio review remain outstanding.

## Original compatibility investigation

Create a fixture with two distinct animated objects and unmistakably different motion. Give one a horizontal translation and the other a rotation, then inspect their actual action and slot assignments through the installed Blender API. Save, reopen, duplicate the object, and verify whether the intended action remains attached to the intended owner.

Do not infer ownership from an action name alone. A visible name can be reused, renamed, or misleading. Inspect the data block, slot, owner, and evaluated result. Record whether a script uses legacy-compatible access or the installed version's slot-aware path. A helper that happens to work for one action and one object has not demonstrated multi-object action support.

Next export only the intended selection into a clean destination. Check whether both motions survive, whether unrelated actions are included, and whether start times and clip ranges change. Repeat after one object is duplicated. The important failure is cross-assignment: a character receiving another actor's motion or a prop becoming static while the character still moves.

## Implications for cutscenes

A cutscene often coordinates actors, props, cameras, and effects. Their shared timing does not mean they should be placed in an undocumented ownership arrangement. Maintain a shot manifest that identifies each animated owner and its expected clip. A shot can then be repaired in one area without accidentally replacing every actor's action.

For a reusable pose library, distinguish a pose asset from a complete timed action. The prompt should name the intended reuse operation. Claude should not import an entire action when the task needs a single starting pose, nor discard timing when the task requires an exact interaction.

## Current limit

The new rigid-six lab tests one active action. It does not yet validate the multi-slot fixture described here. This note therefore creates a precise next experiment rather than laundering the existing twelve passing checks into broader compatibility. Before installing or upgrading Blender for a feature seen in the video, verify its value, current support, and compatibility with the user's tools.
