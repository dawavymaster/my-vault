---
title: "Camera Solver Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/motion_tracking/camera_solver.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/camera_solver.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/camera_solver.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Camera Solver Constraint
Reference anchor: `bpy.types.CameraSolverConstraint`. ^rst-8695f72bf691ba5e

# Camera Solver Constraint

Section anchor. ^rst-ad6be6ac7e9ba3bb

The *Camera Solver* constraint makes a Blender camera imitate the motion of a real-world camera.

## Usage

Section anchor. ^rst-811faaf988233e15

Start by loading a video file into the [Movie Clip Editor](../../../editors/clip/introduction.md)
and using [motion tracking](../../../movie_clip/tracking/introduction.md) to track at least
eight [markers](../../../movie_clip/tracking/clip/marker.md) in the real-world scene.
Then use [bpy.ops.clip.solve_camera](../../../movie_clip/tracking/clip/editing/track.md#^rst-6e5f864e6778cad4) to reconstruct the motion of the physical camera,
and finally add this constraint to a Blender camera.

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_motion-tracking_camera-solver_panel.png).
Camera Solver constraint.

**Active Clip**
Whether to follow the physical camera of the scene's [Active Clip](../../../scene_layout/scene/properties.md#^rst-c354d849f72075d8).
If unchecked, a selector appears for choosing another clip.

**Constraint to F-Curve**
Replaces the constraint by a set of equivalent [keyframes](../../keyframes/introduction.md).

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects the Blender camera.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/camera_solver.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/motion_tracking/camera_solver.html)
