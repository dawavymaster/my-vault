---
title: "Object Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/object_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/object_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/object_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Object Data

Section anchor. ^rst-cd4cec1a81ac5ed5

These panels can be found in the *Data* tab of the [Properties Editor](../../../editors/properties_editor.md)
editor after selecting a mesh object.

**Mesh data-block**
The [Data-Block Menu](../../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) at the top can be used to make the object point
to different mesh [object data](../../../scene_layout/object/introduction.md).

## Vertex Groups

Section anchor. ^rst-6c65e4e4eb0a0373

Vertex groups can be used to assign a group or weighted group to some operator.
An object can have several weight groups and can be assigned in
[Weight Paint](vertex_groups/vertex_groups.md) mode,
or in [Edit Mode](vertex_groups/assigning_vertex_group.md) via this panel.

See [Vertex Groups](vertex_groups/introduction.md) for more information.

## Shape Keys

Section anchor. ^rst-33feb5be1dc7473a

Shape Keys can be used to transform one shape into another.
See [Shape Keys Panel](../../../animation/shape_keys/shape_keys_panel.md) for more information.

## UV Maps

Section anchor. ^rst-abf584b73207bc86

UV Maps are used to map a 3D object onto a 2D plane that determines where a texture appears on the 3D object.
Different UV Maps can be used for different textures. For more information see [uv-maps-panel](../uv/uv_texture_spaces.md#^rst-0192a80ca8874779).

Reference anchor: `bpy.ops.geometry.color_attribute_remove`. ^rst-0c30dc5c2d525b28

Reference anchor: `bpy.ops.geometry.color_attribute_render_set`. ^rst-39240f71b4f8598d

Reference anchor: `modeling-meshes-properties-object_data-color-attributes`. ^rst-904ff75ba84da61f

## Color Attributes

Section anchor. ^rst-40e7ef4f8b27ec61

Color data can be applied directly to an object's vertices rather than using a texture or a material.
There are two modes to paint color attributes in.
Use [Vertex Paint](../../../sculpt_paint/vertex_paint/index.md) mode to paint per face corner
by enabling the paint mask in the header.
This is useful to achieve sharp edges in the color attribute on low-poly assets.
Alternatively use Sculpt mode to paint on a much higher vertex count.

Reference anchor: `bpy.ops.geometry.color_attribute_add`. ^rst-3cef35e3fae70520

### Creating a New Color Attribute

Section anchor. ^rst-370ed0da6346d35a

To create a new Color Attribute select the plus icon next to the list of attributes.
This action will open a pop-up with the following information.

**Name**
The name of the Color Attribute which can be referenced elsewhere in Blender.
**Domain**
The associated part of the geometry that stores the attribute.
See [attribute-domains](../../geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) for more information.

- :Vertex: Color Attributes are stored per each vertex.
- :Face Corner: Color Attributes are stored per each corner of a face.
**Data Type**
The data type to represent colors internally.

- :Color: RGBA color with floating-point precision.
- :Byte Color: RGBA color with 8-bit precision.
**Color**
The default color to fill for every element in the domain.

### Color Attribute Specials

Section anchor. ^rst-1cc4342976545744

These are operators that are available in the menu to the right of the attribute list.

Reference anchor: `bpy.ops.geometry.color_attribute_duplicate`. ^rst-c865562733cf15a7

**Duplicate Color Attribute**
Creates a copy of the active color attribute in the list.

Reference anchor: `bpy.ops.geometry.color_attribute_convert`. ^rst-9a37a1914bceeed9

**Convert Color Attribute**
Changes how the color attribute is stored.

**Domain**
The associated part of the geometry that stores the attribute.
See [attribute-domains](../../geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb) for more information.

- :Vertex: Color Attributes are stored per each vertex.
- :Face Corner: Color Attributes are stored per each corner of a face.
**Data Type**
The data type to represent colors internally.

- :Color: RGBA color with floating-point precision.
- :Byte Color: RGBA color with 8-bit precision.

Reference anchor: `bpy.types.AttributeGroup`. ^rst-c2d4c5ba65a80ee6

## Attributes

Section anchor. ^rst-ca6b07a07b1a00de

An attribute is data stored per mesh element. Every attribute has a data type, domain and name.
This panel only lists custom attributes which excludes all the built-in attributes like `position` and
other attributes like vertex groups.

See [Attributes Reference](../../geometry_nodes/attributes_reference.md) for more information.

## Texture Space

Section anchor. ^rst-daaca1f857bd871b

Each object can have an automatically generated UV map, these maps can be adjusted here.

See [Generated UV Properties](../uv/uv_texture_spaces.md#^rst-33edc8427b63cd90) for more information.

## Remesh

Section anchor. ^rst-a1142e7f4cf8e8e3

Mesh objects, in particular meshes that have been modeled to represent organic objects,
often have geometry that is not particularly uniform.
This can cause problems if the object needs to be [rigged](../../../animation/introduction.md#^rst-db4d48155dc82dce)
or just needs simpler geometry for workflows such as 3D printing.
Remeshing is a technique that rebuilds the geometry with a more uniform topology.
Remeshing can either add or remove the amount of topology depending on the defined resolution.
Remeshing is especially useful for [sculpting](../../../sculpt_paint/sculpting/index.md),
to generate better topology after blocking out the initial shape.

See [Remeshing](../retopology.md) for more information.

## Geometry Data

Section anchor. ^rst-7941d3e0e3528d81

Mesh objects can have different types of custom data attached to them.
This data is mostly used internally and can be exported by some [exporters](../../../files/import_export/index.md).
See [Geometry Data](custom_data.md) for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/object_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/object_data.html)
