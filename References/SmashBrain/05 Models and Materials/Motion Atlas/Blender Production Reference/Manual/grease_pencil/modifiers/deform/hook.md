---
title: "Hook Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/hook.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/hook.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/hook.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Hook Modifier
Reference anchor: `bpy.types.GreasePencilHookModifier`. ^rst-4221f2e03037b9f5

# Hook Modifier

Section anchor. ^rst-1607b59107fec187

The *Hook* Modifier is used to deform stroke points using another object
(usually an empty or a bone but it can be any object).

As the hook moves, it pulls points from the strokes with it.
You can think of it as animated
[Proportional Editing](../../../editors/3dview/controls/proportional_editing.md).

**See also**
This documentation refers to the Hook Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Hook Modifier](../../../modeling/modifiers/deform/hooks.md).

## Options

Section anchor. ^rst-6aca557fe83e5ca7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_hook_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Hook modifier.

**Object**
The name of the object to hook points to.

**Strength**
Adjust this hooks influence on the stroke points, were (0.0 to 1.0) (no change to fully follow the hook).

### Falloff

Section anchor. ^rst-977e7ab0744e4202

**Type**
This can be used to adjust the type of curve for the Strength attenuation.
You can also define a custom curve to get a much higher level of control.

**Radius**
The size of the hooks influence.

**Uniform Falloff**
This setting is useful when using hooks on scaled objects,
especially in cases where non-uniform scale would stretch the result of the hook.

### Influence

Section anchor. ^rst-20223780666670f9

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

**Note**
The Hook Modifier stores points indices from the original strokes to determine what to affect;
this means that modifiers that generate geometry, like a Subdivision Surface Modifier,
should always be applied **after** the Hook Modifier;
otherwise the generated geometry will be left out of the hook's influence.

## Example

Section anchor. ^rst-eba07b0d9e7d9814

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_hook_sample.png).
Empty used as a hook to manipulate a vertex group (right eye of the monkey).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/hook.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/hook.html)
