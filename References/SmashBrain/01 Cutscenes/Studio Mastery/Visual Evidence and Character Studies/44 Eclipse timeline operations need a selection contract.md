---
title: Eclipse timeline operations need a selection contract
tags: [eclipse, tools, animation, workflow, prompting]
date: 2026-10-26
---
# Eclipse timeline operations need a selection contract

## Creator evidence inspected

The creator's tutorial shows a rigid Roblox character, selected tracks and timeline keys. The samples include key insertion, key editing and a graph window around 29–100 seconds. Its description supplies chapter markers and links to the creator's companion repositories. This is a recorded demonstration, not operation of the installed plugin. [Creator tutorial](https://www.youtube.com/watch?v=kBKwmw2hcSk), [sample sheet](Media/Session011/eclipse-key-context011.jpg).

## Original workflow problem

A shortcut is incomplete without its context. Before applying an edit, an assistant needs to know which object, track, key range and tool have focus. Otherwise a correct shortcut can affect the wrong thing. A written command list alone cannot guarantee that the intended arm, root or camera is being edited.

Use a small selection contract for each meaningful operation. State the target, time or range, property, coordinate interpretation and expected visible change. For example, changing a root interval is different from moving an individual shoulder key. Retiming selected keys is different from changing an object's spatial scale. The contract should be concrete enough that the next screen or exported state can confirm it.

Do not infer current shortcut behavior solely from a launch-period recording. Verify the installed interface when an authorized implementation begins. A creator demonstration is stronger evidence than an unrelated summary site, but it still describes the recorded version and context. No plugin installation, update or live operation occurred in this research session.

## Diagnose the visible problem first

When an arm twitches, identify the event and affected relationship before editing. The cause might be a curve reversal, a conflicting layer, a parent change, an abrupt target change or a different system writing the pose. Those are hypotheses, not a diagnosis from a screenshot. Inspect the relevant current state rather than applying the same smoothing operation to every track.

Preserve a comparison take. Make one bounded change, then compare the same interval and camera. If the result improves the chosen symptom while damaging a contact or recovery pose, record both outcomes. A tool workflow should make such tradeoffs visible rather than replacing the entire animation and losing the original evidence.

## A practical task prompt

Identify the exact selected track and interval before changing it. State the symptom you intend to fix and the expected observation afterward. Use the installed Eclipse controls as verified in the current interface. Preserve the approved R6 structure, locomotion and current combat rules. After the edit, show the relevant keys and the resulting motion evidence; distinguish a stored-key change from a verified playback improvement.

If the current tool state cannot be inspected, return a proposed operation with that limitation. Do not narrate a button press or successful export that did not occur. Do not substitute a third-party guide's confidence for direct evidence of the installed tool.

## Review criteria

A successful handoff tells the next animator what changed, where it changed and how it was checked. It also records the unchanged constraints that mattered to the decision. The goal is not a long procedural transcript. It is a small, reproducible explanation that lets a reviewer locate the edited interval and judge whether the original defect was actually reduced.

This packet remains preparation. It has not been evaluated on Claude or used to repair a live animation. The new Blender fixture provides a separate known contact failure that can later test whether the selection-and-review workflow finds a real problem.

Related: [Camera review views](45%20Eclipse%20review%20views%20should%20expose%20world-space%20drift.md), [Reference mapping](46%20Eclipse%20reference%20playback%20is%20evidence%20rather%20than%20motion%20capture.md), [Known-bad handoff](49%20An%20animation%20handoff%20needs%20a%20known-bad%20example.md).
