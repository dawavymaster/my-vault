---
title: "Drivers Panel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/drivers/drivers_panel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Drivers Panel

Section anchor. ^rst-8218616dbd808e48

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_panel.png).
> Figure option: :align: right
Edit Driver popover.

**UI reference**
:Editor:    Graph editor
:Mode:      Drivers
:Panel:     **Sidebar region → Drivers**
:Shortcut:  **N**
**UI reference**
:Menu:      **Context menu → Edit Driver**
:Shortcut:  **Ctrl-D**
This panel is visible in Sidebar of the [Drivers Editor](../../editors/drivers_editor.md)
or as a popover when adding a driver to a property.

It shows the property that is being driven, followed by a series of settings
that determine how the driver works.

## Driver Settings

Section anchor. ^rst-ac1f76047a2a9500

Reference anchor: `bpy.types.Driver.type`. ^rst-76ae89c150c73ca6

### Type

Section anchor. ^rst-b65e09dc205bf756

There are two categories of drivers:

- **Built-in functions** (*Average*, *Sum*, *Min* and *Max*)

The driven property will have the value of the average, sum, lowest or highest (respectively)
of the values of the referenced *Driver Variables*.
If there is only one driver variable, these functions will yield the same result.

- **Custom** (*Scripted Expression*).

An arbitrary Python expression that can refer to the *Driver Variables* by name. See [Expressions](drivers_panel.md#^rst-aa7d0fdb9ccf750d).

### Driver Value

Section anchor. ^rst-435390b7cca6fedf

The current result of the driver setup. Useful for debug purposes.

### Variables

Section anchor. ^rst-858264dfc67ec7c6

See [Driver Variables](drivers_panel.md#^rst-dc0b9c98c2daac6a).

### Update Dependencies

Section anchor. ^rst-def311ecd915c53d

Forces an update for the Driver Value dependencies.

### Show in Drivers Editor

Section anchor. ^rst-765be65d7989b6e1

Opens the fully featured [Drivers Editor](../../editors/drivers_editor.md).
This button only appears in the popover version of the Drivers panel.

Reference anchor: `drivers-variables`. ^rst-b115c8ad88f39059

Reference anchor: `bpy.types.DriverTarget`. ^rst-70ce23d1f57d3995

## Driver Variables

Section anchor. ^rst-dc0b9c98c2daac6a

Variables are references to properties, transformation channels, or the result of a comparison
between transformations of two objects.

Drivers should access object data via *Driver Variables*, rather than direct references in the Python expression,
in order for dependencies to be correctly tracked.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_add-variable.png).
> Figure option: :align: right
Add, Copy, Paste buttons.

**Add Input Variable**
Adds a new Driver Variable.

Reference anchor: `bpy.ops.graph.driver_variables_copy`. ^rst-89f755f03eabd496

Reference anchor: `bpy.ops.graph.driver_variables_paste`. ^rst-30c7c97b029d938e

**Copy/Paste Variables**
Copies the current variable list so it can be pasted into another driver's variable list.

Reference anchor: `bpy.types.DriverVariable.name`. ^rst-eb691315c393e575

**Name**
Name for use in scripted expressions.
The name must start with a letter, and only contain letters, digits, or underscores.

Reference anchor: `bpy.types.DriverVariable.type`. ^rst-52ee9c824b705065

**Variable Type**
The type of variable to use.

**Single Property**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_single-property.png).
> Figure option: :align: right
> Figure option: :width: 200px
Retrieves the value of an RNA property, specified by a data-block reference and a path string.

In case of transform properties, this will return the exact value of the UI property,
while Transform Channel will take parenting and/or constraints into account as needed.

See also [files-data_blocks-custom-properties](../../files/custom_properties.md#^rst-180c031bb6ccd1fb).

**ID Type**
The ID-block type. For example: Key, Image, Object, Material.
**ID**
The ID of the ID-block type. For example: "Material.001".
**RNA Path**
The RNA name of the property, based on a subset of Python attribute access syntax.
For example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) for the X location animation channel
value (before parenting or constraints), or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) for a custom property.
**Fallback**
If enabled, allows specifying a fallback value to use as the variable value if the RNA Path cannot
be resolved, instead of causing a driver evaluation failure. For more info see
[Context Property](drivers_panel.md#^rst-52ee9c824b705065) below.

**Tip**
The easiest way to create a variable of this type is to use
the [Copy As New Driver](usage.md#^rst-b1da72741e0aed9d)
context menu option of the input property, and paste the result
into the driver via [Paste Driver Variables](drivers_panel.md#^rst-b115c8ad88f39059).

**Transform Channel**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_transform-channel2.png).
> Figure option: :align: right
> Figure option: :width: 200px
Retrieves the value of a Transform channel from an object or bone.

**ID**
ID of the object. For example: Cube, Armature, Camera.
**Bone**
For armatures, the name of the Armature bone. For example: "Bone", "Bone.002", "Arm.r".
**Type**
For example, X Location, X Rotation, X Scale.

The *Average Scale* option retrieves the combined scale value,
computed as the cubic root of the total change in volume.
Unlike *X/Y/Z Scale*, this value can be negative if the object is flipped by negative scaling.
**Mode (Rotation)**
For rotation channels, specifies the type of rotation data to use, including
different explicit [Euler](../../glossary/index.md#^rst-494d7d2b51944dab) orders. Defaults to using the Euler order of
the target. See [Rotation Channel Modes](drivers_panel.md#^rst-3504b7f6fc143db2).
**Space**
World Space, Transform Space, Local Space.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_rotational-difference.png).
> Figure option: :align: right
> Figure option: :width: 200px
**Rotational Difference**
Provides the value of the rotational difference between two objects or bones, in radians.

**Bone**
For armatures, the name of the Armature bone. For example: "Bone", "Bone.002", "Arm.r".

**Distance**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_distance.png).
> Figure option: :align: right
> Figure option: :width: 200px
Provides the value of the distance between two objects or bones.

**Bone**
For armatures, the name of the Armature bone. For example: "Bone", "Bone.002", "Arm.r".

**Space**
World Space, Transform Space, Local Space.

**Context Property**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_context-property.png).
> Figure option: :align: right
> Figure option: :width: 200px
Provides the value of a property that is implicitly referring to either a scene
or a view layer of the currently evaluating animation system.
This is a weak reference which does not lead to the scene or view layer
referenced from the driver to be linked when linking animation data.

An example when such properties comes in play is referring to a transformation
of the active camera. It is possible to set up a driver in a character file,
and make the driver use the set camera when the character is linked into a set.

**Context**
Active Scene, Active View Layer.

**RNA Path**
The RNA name of the property, based on a subset of Python attribute access syntax.
For example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) for the camera X location animation
channel value (before parenting or constraints), or [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) for a custom property.

**Fallback**
If enabled, allows specifying a fallback value to use as the variable value if the RNA Path cannot
be resolved, instead of causing a driver evaluation failure.

This feature can be very useful for making drivers more robust when implementing scene-global options
using custom properties. When the object is linked into a different scene, these custom properties may
not exist there, and the fallbacks can be used to provide sensible default values.

Fallbacks can also be used to [emulate](workflow_examples.md#^rst-5a2468abeee0645c)
the lookup behavior of the View Layer mode of the material
[Attribute Node](../../render/shader_nodes/input/attribute.md).

**Tip**
Although the values of the x/y/z animation channels for the camera location can be accessed
via [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst), retrieving its world space location and orientation after parenting
and constraints currently requires using `camera.matrix_world`. This property can be understood
easily by viewing the matrix as an array of four vectors in *World* space:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) is the *Screen Right* direction vector (camera local X).
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) is the *Screen Up* direction vector (camera local Y).
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) is the **opposite** of the direction the camera is pointing.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) is the *location* of the camera.

**Value**
Shows the value of the variable.

Reference anchor: `drivers-variables-rotation-modes`. ^rst-1e34e9b63ac1928c

### Rotation Channel Modes

Section anchor. ^rst-3504b7f6fc143db2

Rotation Transform Channels support a number of operation modes, including:

**Auto Euler**
Uses the [Euler](../../glossary/index.md#^rst-494d7d2b51944dab) order of the target to decompose rotation into channels.
**XYZ Euler, ...**
Explicitly specifies the [Euler](../../glossary/index.md#^rst-494d7d2b51944dab) rotation order to use.
**Quaternion**
Provides the [Quaternion](../../glossary/index.md#^rst-84e3bf87d14aad72) representation of the rotation.
**Swing and X/Y/Z Twist**
Decomposes the rotation into two parts: a [Swing](../../glossary/index.md#^rst-265c0ca9a5c2daed) rotation that aims the specified
axis in its final direction, followed by a [Twist](../../glossary/index.md#^rst-265c0ca9a5c2daed) rotation around that axis.
This is often necessary for driving corrective [Shape Keys](../shape_keys/index.md)
and bones for organic joint rotation.

This decomposition is often produced in rigs by using a helper bone with
a [Damped Track Constraint](../constraints/tracking/damped_track.md)
to extract the swing part, and its child with
[Copy Transforms](../constraints/transform/copy_transforms.md)
to extract the twist component.

The channels values for *Swing and Y Twist* are:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_drivers-panel_angle-curve.png).
> Figure option: :align: right
Falloff curves for weighted angles.

**Y Rotation**
True angle of the twist rotation.
**W Rotation**
True angle of the swing rotation, independent of its direction.
**X Rotation, Z Rotation**
Weighted angles that represent the amount of swing around the X/Z axis.

The magnitude of the angle equals *W Rotation* when the rotation is purely around
that axis, and fades out to zero as the direction changes toward the other axis,
following the falloff curves from the graph on the right.

Mathematically, the swing angles are computed from quaternion components,
using $2 \arccos(w)$ for *W* and $2 \arcsin(x)$ etc. for the others.
The component of the swing rotation that corresponds to the twist axis is always 0,
and is replaced by the twist angle.

## Expressions

Section anchor. ^rst-aa7d0fdb9ccf750d

Reference anchor: `bpy.types.Driver.expression`. ^rst-a0bbf38fb7b2df9b

**Expression**
A text field where you can enter an arbitrary Python expression that refers to
*Driver Variables* by their names.

The expression has access to a set of standard constants and math functions from `math`,
`bl_math` and other modules, provided in the *Driver Namespace*. For an example of adding
a custom function to the namespace, see the [driver namespace example](workflow_examples.md#^rst-2ed16e4572ef2863).

For performance reasons it is best to use the [Simple Expressions](drivers_panel.md#^rst-7b0f1653ece5cf86) subset as much as possible.

Reference anchor: `bpy.types.Driver.use_self`. ^rst-9643102493834224

**Use Self**
If this option is enabled, the variable `self` can be used for drivers to reference their own data.
Useful for objects and bones to avoid having to create a *Driver Variable* pointing to itself.

Example: [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) applied to the Y rotation property of the same object
will make the object tumble when moving.

Note that dependencies for properties accessed via `self` may not be fully tracked.

Reference anchor: `drivers-simple-expressions`. ^rst-a87b717ce93e51a6

### Simple Expressions

Section anchor. ^rst-7b0f1653ece5cf86

Blender can evaluate a useful subset of Python driver expressions directly,
which significantly improves performance, especially on multi-core systems.
To take advantage of this, the driver expression must only use the following features:

**Variable Names**
Use only ASCII characters.
**Literals**
Floating-point and decimal integer.
**Globals**
`frame`
**Constants**
`pi`, `True`, `False`
**Operators**
`+`, `-`, `*`, `/`,
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst), [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst), `<`, [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst), `>`, [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst),
`and`, `or`, `not`, conditional operator/ ternary if
**Standard Functions**
`min`, `max`, `radians`, `degrees`,
`abs`, `fabs`, `floor`, `ceil`, `trunc`, `round`, `int`,
`sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `atan2`,
`exp`, `log`, `sqrt`, `pow`, `fmod`
**Blender Provided Functions**
`lerp`, `clamp`, `smoothstep`

Simple expressions are evaluated even when Python script execution is disabled.

When an expression outside of this subset is used, Blender displays a "Slow Python expression"
warning. However, as long as the majority of drivers use simple expressions, using a complex
expression in select few is OK.

**See also**
- [Extending Blender with Python](../../advanced/scripting/index.md#^rst-bcd1596da9e7cfee).

- [Python ](https://www.python.org) and its [documentation ](https://docs.python.org/3/).
- [functions.wolfram.com ](https://functions.wolfram.com/).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/drivers_panel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/drivers/drivers_panel.html)
