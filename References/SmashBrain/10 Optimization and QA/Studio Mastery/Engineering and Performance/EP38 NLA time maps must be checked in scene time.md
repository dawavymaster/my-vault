---
title: "EP38 NLA time maps must be checked in scene time"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP38 NLA time maps must be checked in scene time

## A concrete Blender NLA witness

The session created a real Blender action with keys at frames 1, 4 and 11. It placed that action in an NLA strip starting at scene frame 100, with action range 1–11, scale 2, repeat 2 and reverse enabled. The active action was cleared so the test used the strip rather than an accidental simultaneous active action. The companion’s authored-frame discovery returned 100, 114, 120, 134 and 140, exactly matching the independently stated expected schedule.

This is a positive source-function result, not a full destination animation test. It establishes that this particular reversed, repeated, scaled strip produces the expected discovered scene-time keys. It does not prove blending, influence curves, animated strip time, multiple tracks or arbitrary NLA combinations.

The relevant [authored-frame body](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/authored.py) maps action-key times through strip range, reverse, repetition and scale. The actual Blender strip properties and discovered list are retained in the witness receipt. The expected schedule was not inferred by finding a fit to exported geometry.

## Original explanation of the schedule

The action lasts ten frames from its first to last key. At scale two, each repetition occupies twenty scene frames. Reversal places the action’s last key at the start of each repetition. The middle key at action frame four lies seven action frames from the reversed start, so it appears fourteen scene frames after the strip starts. The next repetition repeats that relationship. The boundary at 120 is shared, so the discovered set contains it once.

This arithmetic is simple enough to check independently and rich enough to expose a common handoff mistake: treating action-local frame four as scene frame four. A timeline screenshot can make the mistake easy to miss when different editors display different ranges or offsets. Write down both domains before comparing motion.

## Adaptation for directed cutscenes

A cinematic may reuse an action for several beats, retime a reaction, reverse a preparatory motion or layer a camera pass. Reuse can save authoring work, but every strip changes the interpretation of time. Keep an event ledger in scene seconds or another declared final domain, then relate it to each action and strip. Do not move contact sounds or effects by guesswork when the strip’s scale changes.

For combat, preserve authoritative timing. A reversed or repeated presentation action does not authorize repeated damage. If an action contains a visual contact marker, define which occurrence is relevant to the approved ability. Repetition should not silently duplicate gameplay effects. The current source-function witness only discovers animation times; it does not execute markers or gameplay events.

Separate temporal discovery from evaluated blending. Even when all discovered times are correct, a blend can change the visible pose between them. The expected 100–140 schedule is therefore a useful prerequisite, not a complete quality verdict. A later destination comparison must evaluate the actual output at those times and inside the relevant intervals.

## Failure signatures and practical checks

Look for action-local keys appearing near the origin when the strip is far later in the scene, missing repeated occurrences, duplicated boundary events and reverse mappings applied twice. Also check whether an active action contributes unintentionally alongside the NLA strip. In this fixture the active action was deliberately cleared; that setup detail belongs in the receipt because it changes the interpretation.

For a production experiment, begin with one strip and a visible asymmetric motion. Verify start, an interior key, the repeated boundary and the end. Only then add influence, another track or a procedural parent. Changing all of them at once makes a mismatch difficult to attribute and encourages broad destructive fixes.

Keep scale, repeat count and reverse state explicit in saved evidence. A future session should not need to reconstruct them from a screenshot. When a tool provides both raw action curves and strip timing metadata, confirm how the destination combines them instead of assuming the raw key labels are already scene times.

## Claude task prompt

For NLA-based motion, produce an independent scene-time event map before export. Include strip start, action range, scale, repeat and reverse, and state whether the active action contributes. Verify a simple positive control before adding blends. Keep presentation repetition separate from authoritative gameplay events, and require evaluated destination motion before declaring the cutscene’s timing correct.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP32 Clip origins and declared time mappings](EP32%20Clip%20origins%20and%20declared%20time%20mappings.md), [EP37 Driver motion needs an explicit sampling domain](EP37%20Driver%20motion%20needs%20an%20explicit%20sampling%20domain.md), [EP35 The Eclipse companion take is not a glTF export](EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [Batch index](INDEX.md).
