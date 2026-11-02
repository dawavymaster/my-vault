---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/properties/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

**UI reference**
:Mode:      All Modes
:Panel:     **Armature → Viewport Display**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_panel.png).
The Display panel.

Reference anchor: `bpy.types.Armature.display_type`. ^rst-723a50b0b93eb2dc

**Display As**
This controls the way all the bones of the armature appear in the 3D Viewport.
Individual bones can also override this using bone [Display Type](../bones/properties/display.md#^rst-b2633f68305420be).

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_octahedral.png).
> Figure option: :width: 320px
Octahedral bone display.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_stick.png).
> Figure option: :width: 320px
Stick bone display.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_b-bone.png).
> Figure option: :width: 320px
B-Bone bone display.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_envelope.png).
> Figure option: :width: 320px
Envelope bone display.

**Octahedral**
This is the default visualization, well suited for most of editing tasks. It materializes:

    - The bone root ("big" joint) and tip ("small" joint).
    - The bone "size" (its thickness is proportional to its length).
    - The bone roll (as it has a square section).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_type-octahedral.png).
> Figure option: :width: 300px
Note the 40° rolled Bone.001 bone.

**Stick**
This is the simplest and most non-intrusive visualization.
It just materializes bones by sticks of constant (and small) thickness,
so it gives you no information about root and tip, nor bone size or roll angle.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_type-stick.png).
> Figure option: :width: 300px
Note that Bone.001 roll angle is not visible (except by its XZ axes).

**B-Bone**
This visualization shows the curves of "smooth" multi-segmented bones;
see the [Bendy Bones](../bones/properties/bendy_bones.md) for details.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_b-bones-1.png).
> Figure option: :width: 320px
An armature of B-Bones, in Edit Mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_properties_bendy-bones_b-bones-3.png).
> Figure option: :width: 320px
The same armature in Object Mode.

**Envelope**
This visualization materializes the bone deformation influence.
More on this in the [bone page](../bones/structure.md#^rst-d94716dc21701877).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_structure_envelope-pose-mode.png).
> Figure option: :width: 300px
**Wire**
This simplest visualization shows the curves of "smooth" multi-segmented bones.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_type-wire-pose-mode.png).
> Figure option: :width: 320px
An armature of Wire, in Pose Mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_properties_display_type-wire-edit-mode.png).
> Figure option: :width: 320px
The same armature in Edit Mode.

Reference anchor: `bpy.types.Armature.show`. ^rst-26200d18492874d7

**Show**
**Names**
Displays the name of each bone.
**Shapes**
When enabled, the default standard bone shape is replaced,
in *Object Mode* and *Pose Mode*, by the shape of a chosen object
(see [Shaped Bones](../bones/properties/display.md) for details).
**Bone Colors**
Draws bones in their configured colors. Disable to always draw bones in the default color.
For more details see [Bone Colors](../bones/properties/display.md#^rst-39ab28306eec9e50).
**In Front**
When enabled, the bones of the armature will always be shown on top of
the solid objects (meshes, surfaces, ...). I.e. they will always be visible and selectable
(this is the same option as the one found in the *Display* panel of the *Object data* tab).
Very useful when not in *Wireframe* mode.

Reference anchor: `bpy.types.Armature.show_axes`. ^rst-02a7604e653b27bb

**Axis**
When enabled, the (local) axes of each bone are displayed (only relevant for *Edit Mode* and *Pose Mode*).

Reference anchor: `bpy.types.Armature.axes_position`. ^rst-70a1a7b97fb6f1bd

**Position**
The position for the axes display on the bone.
Increasing the value moves it closer to the tip; decreasing moves it closer to the root.

Reference anchor: `bpy.types.Armature.relation_line_position`. ^rst-bf0bba9b609f980c

**Relations**
Whether the [Relationship Lines](../../../editors/3dview/display/overlays.md#^rst-e80c776e796464cc)
overlay should be drawn from each parent's tail or head.
The lines are always drawn towards the children's heads.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/properties/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/properties/display.html)
