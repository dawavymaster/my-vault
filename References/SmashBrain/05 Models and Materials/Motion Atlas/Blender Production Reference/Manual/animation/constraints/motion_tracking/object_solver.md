---
title: "Object Solver Constraint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/constraints/motion_tracking/object_solver.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/object_solver.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/object_solver.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Object Constraints; Object Solver Constraint
Reference anchor: `bpy.types.ObjectSolverConstraint`. ^rst-549faa4e06941b52

# Object Solver Constraint

Section anchor. ^rst-81609bb148e13fec

The *Object Solver* constraint makes a Blender object imitate the motion of a real-world object.

## Usage

Section anchor. ^rst-811faaf988233e15

Start by loading a video file into the [Movie Clip Editor](../../../editors/clip/introduction.md),
registering the physical object in the [Objects Panel](../../../movie_clip/tracking/clip/sidebar/track/objects.md),
and using [motion tracking](../../../movie_clip/tracking/introduction.md) to track at least
eight [markers](../../../movie_clip/tracking/clip/marker.md) on that physical object.
Then use [bpy.ops.clip.solve_camera](../../../movie_clip/tracking/clip/editing/track.md#^rst-6e5f864e6778cad4) to reconstruct the motion of the physical object,
and finally add this constraint to a Blender object.

## Options

Section anchor. ^rst-6aca557fe83e5ca7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_constraints_motion-tracking_object-solver_panel.png).
Object Solver constraint.

**Active Clip**
Whether the physical object is in the scene's [Active Clip](../../../scene_layout/scene/properties.md#^rst-c354d849f72075d8).
If unchecked, a selector appears for choosing another clip.

**Object**
The physical object whose motion to imitate. See the [Objects Panel](../../../movie_clip/tracking/clip/sidebar/track/objects.md)
in the Movie Clip Editor's Sidebar for setting this up.

**Camera**
The Blender camera matching the physical camera that recorded the object.
If left empty, the scene's [active camera](../../../scene_layout/scene/properties.md#^rst-a94d225794a0e35d) is used.

If the physical camera was in motion, the Blender camera should have a
[Camera Solver Constraint](camera_solver.md). This constraint is useful even if
the physical camera was stationary, because it makes the tracking markers appear at their
reconstructed world positions in the 3D Viewport (if the [bpy.types.SpaceView3D.show_reconstruction](../../../editors/3dview/display/overlays.md#^rst-f66f2fbff1bcdb7b)
overlay is enabled).

**Set Inverse**
Tell the constraint that the current Location of the Blender object (that is, its position with the constraint
*disabled*) is the correct position for the current frame. Once this information is saved, the object will
also be in the correct position for the other frames.

  - When initially adding the constraint:

  - Bring the object into position for the current frame.
  - Add the constraint.
  - Click *Set Inverse*.

  - When tweaking the object's position at a later point:

  - Run [Apply Visual Transform](../../../scene_layout/object/editing/apply.md#^rst-d685e675c4204bd2). (This may move the object
to a different position.)
  - Disable the constraint. (This will bring the object back to its previous position.)
  - Tweak the object's position as desired.
  - Click *Set Inverse*.
  - Enable the constraint.

**Clear Inverse**
Resets the relative transformation that was stored by *Set Inverse*.

**Constraint to F-Curve**
Replaces the constraint by a set of equivalent keyframes.

**[bpy.types.constraint.influence](../interface/common.md#^rst-e330c41721f9e171)**
How strongly the constraint affects its owner.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/constraints/motion_tracking/object_solver.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/constraints/motion_tracking/object_solver.html)
