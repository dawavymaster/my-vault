---
title: "Basic"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: addons/rigify/rig_types/basic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/basic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/basic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Basic

Section anchor. ^rst-de79eb956e0970e9

These rig types are used to generate simple single-bone features,
and for custom rigging done directly in the meta-rig.

The single-bone rig types must be applied separately to every bone even within a connected chain,
and can have connected children controlled by a different rig type.
This is unlike chain-based rig types that usually consume the whole connected chain.

Reference anchor: `rigify.rigs.basic.copy_chain`. ^rst-70c5521628d746cf

## basic.copy_chain

Section anchor. ^rst-3ef6cd477032dbeb

Copies the bone chain keeping all the parent relations within the chain untouched.
Useful as a utility rig type for custom rigs.

Requirement: A chain of at least two connected bones.

**Control (Boolean)**
When enabled control bones and widgets will be created.
**Deform (Boolean)**
When enabled deform bones will be created.

Reference anchor: `rigify.rigs.basic.pivot`. ^rst-c98a25245e9c6859

## basic.pivot

Section anchor. ^rst-cb5af7751c001a69

Single-bone rig type that creates a 'custom pivot' control for rotating and scaling its child sub-rigs.

This type of control transforms its children when rotated or scaled, while moving it
merely changes the pivot point used by rotation or scaling.

**Master Control**
When enabled an extra parent control bone with a box widget is created to allow moving the rig.
It is also required by all other options besides *Deform Bone*.

**Widget Type**
Allows selecting one of the predefined widgets to generate for the master control instead of the default cube.

**Switchable Parent**
Generates a mechanism for switching the effective parent of the rig based on the value of a custom property.

**Register Parent**
Registers the rig as a potential parent scope for its child sub-rigs' parent switches.

**Tags**
Specifies additional comma-separated tag keywords for the registered parent scope.
They can be used by other rigs to filter parent choices, or for selecting the default parent.

Some of the existing tags that are useful here:

**`injected` (special)**
The parent scope will be made available for all children of the *parent* sub-rig,
rather than just this rig's children.
**`held_object`**
A control for the object held in the character's hand. Preferred by finger IK.

The `injected,held_object` combination is perfect for such a control.

**Pivot Control**
Disabling this avoids generating the actual custom pivot control, effectively turning this rig type
into a version of [basic.super_copy](basic.md#^rst-f96473c5f7594d93) with parent switching support and a different widget.

**Deform Bone**
When enabled a deform bone will be created.

Reference anchor: `rigify.rigs.basic.raw_copy`. ^rst-cd1d12702a832dd8

## basic.raw_copy

Section anchor. ^rst-6a9300a0923bf50a

Single-bone rig type that copies the bone without the `ORG-` name prefix.

Normally all bones copied from the meta-rig are prefixed with `ORG-` and placed on an invisible layer.
This precludes their use as controls or deforming bones, which makes it difficult to transfer complex
fully custom rigging verbatim from the meta-rig.

This rig type does not add the automatic prefix, thus allowing an appropriate `ORG-`, `MCH-` or `DEF-`
prefix to be manually included in the meta-rig bone name, or alternatively using no prefix to create
a control bone.

**Relink Constraints**
Allows retargeting constraints belonging to the bone to point at bones created in the process
of generating the rig, thus allowing custom rigging to integrate with generated bones.

To use this feature, add `@` and the intended target bone name to the constraint name, resulting
in the `...@bone_name` syntax. After all bones of the rig are generated, the constraint target
bone will be replaced. If the new bone name is just `CTRL`, `MCH` or `DEF`, this will just
replace the `ORG` prefix in the existing target bone name. For the Armature constraint you can add
a `@` suffix for each target, or just one `@CTRL`, `@MCH` or `@DEF` suffix to update all.

**Parent**
If the field is not empty, applies the same name substitution logic to the parent of the bone.

When this feature is enabled, the bone will not be automatically parented to the root bone even
if it has no parent; enter `root` in the *Parent* field if that is necessary.

Reference anchor: `rigify.rigs.basic.super_copy`. ^rst-8376d12919f299e0

## basic.super_copy

Section anchor. ^rst-f96473c5f7594d93

Single-bone rig type that simply copies the bone. Useful as utility rig type for
adding custom features or specific deform bones to your rigs.

**Control (Boolean)**
When enabled a control bone and widget will be created.
**Widget (Boolean)**
When enabled a widget will be created in replacement to the standard.
**Widget Type (String):**
Allows selecting one of the predefined widget types to generate instead of the default circle.
**Deform (Boolean)**
When enabled a deform bone will be created.
**Relink Constraints**
Works the same as in the [basic.raw_copy](basic.md#^rst-6a9300a0923bf50a) rig. In addition, when enabled any constraints that have
names prefixed with `CTRL:` are moved to the control, and with `DEF:` to the deform bone.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/addons/rigify/rig_types/basic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/addons/rigify/rig_types/basic.html)
