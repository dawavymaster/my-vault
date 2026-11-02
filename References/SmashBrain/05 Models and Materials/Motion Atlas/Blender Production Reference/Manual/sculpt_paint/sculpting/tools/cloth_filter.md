---
title: "Cloth Filter"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tools/cloth_filter.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/cloth_filter.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/cloth_filter.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Cloth Filter

Section anchor. ^rst-276c1d5a9decd724

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Cloth Filter**
This tool works similar to the [Cloth Brush](../brushes/cloth.md),
however, it applies a cloth simulation to all vertices in the mesh at the same time.
Click and drag away from the object for a positive effect and towards for a negative effect.

**Tip**
Vertices can be "pinned" by [masking](../brushes/mask.md) vertices
that should remain stationary, or by using [Face Sets](../editing/face_sets.md#^rst-576df2af6857dab4).

## Tool Settings

Section anchor. ^rst-2008ffc80bc5acbf

**Filter Type**
Operation that is going to be applied to the mesh.

- :Gravity: Applies gravity to the simulation.
- :Inflate: Inflates the cloth.
- :Expand: Expands the cloth's dimensions.
- :Pinch: Pinches the cloth to the point where the cursor was when the filter started.
**:Scale:**
Scales the mesh as a [Soft Body](../../../physics/soft_body/index.md)
using the distance to the origin of the object as scale.
This creates filter produces folds in the surface.
The orientation of the folds can be controlled using the *Force Axis* and *Orientation*.

**Strength**
The amount of effect the filter has on the mesh.

**Force Axis**
Apply the force along the selected axis.

**Orientation**
[Orientation](../../../editors/3dview/controls/orientation.md) of the axis to limit the filter force.

- :Local: Use the local axis to limit the force and set the gravity direction.
- :World: Use the world axis to limit the force and set the gravity direction.
- :View: Use the view axis to limit the force and set the gravity direction.

**Cloth Mass**
Mass of each simulation particle.

**Cloth Damping**
How much the applied forces are propagated through the cloth.

**Use Face Sets**
Only applies the cloth forces to the vertices assigned to the [Face Set](../editing/face_sets.md#^rst-576df2af6857dab4)
that are under the mouse.

**Use Collisions**
Enables the detection of collisions with other objects during the simulation.
In order for the sculpt object to collide with object,
the collision object must have [Collision Physics](../../../physics/collision.md) activated.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tools/cloth_filter.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tools/cloth_filter.html)
