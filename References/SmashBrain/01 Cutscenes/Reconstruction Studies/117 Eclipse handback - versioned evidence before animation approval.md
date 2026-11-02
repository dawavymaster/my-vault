---
title: 117 Eclipse handback - versioned evidence before animation approval
date: 2026-10-26
tags: [cutscenes, R6, Eclipse, Blender, interchange]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 117 Eclipse handback - versioned evidence before animation approval

## Evidence boundary

The creator's [Eclipse Blender repository](https://github.com/riftkuro/eclipse-blender) was read as a companion-tool source. The public overview encountered in this pass displayed a 1.5.15 heading. Earlier campaign work preserved a v1.5.16 tag and commit-specific source evidence. These observations must not be converted into an assumption that the user's installed tool has either version. The [Eclipse store listing](https://create.roblox.com/store/asset/86116556258301/Eclipse-Animator-UNRELEASED) was available through indexed listing text, while direct page extraction returned no body. Listed features are product claims, not an executed workflow test.

The useful prior evidence is [the companion witness guide](../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/Tools/Eclipse%20producer%20witness%20guide.md). It distinguishes pinned source behavior from installed destination behavior. Reuse that receipt rather than treating a new search result as an upgrade. No plugin was installed, updated or operated in this research pass. A direct check of the [v1.5.16 README](https://github.com/riftkuro/eclipse-blender/blob/v1.5.16/README.md) also shows the heading “Eclipse Blender 1.5.15.” Thus the tag and README label differ; record both plus the implementation commit. A README title alone is insufficient to identify the installed build.

## Original handback packet

When a Blender-authored move returns to Eclipse, hand back a small evidence packet with the animation. Record the actual Blender version, companion version or commit, Eclipse version, rig identifier, source FPS, destination FPS, duration, scale convention, root convention and camera convention. Include the untouched source take and a separate transferred take. A successful transfer message is only one field in this packet; it does not establish visual fidelity.

Choose witness times that expose errors. Include the first frame, an anticipation extreme, a contact pose, a midpoint on a curved path, a deliberate hold, an overshoot and the last recovery frame. Include one camera view where a framing difference would be obvious. Compare body-only witnesses before adding effects. A bright impact can hide both an arm discontinuity and an incorrect camera crop.

For rigid R6, verify whole-part dimensions and joint structure before reviewing style. Footwork should be evaluated in world space as well as in the final camera. A planted foot that appears stable in a following camera may still slide across the floor. Measure the full support interval at a declared sampling rate, and inspect transitions between support states. Do not add knees or elbows to compensate for a failed transfer.

## Diagnose the layer that failed

If time spacing changes, compare source and destination timestamps before smoothing curves. If a parented camera drifts, compare its evaluated world transform and the intended parent relationship. If framing changes while camera position looks correct, inspect projection and FOV conventions. If only runtime playback twitches, compare track priority, weights and lifecycle rather than rebaking the entire animation immediately. The prior engineering notes contain narrower witnesses for these cases; this note defines how to package them into approval evidence.

Keep artistic changes separate from interchange repairs. Increasing key density cannot by itself prove improved motion; it may preserve a noisy trajectory more faithfully. Reducing key density cannot be accepted solely because the file is smaller. Both changes need a measured deviation and visual comparison at the important poses and between them. Preserve intentional holds and abrupt accents when they are part of the approved direction.

## Prompt and review gate

Prompt: “Use study117 and the existing companion witness guide. Identify the installed versions before transferring. Provide a body-only source/destination comparison at important poses, curve midpoints, support changes and camera witnesses. Preserve six rigid R6 parts, approved movement and catalog hair. Diagnose time, transforms, projection and runtime blending separately. Do not report success solely because export completed.”

The reviewer should return a specific failure category and witness time, not only a score. A planted-foot error at one interval requires different work from a framing mismatch throughout the shot. Record which defect was repaired, what remained unchanged, and what was not tested. This keeps Claude's context compact while retaining the evidence needed to continue accurately.

Related: [110 R6 twitch diagnosis - authored snaps versus animation blending](110%20R6%20twitch%20diagnosis%20-%20authored%20snaps%20versus%20animation%20blending.md) and [113 Inked rush - graphic accents with a recoverable body route](113%20Inked%20rush%20-%20graphic%20accents%20with%20a%20recoverable%20body%20route.md). The goal is a repeatable review process, not a claim that research notes have changed any model's weights.
