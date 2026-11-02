---
title: "Workflow & Examples"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/drivers/workflow_examples.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Workflow & Examples

Section anchor. ^rst-d31f2b6d2a94adbd

Simple Drivers can be configured from the pop-over that appears when adding a new Driver.
When adding multiple Drivers or for more advanced configurations,
it is useful to have open the [Drivers Editor](../../editors/drivers_editor.md).

## Transform Driver

Section anchor. ^rst-0d39c71d5f60b697

Control a property with an object's transform.
In this example, the Y rotation of Object 2 will be driven by the X position of Object 1.
Starting from a simple setup with two objects:

1. Add a Driver to the *Rotation Y* property of the second object via the context menu or with **Ctrl-D**.

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_transform-driver-1.png).
1. Open the *Drivers Editor* and select the *Y Euler Rotation* property in the channels region.
1. Open the Sidebar region and select the *Drivers* tab.
1. Configure the driver to be the *Averaged Value* of a *Transform Channel* of the first object.

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_transform-driver-2.png).
1. Experiment with moving the first object and notice how it affects the Y rotation of the second object.

## Scripted Expression - Orbit a Point

Section anchor. ^rst-95a9b14a1cf58128

Orbit an object's position around a point with a custom *Scripted Expression*.
The object's position will change when scrubbing the timeline.
Using trigonometry, circular motion can be defined in 2D using the sine and cosine functions.
(See [Unit Circle ](https://en.wikipedia.org/wiki/Unit_circle).)
In this example, the current frame is used as the variable that induces the motion.
`frame` is a [Simple Expression](drivers_panel.md#^rst-a87b717ce93e51a6) that corresponds to
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_object-rotation.png).
1. Add a driver to the X Location property.

    1. Set the *Driver Type* to *Scripted Expression*.
    1. Add the expression [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst), where:

        - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) : is the current frame of the animation, divided by 8 to slow the orbit down.
        - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) : multiplies the result of [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) by 4 for a bigger circle.
        - [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) : is used to control the offset to the orbit center point.

1. Add a driver to the Y Location property with the expression [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst).
1. Scrub the timeline to see the effect.
    Experiment with the variables to control the size and center of the orbit.

Reference anchor: `driver-namespace`. ^rst-2ed16e4572ef2863

## Custom Function - Square Value

Section anchor. ^rst-66df32cc9018bb12

Create a custom function to get the square of a value (i.e. *value*\ <sup>2</sup>).
Adding the function to the *Driver Namespace* allows it to be used from driver expressions.
The *Driver Namespace* has a list of built-in functions for use in driver expressions,
as well as constants such as π and e.
These can be inspected via the Python Console:
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst#L68).

To add a new function to the *Driver Namespace*, the function itself needs to be implemented
and then added to the [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst).

1. Add the following to the Text Editor inside Blender and press *Run Script*. :
> **Import omission — indented-literal-example.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst#L81).

1. Add a driver with a *Scripted Expression* such as [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst).
1. Observe the effect when scrubbing the timeline.

There are more custom function examples available in Blender's Text Editor
**Templates → Python → Driver Functions**.
Since [Simple Expressions](drivers_panel.md#^rst-a87b717ce93e51a6) cannot access
custom functions, using them only makes sense for complex computations.

**Warning**
Trying to replace built-in entries of the driver namespace may result in undefined behavior.

Reference anchor: `driver-attribute-node-emulation`. ^rst-5a2468abeee0645c

## View Layer Attribute Lookup

Section anchor. ^rst-0ab51a4db5d18246

The material [Attribute Node](../../render/shader_nodes/input/attribute.md) in the View Layer mode
automatically searches for the attribute property in multiple locations. This, for example, can allow
setting a certain value of the custom attribute at the [Scene](../../scene_layout/scene/introduction.md)
or [World](../../render/lights/world.md) level, and then overriding it
differently for one [View Layer](../../render/layers/introduction.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_attribute-lookup.png).
> Figure option: :width: 200px
> Figure option: :align: right
Context Properties of drivers don't implement this behavior, so if necessary it has to be manually
emulated via fallback values and a conditional expression (conditions are
[Simple Expressions](drivers_panel.md#^rst-a87b717ce93e51a6)).

For an attribute named `attr`, the node tries the following six RNA path lookups in order:

- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) in the active View Layer (custom property).
- `attr` in the active View Layer (built-in property).
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) in the active Scene.
- `attr` in the active Scene.
- [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) in the active Scene.
- `world.attr` in the active Scene.

Depending on the specific property it may be sufficient to check only a subset of these locations.
For example, the image on the right shows how to access an attribute that is known to definitely be
a custom property with a color value.

Driver variables accessing locations that are not final in the lookup chain should use fallback values that are
invalid for the attribute (e.g. negative color values), which can then be checked by the conditional expression.
The final variable should fallback to a valid default value to be used when the property is not set at all.

Reference anchor: `shapekey-driver-example`. ^rst-b6c9b99c54a59231

## Shape Key Drivers

Section anchor. ^rst-07a82dd0e367e024

### Improved Mesh Deformation

Section anchor. ^rst-fd644a1f0a9e1470

Fix intersection problems that happen when using armatures and weight painting, especially at joints.
Shape keys can also be used to tweak and refine a rig, for example to suggest muscle formations.
In this example, a shape key is used to improve the deformation at the elbow of a rudimentary arm.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_shape-key-improved-deformation.png).
Left: Skeletal mesh deformation without correction.
Right: Corrective shape key applied

**Setup**
1. Add a mesh (in this example, a cylinder with loop cuts).
1. Add an armature with a chain of bones.
1. Skin the mesh to the armature using weight painting.

(Note: to parent the mesh to the armature: select the mesh first,
then the armature and use **Ctrl-P** to parent with auto weights.)

Experiment with posing the armature and observe the deformation at the joint.
To fix intersection problems or angles that look unsatisfactory,
you can associate a [Shape Key](../shape_keys/index.md) with a pose.

**Shape Key**
1. Pose the armature such that the problems are visible.
    Be sure to cover the extreme poses that you want to support for the rig.
1. With the mesh selected, add a new *Shape Key* in addition to the *Basis* key.
    **Properties → Mesh tab → Shape Keys**
1. In order to author the shape key on top of the armature deformation,
    enable both *Edit Mode Display* and *Cage Editing* in the Armature modifier.
    **Properties → Modifiers tab → Armature Modifier → Header**
1. Enter Edit Mode and select the new shape key in the properties panel.
    Adjust the vertices as desired.
    Select the *Basis* key to toggle between the original mesh and your edits.
    (Note: be careful to apply edits only to your shape and not to
    the original mesh or other existing keys.)

Once you are satisfied with how the deformation looks for the problematic pose,
you'll need to configure a driver to activate the shape smoothly when entering that position.

**Driver**
1. Add a driver to the *Value* of the shape key you've created.
1. Open the Drivers Editor and select the driver.

**Method 1 -- Direct mapping to a bone rotation value**
A simple way to configure the driver is with a direct correspondence of
the value of a bone's rotation channel to the shape key activation *Value*.
This method has the disadvantage of relying on a single channel of a bone's
rotation which might be insufficient to precisely express the condition
under which the shape key should be activated.

1. In the Drivers tab, select the *Averaged Value* of the rotation of
    the bone you are posing.

    Understand the rotation axis that you are interested in by enabling axes display
    in the armature or by observing the bone's transform values in the Properties.

    Select the rotation channel and set it to local, meaning, the bone's
    rotation value relative to its parent bone.

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_shape-key-method1.png).
1. Manually set points in the driver curve by selecting a handle and
    dragging it or inserting values in the *F-Curve* tab.
    The Y axis represents the shape key *Value*, which should go from 0.0 to 1.0.
    The X axis is usually the frame, but for this driver it represents the rotation value in radians.
    You can have more than two points in the curve and tweak the transitions
    with the handles in the curve view (**G** to move).

1. To verify that the driver behaves correctly, deselect the option to
    only show drivers for selected objects. This way, you can pose the armature
    and keep an eye on the driver.

**Method 2 -- Rotational difference to a target bone**
This method requires an additional *target* or *corrective* bone, but it
better expresses the spatial condition in 3D space of the bone that is
causing the problem.

1. In armature Edit Mode, add a new bone extruded from Bone 1,
    in the position at which Bone 2 should have the shape key active.
    This type of bones usually follow a naming convention such as
    "TAR-" (target) or "COR-" (corrective).

1. In the Drivers tab, select the *Averaged Value* of the rotational difference
    between the bone you are rotating and the target bone.
    A rotational difference is the minimum angle between two objects in World Space.
    It is therefore important that the bones have the same root,
    so that the only thing affecting the angle between the bones is the rotation of one of them.
    When the deformation bone (Bone 2) reaches the target rotation (TAR-Bone 2)
    the rotational difference will be 0°.

    > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_shape-key-method2.png).
1. Manually adjust the driver curve handles so that the shape key *Value*
    (Y axis) is 1.0 when the rotational difference (X axis) is 0°.
    The *Value* should be 0.0 when the arm is extended, at which point
    the rotational difference should be around 90° or more (in radians).

1. See the steps in Method 1 on how to adjust the curve handles and
    confirm that the functionality is working. Pose the armature to
    verify that the ranges are correct.

### Chained Relative Shape Keys

Section anchor. ^rst-0ed7452dd4024b79

Activate different shape keys in succession.
In this example, moving a single bone will activate first *Key 1* and then *Key 2*.
See also [relative shape keys mix additively](../shape_keys/introduction.md#^rst-01814b3a4228786c).

**Shape Keys**
Add two shape keys to a mesh, besides the *Basis*.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_chained-shape-keys-basis.png).
> Figure option: :width: 200px
Basis.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_chained-shape-keys-key1.png).
> Figure option: :width: 200px
Key 1: top faces moved up by 1 m.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_chained-shape-keys-key2.png).
> Figure option: :width: 200px
Key 2: inner top moved up by 1 m.

**Drivers**
Add an armature with a single bone to control the shape keys.
The goal is to activate the keys in succession as this bone moves up.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_chained-shape-keys-result.png).
As shown in the picture above, when the bone is halfway up, both *Key 1* and *Key 2* have an influence.
It is a matter of preference if *Key 1* should be at its maximum *Value* before *Key 2* starts to become active,
or how much they should overlap. This example shows a seamless blend.

For a seamless blend where there is overlap, *Key 1* should have a *Value* of 0.0 when the bone
is at the bottom and increase linearly to 1.0 until the bone is past the midpoint height.
*Key 2* should have a value of 0.0 before the midpoint height and then increase at the same
rate than *Key 1* until reaching *Value* 1.0 when the bone is at maximum height.

1. Add a driver to the *Value* of *Key 1* and *Key 2*.
    In the *Drivers* tab, configure both drivers to be the *Averaged Value* of
    a variable with the bone's Z location.
1. Determine the range of the bone's motion in the World Z axis by moving it up so that it is
    aligned with the top of the mesh when both keys are active. Here we will use [0.0, 2.5].
1. Configure the driver functions so that the *Value* of the shape keys (Y axis) is as
    desired for the bone's height (X axis).

    The driver functions should be linear, therefore, they can be defined analytically
    with a function of type $y = a + bx$,
    where $a$ is an offset in $y$ and $b$ is the slope.

    1. In the *Modifiers* tab, add a *Generator* of type *Extended Polynomial* for both drivers.
    1. Play with the values of $a$ and $b$ so that the curves go from [0.0, 1.0]
        in the Y axis and from [0.0, 2.5] in the X axis.
        The curves should overlap in the mid area of the X axis and they should have the same slope ($b$).

        Possible values are *Key 1*: $y = 0.0 + 0.6x$ and *Key 2*: $y = -0.5 + 0.6x$.

        > **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_workflow-examples_chained-shape-keys-driver-setup.png).
        Note that the functions go outside the range [0.0, 1.0] for the shape keys' *Value*,
        but that has no effect because *Value* is clamped in a *Range* in the *Shape Keys* panel.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/workflow_examples.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/drivers/workflow_examples.html)
