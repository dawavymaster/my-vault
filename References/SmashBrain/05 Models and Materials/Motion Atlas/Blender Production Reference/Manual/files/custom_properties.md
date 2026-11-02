---
title: "Custom Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/custom_properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `files-data_blocks-custom-properties`. ^rst-180c031bb6ccd1fb

Reference anchor: `bpy.types.bpy_struct`. ^rst-48222ae7e9b470d7

Reference anchor: `bpy.ops.wm.properties`. ^rst-ea88ba8166a29377

# Custom Properties

Section anchor. ^rst-58bde147dbd5a415

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_data-blocks_add.png).
> Figure option: :align: right
Custom Properties panel.

Custom properties are a way to store your own data in Blender's data-blocks. It can be used for rigging
(where bones and objects can have custom properties driving other properties), and Python scripts,
where it's common to define new settings not available in Blender. It is also possible to access
custom properties from materials via the [Attribute Node](../render/shader_nodes/input/attribute.md).

Only certain data supports custom properties such as:

- All [data-blocks types](data_blocks.md#^rst-f5ffaa2abf71128f).
- Bones, pose bones, and edit bones.
- Sequence strips.

To add a custom property, search for the *Custom Properties* panel,
found at the bottom of most [Properties](../editors/properties_editor.md) or Sidebar region, and click *New*.
Properties can be removed from the same location with the delete icon.
Once properties are added they can be configured via the edit icon to work for a particular use case;
see [Editing Properties](custom_properties.md#^rst-5dd6ef67e779d176) for more information.

Reference anchor: `bpy.ops.wm.properties_edit`. ^rst-c2bf332d48b1b8d4

## Editing Properties

Section anchor. ^rst-5dd6ef67e779d176

### User Interface

Section anchor. ^rst-8c88b88ddce2ef7d

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_data-blocks_edit.png).
> Figure option: :align: right
Custom Properties edit pop-up.

Custom properties can be edited using the panel available for data types that support it.
Editing the properties allows you to configure things such as default values,
ranges, and even add a custom tooltip.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst#L51).

**Type**
The data type of the property; different data types have can only have specific data properties.

- :Float: A numeric value with decimals e.g. 3.141, 5.0, or 6.125.
**:Float Array:**
A collection of multiple float data types e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst) .
This data type can also be used for data that can be represented as a float array such as colors.
These special float arrays can be set in the *Subtype* selector.
- :Integer: A numeric value without any decimals e.g. 1, 2, 3, or 4.
- :Integer Array: A collection of multiple integer data types e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst) .
- :Boolean: A data type that has two possible values e.g. `True` or `False`.
- :Boolean Array: A collection of boolean values e.g. [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst)
- :String: A sequence of characters such as "Some Text".
- :Data-Block: A reference to a Blender object, see [Data-Blocks](data_blocks.md).
- :Python: Edit a Python data type directly, used for unsupported data types.

**Array Length**
The number of elements in the array.
Note that if the array length is greater than 7 you cannot directly edit its elements,
you must press *Edit Value* to edit the elements of the array.

**Property Name**
The text that is displayed to the left of the value.
This name is also used to access the property via Python.

**Default Value**
This sets the default value of the property used by the
[Reset to Default Value](../interface/controls/buttons/menus.md#^rst-a1a744f9d31ef7fa) operator.

**Warning**
Default values are used as the basis of [NLA blending](../editors/nla/sidebar.md#^rst-789e2b3f36c8e642),
and a nonsensical default (e.g. 0 for a property used for scaling) on a property intended for
being keyframed is likely to cause issues.

**Min, Max**
The minimum/maximum value the custom property can take.

**Library Overridable**
Allow the property to be [overridden](linked_libraries/library_overrides.md)
when the data-block is linked.

**Soft Limits**
Enables limits that the *Property Value* slider can be adjusted to
without having to input the value numerically.

**Soft Min, Max**
The minimum/maximum value for the soft limit.

**Step**
A multiplier to control how much the data type is incremented at a time.
The internal step size for floats is 0.01, so a *Step* value of 5 will
increment at a rate of 0.05 and a *Step* value of 100 will increment by 1.0.
For integers the internal step size is 1.

**Precision**
The number of digits after the decimal to display in the user interface for float data types.

**Subtype**
Specifies the type of data the property contains, which affects how it appears in the user interface.
This option is only available for float properties and has different options for regular floats and float arrays.
Note, the unit often depends on the [Scene Units](../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

For regular floats:

- :Plain Data: Data values do not have any special behavior.
- :Pixel: A measure digital image resolution.
- :Percentage: The displayed value is a percentage, typically you will want the Min and Max values to be 0 and 100.
- :Factor: A percentage between an upper and lower bound which typical have a numerical significance.
- :Angle: A measure between intersecting lines.
- :Time: Time specified in seconds.
- :Distance: Measure of space between items.
- :Power: Work as a factor of time, measured in watts. This is used in Blender to measure light intensity.
- :Temperature: Intensity of heat present.
**:Wavelength:**
The distance between cycles of a wave measured in millimeters (mm),
micrometers (µm), nanometers (nm), or picometers (pm).

For float arrays:

- :Plain Data: Data values do not have any special behavior.
- :Linear Color: Color in linear color space.
- :Gamma-Corrected Color: Color in gamma corrected color space.
- :Euler Angles: [Euler Rotation](../glossary/index.md#^rst-7ffc3d2d8463bb51) angles.
- :Quaternion Angles: [Quaternion Rotation](../glossary/index.md#^rst-810e7357cabe281f) angles.

**Note**
For either of the color subtypes to work as expected the *Property Value* must be a vector
with three or four values depending on the availability of an [Alpha Channel](../glossary/index.md#^rst-d714d34d3fc1b4f7).

**ID Type **Data-Block****
The ID-block type. For example: Key, Image, Object, Material.
See [data-system-datablock-types](data_blocks.md#^rst-f5ffaa2abf71128f) for a full list.

**Description**
Allows you to write a custom [Tooltip](../getting_started/help.md) for your property.

### Python Access

Section anchor. ^rst-574ee23c9d1e4bfb

Custom properties can be accessed in a similar way to
[dictionaries ](https://docs.python.org/3/tutorial/datastructures.html#dictionaries),
with the constraints that keys can only be strings,
and values can only be strings, numbers, arrays of such, or nested properties.

See the [API documentation ](https://docs.blender.org/api/current/info_quickstart.html#custom-properties)
for details.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/custom_properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/custom_properties.html)
