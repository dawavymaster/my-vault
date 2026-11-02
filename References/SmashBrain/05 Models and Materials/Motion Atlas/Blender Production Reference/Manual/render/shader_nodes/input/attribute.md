---
title: "Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeAttribute`. ^rst-480a82e4c69fb7ba

# Attribute Node

Section anchor. ^rst-52a9238002ffe442

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Attribute Node.
The *Attribute* node allows you to retrieve attributes attached to an object or mesh.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

This node has no inputs.

## Properties

Section anchor. ^rst-c32992d1d0b667b0

**Attribute Type**
Specifies the type of the attribute.
The property value must be an integer, float, boolean, or a vector of 1 to 4 floats or ints; properties of other
types are ignored. If a suitable property is not found, all sockets of the node, including *Alpha*, output 0.

**:Geometry:**
The attribute is associated with the geometry of the object, and its value varies from
vertex to vertex, or within the volume of the object.

Most geometry attributes are directly accessible through the various input nodes, except for these:

**Ocean Foam**
Gives a scalar defining where foam might appear when using
an [Ocean Modifier](../../../modeling/modifiers/physics/ocean.md).
This depends on the name you give this property.

**See also**
For a full list of options see [This Thread ](https://blender.stackexchange.com/questions/14262#14267)
on the Blender Stack Exchange.
**:Object:**
The attribute name specifies a [custom property](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb) name,
or an RNA path to a built-in property (like the single property [driver variables](../../../animation/drivers/drivers_panel.md#^rst-b115c8ad88f39059)).

The values of attributes of this type are defined once per object. The name or path is looked up
first in the object data-block, followed by the mesh data-block if not found.
Custom properties have priority over built-in ones.

**Tip**
The `color` attribute will output the value of the Color field in
the [Viewport Display](../../workbench/display_settings.md#^rst-6b4201eff5020ebe) panel of
the object, unless overridden by a custom property.
**:Instancer:**
Similar to *Object*, but the attribute is looked up in the instancer particle system settings,
followed by [Geometry Node instance](../../../modeling/geometry_nodes/instances.md) attributes
(searching from the innermost instancing layer to outer ones), and finally in the instancer object.
If the current object is not instanced, or the property is not found, it falls back to the *Object* mode.

**Warning**
Currently only up to 4 layers of Geometry Node instancing are searched.
**:View Layer:**
The attribute is looked up in the current [View Layer](../../layers/introduction.md),
[Scene](../../../scene_layout/scene/introduction.md) and [World](../../lights/world.md), using the same lookup
logic as *Object*, and likewise producing all zero outputs including *Alpha* if not found. Attributes of this
type have the same uniform value throughout the whole Render Layer.

**Tip**
This gives access to a number of useful built-in properties, for example:

**`color` or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/attribute.rst)**
Outputs the value of the [Color](../../lights/world.md#^rst-05fd170eed464c1c) field in the Viewport Display
panel of the World properties.
**`render.resolution_x`, `render.resolution_y`**
Outputs the current [rendering resolution](../../output/properties/format.md).
**`camera.data.angle_x`, `camera.data.angle_y`,**
Outputs the effective field of view of the active [Camera](../../cameras.md).

**See also**
An alternative method to access the same set of properties is to use driver
[Context Properties](../../../animation/drivers/drivers_panel.md#^rst-52ee9c824b705065),
possibly with a [manually emulated](../../../animation/drivers/workflow_examples.md#^rst-5a2468abeee0645c) lookup fallback chain.
- :Light: **EEVEE Only**
The attribute name specifies a [custom property](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb)
name from the evaluated *Light*.

The name or path is looked up first in the object data-block, followed by the light data-block if not found.

**These built-ins are also available:**
    - `is_sun`, `is_area`, `is_point`, `is_spot`:
Boolean flags (1.0 or 0.0) indicating the Light [type](../../lights/light_object.md#^rst-90e4e0cf3f79c333).
    - `cutoff_distance`: The distance at which light attenuation reaches 0,
respecting the light's [Custom Distance](../../eevee/light_settings.md#^rst-6689fbe0841a0de9) setting.

**Note**
When reading Light attributes, this node must be used alongside
[Light Accumulation](../shader/light_accumulation.md#^rst-c030867673522fd7).

**Name**
The name of the attribute to retrieve.

## Outputs

Section anchor. ^rst-569f5b368dbe3106

**Color**
RGB color interpolated from the attribute.
**Vector**
XYZ vector interpolated from the attribute.
**Factor**
Scalar value interpolated from the attribute.
**Alpha**
Alpha channel of the attribute, when available. If the attribute has no alpha channel, generally defaults to 1.

**Warning**
Currently, only *View Layer* attributes are supported in shaders used for the [World](../../lights/world.md)
or [Light Objects](../../lights/light_object.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/attribute.html)
