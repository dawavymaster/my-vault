---
title: "One timing contract across Eclipse Blender and Forge"
date: 2026-10-25
type: study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
---

# One timing contract across Eclipse Blender and Forge

## Prevent silent agreement by coincidence

Two files that are both three seconds long may disagree about when the fist contacts, when the camera changes, or when an effect stops. A useful interchange contract names events and records how their times are represented. Eclipse remains the primary animation and camera tool, Blender supports justified preparation/interchange, and Forge authors effects. This note defines a proposed handoff rather than repeating the existing tool comparison.

Create a scene timing sheet containing a scene identifier, revision, source frame rate, time origin, action duration, and named events. Each event needs a time in seconds, an optional frame index with its rate, and a short visual definition. Contact should mean something observable, such as the first frame the striking surface reaches the agreed target region, rather than whatever key is named impact.

## The three clocks

Distinguish authoring time, exported sample time, and runtime playback time. A conversion can preserve the first and last frame while shifting an intermediate event through interpolation or sampling. A speed adjustment can preserve event order while changing intended holds. A camera FOV curve can be omitted even when camera positions transfer correctly. Test these as separate fields.

Build a short future witness with a planted interval, an airborne turn, a named contact event, a camera change, and one obvious non-mesh effect. This is deliberately small enough to inspect completely. Compare source and imported event positions before using the same pipeline on a forty-second cutscene. The earlier Eclipse bridge dossier records an experimental FOV exporter; experimental status requires verification in the chosen release, not a promise that every lens property is covered.

Use a single explicit offset when a destination starts at a different time origin. Do not accumulate unrelated manual nudges in animation, camera, and effect tracks. If an event's intentional timing changes, update the timing sheet revision and all dependent tracks. Preserve the prior revision so a reviewer can determine whether a mismatch came from export or from a creative edit.

## Ownership during playback

Declare which system writes each transform or state. A visually correct animation can twitch if a second system also updates the root or camera. Define ownership acquisition, active interval, and release, plus what happens on interruption. Research notes cannot certify this runtime behavior without inspecting the current implementation.

For effects, distinguish beginning an emission, retaining emitted particles, ending generation, and destroying or returning owned instances. A completed animation does not guarantee that every effect has finished. Conversely, global cleanup can destroy another actor's active effect. The existing Forge source audit highlights the need to pin runtime/export behavior; use that audit rather than guessing from an installed filename.

## Proposed acceptance matrix

Compare the witness in the authoring tool, exported/imported representation, and later authorized runtime. For each stage, inspect root trajectory, support contacts, torso/limb orientation, camera transform, FOV, event alignment, and effect end behavior. Mark a field untested if the stage was not executed. A successful file write is only an export result.

Run once from the beginning and once from a supported seek or preview position if the tool allows it. Some stateful effects need initialization that a timeline scrub does not reproduce. Record that limitation instead of treating scrub appearance as final playback. Include cancellation and repeat playback only in a later authorized isolated test.

## Completion criteria

The handoff is acceptable when event correspondence is explicit, visual differences are explained, and the receiving environment has been checked at normal speed. Hashes and matching durations help identify artifacts but do not prove performance quality. This research batch proposes the matrix and reuses earlier creator-source audits; it did not connect Eclipse, Blender, or Forge, author a scene, or test the interchange.

## Sources

- [S08 — Existing Forge creator and runtime contract dossier](https://github.com/zilibobi/forge-vfx)
- [S10 — Existing Eclipse Blender and video bridge dossiers](https://github.com/riftkuro/eclipse-blender)

Related:

- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/05 Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/07 Graphic holds without accidental stutter](07%20Graphic%20holds%20without%20accidental%20stutter.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/08 Direct nonmesh VFX around the body performance](08%20Direct%20nonmesh%20VFX%20around%20the%20body%20performance.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/13 Diagnose twitching with controlled comparisons](13%20Diagnose%20twitching%20with%20controlled%20comparisons.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/INDEX](INDEX.md)
- [Rules/Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
