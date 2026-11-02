---
title: "EP32 Clip origins and declared time mappings"
date: 2026-10-25
tags: [smashbrain, engineering, blender, animation, evidence]
review_state: original-study-with-isolated-blender-execution
---

# EP32 Clip origins and declared time mappings

## A nonzero source origin was intentional

The background Blender fixture begins at source frame 11 and ends at 71. Export settings explicitly enable sliding animation to zero. Actual GLB time accessors begin at 0 seconds. For the 30-rate integer-base case, the final sampler time is 2 seconds. The destination comparison uses the declared mapping destination frame equals source frame minus 11. It does not search for an offset that makes the pictures agree.

The dense control multiplies source labels and rate by four: frame 44 corresponds to the same intended start, frame 284 to the same end. Its declared destination mapping subtracts 44. This preserves the physical duration while giving the exporter more integer sampling positions. The labels 11 and 44 are source timeline coordinates, not seconds and not engine animation identifiers.

The [glTF specification’s animation sampler section](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) defines time relative to the beginning of the animation. The installed operator’s slide option was read alongside frame range and sampling controls. The file’s actual minimum and maximum time values were decoded from binary accessors. This combination is stronger than assuming an exporter’s first visible frame always means the same thing in every application.

## Original shot and ability adaptation

Write the origin as part of the animation handoff. A director may reserve frames before the action for staging, then export only a range. An animator may start at frame one; a destination can represent the same clip at time zero. Neither numbering convention is inherently wrong. The failure occurs when a camera, body action, effect and sound each use a different unstated origin.

For a shot containing a punch, make a small event table: source contact label, elapsed seconds from the selected clip origin, intended destination position and the evidence that identifies contact. Keep the event identity stable even if the source range moves. A label such as contact is meaningful; a bare value such as frame 27 is incomplete without its timebase and origin.

For gameplay, this table is a presentation handoff, not a replacement for authoritative combat timing. Do not move server damage because an export range changed. The game’s actual ability controller determines legal timing; the animation is aligned to that contract through a reviewed route. Preserve current M1 recovery and approved scoped exceptions. A visual adjustment must not quietly introduce new stun, knockdown or movement authority.

## Why best-fit alignment is a dangerous default

A validator that slides one result until its error is smallest can hide the very origin defect it was supposed to reveal. Such alignment can be useful as a secondary diagnostic: it suggests a possible offset. It cannot serve as the primary acceptance mapping unless that offset is part of the declared contract. Report both the unadjusted error and any diagnostic best-fit result with different labels.

The same warning applies to scale and root orientation. If the validator rotates, translates and rescales the destination to match automatically, an incorrect delivery root can disappear from the score. In this fixture the source has a nonidentity root and moving parent chain. The comparison uses world-space evaluated geometry after a declared export/import route, without a fitted spatial transform. That makes the root part of the tested contract.

## Practical failure cases and checks

Check the first sample, a clearly identifiable interior event and the final sample. A clip can contain leading hold frames and therefore appear correct at its endpoints while the action starts late. An importer may restore a stashed action, apply an NLA offset or use a different range. Inventory the active destination representation instead of relying on a timeline screenshot alone.

The present fixture exported one merged scene animation per file and imported it into a fresh scene. It did not test multiple takes, NLA strip blending, embedded event markers, root-motion extraction or Eclipse timelines. Those are separate routes with separate mapping needs. A successful single-clip test should not be promoted to an exporter-wide guarantee.

Acceptance requires explicit origins, independently decoded delivery times and a known destination evaluation mapping. When a mismatch occurs, preserve the source and record which boundary changed. Adjust one boundary at a time, rerun the same witness, and keep the failed receipt. This prevents an apparently successful retime from hiding a second compensating error.

## Claude task prompt

Before exporting a body action, effect or camera, state the selected source range, rate/base and origin. Identify contact and other critical events in elapsed seconds as well as source labels. Compare destination motion using the declared mapping before attempting any best-fit alignment. Preserve server timing and approved movement. If an offset is discovered, report it as evidence and justify the correction rather than silently shifting the result until it looks close.

Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).

Related: [EP18 Camera world transforms and parent motion](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [EP27 Animation phase timing when playback speed changes](EP27%20Animation%20phase%20timing%20when%20playback%20speed%20changes.md), [EP29 Matched roundtrips can conceal encoded time errors](EP29%20Matched%20roundtrips%20can%20conceal%20encoded%20time%20errors.md), [Batch index](INDEX.md).
