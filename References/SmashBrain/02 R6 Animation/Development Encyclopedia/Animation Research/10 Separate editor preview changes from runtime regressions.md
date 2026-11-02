---
title: Separate editor preview changes from runtime regressions
date: 2026-10-17
tags: [animation, regression, editor, provenance]
status: researched-production-guidance
implementation: false
---

# Separate editor preview changes from runtime regressions

## Evidence and the question

When an old animation suddenly looks different in an editor, did the published game change, did the preview become more accurate, or was a new asset revision imported? These possibilities require different responses. This study proposes an artifact-provenance comparison, with no editor playback or runtime experiment performed.

NeoShr3dder’s September 24, 2025 [Animation Clip Editor update](https://devforum.roblox.com/t/animation-clip-editor-update-better-authoring-playback/3956668) describes aligning editor evaluation with the engine, including cubic interpolation and half-turn orientation differences. The original post says the change targeted authoring behavior and distinguishes legacy Cubic V1 from newer Cubic V2. That dated announcement is evidence of a historical mechanism, not a guarantee that every current discrepancy is solved. Parraing’s [Curve Editor post](https://devforum.roblox.com/t/new-animation-curve-editor-fine-grain-control-of-animations/1770367) separately establishes that representation conversion can change between-key motion. These are two distinct causes to investigate.

## Freeze the identities before repairing

Original protocol: identify four artifacts before editing anything: the source Blender file, the exported interchange or animation data, the editor’s loaded clip, and the published animation asset revision used by the game. Also identify the rig specimen and software versions. A filename and an asset ID alone may not uniquely identify the content that produced the visible result. Preserve enough provenance to reproduce the comparison.

Record the exact test interval. “The punch looks wrong” is too broad. Specify the anticipation-to-release transition, the half-turn, the first planted foot after landing, or the fade back to movement. Include the expected visual statement and the first visible divergence. The record should support a focused experiment rather than a full reanimation based on memory.

Keep the original files intact while making a diagnostic copy. Do not overwrite the published asset simply to see whether another export works. That would change the evidence being investigated and could affect unrelated moves using the same asset. Research authorization does not authorize publishing changes to the live game. Prepare a reversible local comparison first.

## Compare one evaluation boundary at a time

First compare the editable source with its evaluated export skeleton in Blender. If those already differ, the importer is not the first cause. Then compare the export with the editor’s imported result. Finally compare the editor result with actual runtime playback on the same rig. These boundaries narrow the failure. Skipping directly from a pretty Blender preview to a live gameplay recording mixes too many variables.

At each boundary, hold the camera, timing, and geometry as consistent as practical. If the source camera uses a dramatic lens while the runtime view is distant and wide, pose readability may differ even when transforms are equivalent. Treat a presentation mismatch separately from a transform mismatch. Both can matter, but they require different fixes.

Use sentinel intervals designed to reveal the suspected issue. For a half-turn, show an asymmetric facing marker so opposite rotation directions are visible. For cubic easing, compare progress through the interval rather than only start and end poses. For scaling, compare contact witnesses relative to the surface. For a loop, inspect the seam and the first recovery interval after it.

## Handle legacy workarounds carefully

An old asset may contain a workaround for an older preview behavior. Removing that workaround blindly can make the published animation worse. Document the workaround’s intended purpose, the system it compensated for, and the current observed result. If its history is unknown, treat it as a hypothesis. Do not assume an unusual curve is an error just because it looks inelegant in the graph.

When a source says an editor changed but runtime remained stable, test that distinction rather than repeating it as a universal truth. The project may have also changed its rig, exporter, track speed, or blending. A historical release note cannot identify the cause of a specific current artifact without the comparison. Record what was held constant and what changed.

Separate authored motion from the surrounding playback system. An animation can be identical in the editor and runtime when played alone, then appear different when a second track or procedural layer is active. That is an integration result, not necessarily a curve-evaluation regression. The blend matrix and pose-owner trace should accompany the provenance report when the defect occurs only in combat.

## Use a precise regression record

The proposed record contains source revision, export revision, destination rig signature, editor version, runtime build, playback speed, active tracks, and camera description. Add a short observation for each boundary: matched within the chosen review tolerance, visibly different, not tested, or unavailable. Avoid an empty “passed” column that does not say what was compared.

Claude should explain the smallest supported cause before recommending a repair. Negative prompt: do not claim the engine is broken from one screenshot; do not assume every odd rotation comes from gimbal lock; do not delete old keys until the earlier behavior is preserved; do not certify continuous motion using sampled stills. If actual playback cannot be inspected, leave timing acceptance pending.

Acceptance means the first divergence has been located or the unresolved boundary has been stated clearly. A repair should demonstrate the intended improvement on the same comparison and leave protected locomotion, Theme089/Inked Steel, and unrelated actions intact. The quality target is a readable, stable performance with reproducible evidence, not an unsupported promise that every future editor version will evaluate every legacy artifact identically.

## Related

- [Curve conversion timing](07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md)
- [Export artifact separation](05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md)
- [Per-joint runtime blends](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Version numbering](../../../14%20Studio%20Production/Workflows/Version%20numbering.md)
- [Minimal round-trip witness](../../Development%20Studies/Animation%20and%20rigging/A%20minimal%20animation%20round-trip%20witness%20scene.md)
- [Earlier export continuity](../../R6%20Production/Mechanics/04%20Preserve%20rotation%20and%20contact%20across%20Blender%20export.md)
