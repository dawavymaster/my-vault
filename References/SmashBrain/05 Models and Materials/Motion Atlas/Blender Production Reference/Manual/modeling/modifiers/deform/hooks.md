---
title: "Hook Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/hooks.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/hooks.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/hooks.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Hook Modifier
Reference anchor: `bpy.types.HookModifier`. ^rst-0e5e33b32e9d1fc9

# Hook Modifier

Section anchor. ^rst-1607b59107fec187

The *Hook* modifier is used to deform a mesh, curve or lattice using another object
(usually an empty or a bone but it can be any object).
As an object specified as hook moves, it pulls vertices or control points from the geometry with it.
You can think of it as animated
[Proportional Editing](../../../editors/3dview/controls/proportional_editing.md).

While hooks do not give you the fine control over vertices movement that shape keys do,
they have the advantage that you can select vertices directly for manipulation.

To assign selected vertices (in Edit Mode) you can use the *Assign* button on the modifier panel
or use the [Add Hook](../../meshes/editing/vertex/hooks.md#^rst-61be4aaefca61811) menu.

## Options

Section anchor. ^rst-6aca557fe83e5ca7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_hooks_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Hook modifier.

**Object**
The name of the object to hook vertices to.

**Vertex Group**
Allows you to define the influence per vertex.

Useful when you want something other than a spherical field of influence.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Strength**
Adjust this hooks influence on the vertices, were (0.0 to 1.0) (no change to fully follows the hook).

Since multiple hooks can work on the same vertices, you can weight the influence of a hook using this property.

The following settings are only available in Edit Mode:

Reference anchor: `bpy.ops.object.hook_reset`. ^rst-a358338cb4e06795

**Reset**
Recalculate and clear the offset transform of the hook.

Reference anchor: `bpy.ops.object.hook_recenter`. ^rst-e9cbfea5aa0c10cb

**Recenter**
Set the hook center to the 3D cursor position.

Reference anchor: `bpy.ops.object.hook_select`. ^rst-b0df6fe253a6b561

**Select**
Select the vertices affected by this hook.

Reference anchor: `bpy.ops.object.hook_assign`. ^rst-10aa437f076e5d20

**Assign**
Assigns selected vertices to this hook.

**Warning**
The Hook Modifier stores vertex indices from the original mesh to determine what to affect.
This means that modifiers that generate geometry, like *Subdivision Surface*,
should always be put **after** the *Hook* one in the stack.
Otherwise, the generated geometry will be left out of the hook's influence.

### Falloff

Section anchor. ^rst-ab96a0335230df61

**Type**
This can be used to adjust the kind of influence curve that the hook has on the mesh.
You can also define a custom curve to get a much higher level of control.

**Radius**
The size of the hooks influence.

**Uniform Falloff**
This setting is useful when using hooks on scaled objects,
especially in cases where non-uniform scale would stretch the result of the hook.

This is especially useful for lattices, where it is common to use non-uniform scaling.

## Example

Section anchor. ^rst-1211aa3ac993d180

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_hooks_example.png).
> Figure option: :width: 460px
Empty used as Hook to deform a subdivided cube.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/hooks.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/hooks.html)
