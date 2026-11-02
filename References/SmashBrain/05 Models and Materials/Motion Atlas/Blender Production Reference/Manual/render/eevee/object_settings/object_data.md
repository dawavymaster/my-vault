---
title: "Object Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/object_settings/object_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/object_settings/object_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/object_settings/object_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Object Properties

Section anchor. ^rst-71589b75450075fe

## Shading

Section anchor. ^rst-88f5607b5f397ecd

**UI reference**
:Panel:     **Properties → Object Properties → Shading**
Reference anchor: `render-eevee-object-light-linking-settings`. ^rst-8bbc2c20d25b35b6

### Light Linking

Section anchor. ^rst-de7aa40a4458dc0c

Limit light influence to specified objects, with [Light Linking](../../lights/light_linking.md#^rst-ab43820c4f791bde).

**Receiver Collection**
Collection of objects that will receive light emitted from the object.

### Shadow Linking

Section anchor. ^rst-94a5297f42b840e2

Limit shadows to specified objects, with [Light Linking](../../lights/light_linking.md#^rst-ab43820c4f791bde).

**Shadow Blocker Collection**
Collection of objects that will act as shadow blockers for light emitted from the object.

### Shadow Terminator

Section anchor. ^rst-5c494c67e6090501

The Shadow Terminator settings help reduce artifacts that appear along the edges
of low-poly or smoothly shaded objects, especially when using bump mapping.
These artifacts occur when shading normals deviate from the actual geometry,
causing abrupt shadow breaks.

Reference anchor: `bpy.types.Object.shadow_terminator_normal_offset`. ^rst-1d7551d00a93513b

**Normal Offset**
Shifts the shadow position along the shading normal to minimize visible artifacts.
The offset is measured in object space and is strongest at glancing angles to the light.
A value of zero disables the bias.
Increase this value if shadow breaks are visible, but avoid excessive values to prevent light leaks.
The amount of faces affected by the bias is controlled by the *Geometry Offset*:

Reference anchor: `bpy.types.Object.shadow_terminator_geometry_offset`. ^rst-81a31e9590097d23

**Geometry Offset**
Controls how many faces are affected by the normal offset.
A value of zero only affects faces at grazing angles; 1.0 affects all faces.
Use higher values if artifacts persist, but too much offset can distort shadows, especially with bump mapping.

## Visibility

Section anchor. ^rst-c1e7baede89b7a72

**UI reference**
:Panel:     **Object Properties → Visibility**
### Ray Visibility

Section anchor. ^rst-c198aeafe22dc804

Objects can be set to be invisible to particular ray types.
This can be used, for example, to make an emitting mesh invisible to camera rays.
For instanced objects, visibility is inherited; if the parent object is hidden for some ray types,
the children will be hidden for these too.

In terms of performance, using these options is more efficient that using a shader node setup
that achieves the same effect.

Reference anchor: `bpy.types.Object.visible_camera`. ^rst-a057f7c21485ecae

**Camera**
Makes the object visible to the [Camera](../../cameras.md);
this includes the viewport's perspective in viewport rendering.

Reference anchor: `bpy.types.Object.visible_shadow`. ^rst-0de1ab14145a9e9e

**Shadow**
Enables the object to cast shadows. The object will not be capture inside the shadow maps.

Reference anchor: `bpy.types.Object.visible_raycast`. ^rst-b700ee664b6dbe18

**Raycast**
Controls whether the object can be intersected by ray cast rays during rendering.

Disabling this option excludes the object from features that rely on ray
casting, such as the [Raycast](../../shader_nodes/input/raycast.md) shader node.

Objects using *Blended* materials are always excluded from ray cast visibility.

### Light Probes

Section anchor. ^rst-bee2627c98021377

Objects can be set to not be captured by certain [light probe](../light_probes/index.md).
This can be used, for example, to avoid animated object being recorded into static light probes.
For instanced objects, visibility is inherited; if the parent object is hidden for some ray types,
the children will be hidden for these too.

Reference anchor: `bpy.types.Object.hide_probe_volume`. ^rst-1db059fc4e1207c3

**Volume**
Makes the object visible during light probe volumes [baking](../light_probes/volume.md#^rst-209dc11916ccb457).

Reference anchor: `bpy.types.Object.hide_probe_sphere`. ^rst-3e5ec40a624d19d8

**Sphere**
Makes the object visible during light probe sphere capture.

Reference anchor: `bpy.types.Object.hide_probe_plane`. ^rst-057b9bf92c5fc23a

**Plane**
Makes the object visible during light probe plane capture.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/object_settings/object_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/object_settings/object_data.html)
