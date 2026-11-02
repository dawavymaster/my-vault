---
title: "EP29 Matched roundtrips can conceal encoded time errors"
date: 2026-10-25
tags: [smashbrain, engineering, blender, animation, evidence]
review_state: original-study-with-isolated-blender-execution
---

# EP29 Matched roundtrips can conceal encoded time errors

## Evidence and the exact boundary tested

The disposable fixture executed Blender 4.4.3, build 802179c51ccc, with its installed Khronos glTF Blender I/O 4.4.56. It exported a transform hierarchy to GLB, reset a separate background scene, and reimported the file into the same Blender build. This is actual application execution, but it is neither an Eclipse import nor a Roblox animation test. The source covers frames 11 through 71. At a rate of 30 and a base of 1.001, Blender stores the base as 1.0010000467300415.

The [Blender time helper at the observed build](https://github.com/blender/blender/blob/802179c51ccc/scripts/modules/bpy/utils/__init__.py) divides rate by base when converting frames to seconds. The [glTF animation specification](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) defines sampler input as time in seconds. Installed exporter and importer bodies, identified by local hashes in the receipt, instead multiply rate by base along the route exercised here. These are narrow source observations, not an assertion about every glTF implementation or later Blender release.

The native helper returned 2.002 seconds for the 60-frame interval. The exported binary sampler ended at 1.9980019330978394 seconds: a difference of -0.003998066902160424 seconds. Nevertheless, reimported geometry at declared integer-frame correspondences matched within approximately 0.000001019 scene units. Export and import can agree with one another while disagreeing with an independent time convention. That is the important failure case.

## Original production decision

For a cinematic, keep three separate answers: which source frame is intended, which second is encoded in the delivery file, and which destination time is evaluated. A same-tool roundtrip answers only part of the problem. An impact sound, ability marker or another application can use seconds rather than the exporter’s inverse frame mapping. A pose that looks correct at an editor frame can therefore remain late or early relative to independent media.

Do not respond by globally changing the game frame rate, adding an arbitrary offset, or patching installed files. First capture the exact export route, rate, base, origin and units. Evaluate known endpoints and an interior landmark with an independent seconds calculation. If the route is defective for the chosen timebase, a deliberately retimed duplicate at an integer rate is a possible experiment. It is not permission to retime approved animations or assume that every exporter accepts the same workaround.

Use duration tolerances motivated by the shot. A short decorative tail and an audio-synchronized contact need different scrutiny. This study intentionally exposes a small discrepancy because the diagnostic should detect the convention mismatch before a long shot amplifies it. The fixture does not establish a perceptual threshold, prove audio drift, or measure a real 40-second cinematic. Scaling the two-second discrepancy to a production shot is a hypothesis until that shot is exported and inspected.

## Failure signatures and acceptance

A suspicious signature is excellent frame-index agreement combined with a different encoded duration. Another is an exported file whose first and last poses match while a separately timed contact cue slips. Neither justifies blaming the animator’s pose quality. Preserve the original performance and inspect the time contract first.

Acceptance needs two independently reported comparisons. The first uses declared frame correspondence to evaluate geometric transfer. The second compares actual encoded sampler seconds with intended scene seconds, including interior event times. A report that combines these into one green score hides the distinction. In this fixture the fractional-rate geometry comparison passes and the seconds comparison deliberately exposes a mismatch. The diagnostic suite’s success means that it detected both outcomes; it does not mean that the fractional export is approved.

Also retain the native helper’s precision boundary: it returns a timedelta and rounds to its supported resolution. The receipt contains actual stored rate/base and binary float times so another reader can distinguish this resolution from the roughly four-millisecond discrepancy. Use the measured values, not a rounded screenshot label.

## Claude task prompt

Before calling an animation transfer correct, declare source rate/base, clip origin, destination rate and event-time convention. Read the installed exporter’s actual code when available. On an isolated copy, compare world-space geometry and independently decoded delivery timestamps. Report disagreement even when reimport looks correct. Preserve approved BZ1 and flying locomotion, rigid R6 proportions and current combat timing. Propose the smallest route-specific correction with a new evidence capture; do not alter the live game or installed exporter during diagnosis.

Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).

Related: [EP27 Animation phase timing when playback speed changes](EP27%20Animation%20phase%20timing%20when%20playback%20speed%20changes.md), [EP32 Clip origins and declared time mappings](EP32%20Clip%20origins%20and%20declared%20time%20mappings.md), [Batch index](INDEX.md).
