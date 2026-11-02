---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Modifiers; Modeling Modifiers
**Source index terms:** Modeling Modifiers
# Introduction

Section anchor. ^rst-47ce73d5d77298bc

Modifiers are automatic operations that affect an object's geometry in a non-destructive way.
With modifiers, you can perform many effects automatically that would otherwise be too tedious to do manually
(such as subdivision surfaces) and without affecting the base geometry of your object.

They work by changing how an object is displayed and rendered, but not the geometry which you can edit directly.
You can add several modifiers to a single object to form [The Modifier Stack](introduction.md#^rst-2310e85260cdc2a7)
and *Apply* a modifier if you wish to make its changes permanent.

They can be added to the active object using the [bpy.ops.object.modifier_add](../../scene_layout/object/editing/modifiers.md#^rst-3163a2f84e0e4cc8) operator,
the "Add Modifier" button at the top of Modifiers tab in the [Properties Editor](../../editors/properties_editor.md),
or using **Shift-A** in the same tab.
New modifiers are always added at the bottom of the [stack](introduction.md#^rst-24542c819fd65d05) (i.e. will be applied last).

There are many built-in modifiers but Blender also allows users
to make their own modifiers through [Geometry Nodes](../geometry_nodes/index.md).

## Categories

Section anchor. ^rst-d6a17f7ec743c7f2

There are four categories of built-in modifiers:

**Edit**
Similar to the *Deform*  modifiers (see below),
however, they usually do not directly affect the geometry of the object,
but some other data, such as vertex groups.
**Generate**
Constructive/destructive modifiers that will affect the whole [Topology](../../glossary/index.md#^rst-a13647197eb7cb70) of the mesh.
They can change the general appearance of the object, or add new geometry to it...
**Deform**
Unlike *Generate* ones above, these modifiers only change the shape of an object, without altering its topology.
**Simulate**
Represent [physics simulations](../../physics/index.md). In most cases, they are automatically added to
the modifiers stack whenever a *Particle System* or *Physics* simulation is enabled. Their only role is to define
the position in the modifier stack from which is taken the base data for the simulation they represent.
As such, they typically have no properties, and are controlled by settings exposed in
separate sections of the [Properties Editor](../../editors/properties_editor.md).

You will also notice a category called "Hair",
this category comes from a bundled [Asset Library](../../glossary/index.md#^rst-57b2764e13f352c1) that is distributed with Blender.
See [Hair Nodes](../geometry_nodes/hair/index.md) for more information.

Users can make their own categories by making geometry node groups [assets](../../glossary/index.md#^rst-a09f0572375cddac)
and assigning them to a [Asset Catalog](../../glossary/index.md#^rst-d8d78e8c2978ca07). This catalog name will be the category name.
If a user creates a catalog with the same name as one of the built-in categories
the node group will be added to the bottom of the corresponding menu.

Node Groups that are non-assets or that do not belong to a category will be available in the "Unassigned" sub-menu.

**Note**
Geometry Node Groups must have the [Modifier](../../interface/controls/nodes/groups.md#^rst-00746739af3c169c)
property enabled for the node group to show up in the Add Modifier menu.

Reference anchor: `bpy.types.Modifier.show`. ^rst-7dd947c1c6956085

## Interface

Section anchor. ^rst-cc35b2f7c5dbaf52

Each modifier's interface shares the same basic components, see Fig. [fig-modifiers-panel-layout](introduction.md#^rst-10f536f67ca92c1c).

Reference anchor: `fig-modifiers-panel-layout`. ^rst-10f536f67ca92c1c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_introduction_panel-layout.png).
> Figure option: :align: center
Panel layout (Subdivision Surface as an example).

At the top is the panel header.
The icons each represent different settings for the modifier (left to right):

**[icon omitted: rightarrow] / [icon omitted: downarrow_hlt] Expand**
Collapse modifier to show only the header and not its options.

**Type**
An icon as a quick visual reference of the modifier's type.

Reference anchor: `bpy.types.Modifier.name`. ^rst-d5629419773c1138

**Name**
Every modifier has a unique name per object. Two modifiers on one object must have unique names,
but two modifiers on different objects can have the same name. The default name is based on the modifier type.

Reference anchor: `bpy.types.Modifier.show_on_cage`. ^rst-36c6d058dcbc27b5

**[icon omitted: mesh_data] On Cage **Meshes****
Depends on the previous setting, if enabled, the modified geometry can also be edited directly,
instead of the original one.

**Warning**
While it shows edited items in their final, modified positions, you are still editing original data.

In situations where the positions diverge it can lead to confusing behavior,
so you may wish to disable it in those cases.

It's also worth noting that some features don't use the cage positions including:

- Snap targets, such as snapping to vertex.
- The transform gizmo uses the original positions.

Reference anchor: `bpy.types.Modifier.use_apply_on_spline`. ^rst-822c2b35cd68d7ea

**[icon omitted: surface_data] Apply On Spline **Curves** **Surfaces** **Text****
Apply the whole modifier stack up to and including that one on the curve or surface control points,
instead of their tessellated geometry.

**Note**
By default, curves, texts and surfaces are always converted to mesh-like geometry
before the modifier stack is evaluated on them.

Reference anchor: `bpy.types.Modifier.show_in_editmode`. ^rst-4f097887f66ddda1

**[icon omitted: editmode_hlt] Edit Mode**
Display the modified geometry in Edit Mode, as well as the original geometry which you can edit.

Reference anchor: `bpy.types.Modifier.show_viewport`. ^rst-c43ae6ae004767d5

**[icon omitted: restrict_view_off] / [icon omitted: restrict_view_on] Realtime**
Toggle visibility of the modifier's effect in the 3D Viewport.

Reference anchor: `bpy.types.Modifier.show_render`. ^rst-42fa76c584183dd3

**[icon omitted: restrict_render_off] / [icon omitted: restrict_render_on] Render**
Toggle visibility of the modifier's effect in the render.

**Note**
The *Square*, *Triangle* and *Surface* icons may not be available,
depending on the type of object and modifier.

Reference anchor: `bpy.ops.object.modifier_apply`. ^rst-8b077e50a96bb9a2

**Extras**
**Apply **Ctrl-A****
Makes the modifier "real": converts the object's geometry to match the applied modifier's results,
and deletes the modifier.

When applying a modifier to an object that shares Object Data between multiple objects,
the object must first be made a [Single User](../../files/data_blocks.md#^rst-7432b099247326f6)
which can be performed by confirming the pop-up message.

Note, modifiers cannot be applied to [Empty](../empties.md) object types,
use [objects-apply-visual_geometry_as_mesh](../../scene_layout/object/editing/apply.md#^rst-69236accc2425539) instead.

**Warning**
Applying a modifier that is not first in the stack will ignore the stack order
(it will be applied as if it was the first one), and may produce undesired results.

Reference anchor: `bpy.ops.object.modifier_apply_as_shapekey`. ^rst-7ddbb3d930d012d5

**Apply as Shape Key**
Stores the result of that modifier in a new relative [shape key](../../animation/shape_keys/introduction.md)
and then deletes the modifier from the modifier stack.
This is only available with modifiers that do not affect the topology (typically, *Deform* modifiers only).

**Note**
Even though it should work with any geometry type that supports shape keys,
currently it will only work with meshes.

**Save as Shape Key**
Stores the result of that modifier in a new relative [shape key](../../animation/shape_keys/introduction.md)
and keeps the modifier in the modifier stack.
This is only available with modifiers that do not affect the topology (typically, *Deform* modifiers only).

Reference anchor: `bpy.ops.object.modifier_copy`. ^rst-c073416a11e09622

**Duplicate **Shift-D****
Creates a duplicate of the modifier just below current one in the stack.

Reference anchor: `bpy.ops.object.modifier_copy_to_selected`. ^rst-d90c81829675c24a

**Copy to Selected**
Copies the modifier from the [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a) object to all selected objects.

Reference anchor: `bpy.ops.object.modifier_move_to_index`. ^rst-abbe326bad7db02e

**Move to First/Last**
Moves the modifier to the first or last position in the modifier stack.

Reference anchor: `bpy.types.Modifier.use_pin_to_last`. ^rst-9183a3ba0d48ddfd

**Pin to Last**
Keeps the modifier at the end of the modifier stack.
When a modifier is pinned, a pin icon will be displayed on the right side of the panel's header.
**Move to Nodes**
Converts the existing [Geometry Nodes Modifier](geometry_nodes.md)
node tree to a group node to be reused in other node trees.
See [bpy.ops.object.geometry_nodes_move_to_nodes](geometry_nodes.md#^rst-abe6df731d539ae4) for more information.

This operator is only available for the Geometry Nodes Modifier.

Reference anchor: `bpy.ops.object.modifier_remove`. ^rst-eddc2e2c36d0a05f

**Delete **X**, **Delete****
Delete the modifier.

**[icon omitted: grip] (Move)**
Move the modifier up/down in the [stack](introduction.md#^rst-24542c819fd65d05),
changing the evaluation order of the modifiers.

A modifier is not movable if [Pin to Last](introduction.md#^rst-9183a3ba0d48ddfd) is enabled.

Below this header, all of the options unique to each modifier will be displayed.

**Tip**
Use **Alt** to affect all selected objects at once
when performing operators such as add, apply, remove, and move to index.

See [3dview-multi-object-mode](../../editors/3dview/modes.md#^rst-0ddcfe7539cf1302) for more information.

Reference anchor: `modifier-stack`. ^rst-24542c819fd65d05

### The Modifier Stack

Section anchor. ^rst-2310e85260cdc2a7

Modifiers are a series of non-destructive operations which can be applied on top of an object's geometry.
You can apply them in almost any order.
This kind of functionality is often referred to as a "modifier stack"
and is also found in several other 3D applications.

In a modifier stack, the order in which modifiers are applied has an effect on the result.
Therefore the modifiers can be re-arranged by clicking [icon omitted: grip] (grip icon) in the top right,
and moving the selected modifier up or down.
For example, the image below shows [Subdivision Surface](generate/subdivision_surface.md)
and [Mirror](generate/mirror.md) modifiers that have switched places.

**Table: Modifier Stack example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_introduction_mirror-subdiv2.png).
> Figure option: :width: 320px
The Mirror modifier is the last item in the stack and
the result looks like two surfaces.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_introduction_mirror-subdiv1.png).
> Figure option: :width: 320px
The Subdivision Surface modifier is the last
item in the stack and the result is a single merged surface.

Modifiers are calculated from top to bottom in the stack.
In this example, the desired result (on right) is achieved by first mirroring the object,
and then calculating the subdivision surface.

Reference anchor: `modifier-stack-active`. ^rst-b4d14ec8bcd5d9b7

#### Active Modifier

Section anchor. ^rst-e1dca6896e470bdd

A modifier in the stack can be selected to mark it as [Active](../../glossary/index.md#^rst-ba5d4c21c3e5957a),
the active modifier displays an outline around the modifier's panel.
To set an active modifier, select an area of the modifier's panel background,
the modifier's icon, or, select a modifier in the [Outliner](../../editors/outliner/index.md).

The active modifier is used by the [Geometry Node Editor](../../editors/geometry_node.md)
to determine which node group is being modified.

## Example

Section anchor. ^rst-de8b4848edeb58f8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_introduction_stack-example-3.png).
In this example a simple subdivided cube has been transformed into a rather complex object using
a stack of modifiers.

[Download example file ](https://archive.blender.org/wiki/2015/index.php/File:25-Manual-Modifiers-example.blend).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/introduction.html)
