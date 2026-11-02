---
title: "Editing Meta Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/metas/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/metas/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/metas/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `meta-ball-editing`. ^rst-64d48a1cc5f9f9d2

# Editing Meta Objects

Section anchor. ^rst-9521a92546975f51

In addition to having several meta objects in a same family,
you can also have several meta primitives in a single object (just add some more while in Edit Mode).
Each will be an element, with its own shape, editing rings (in the viewport), and settings.

Reference anchor: `bpy.ops.mball.delete_metaelems`. ^rst-d041ee23b70021db

## Deleting Elements

Section anchor. ^rst-3321235e8199b984

**UI reference**
:Shortcut:  **X**, **Delete**
You can only delete the active element, no fancy options here.

## Conversion

Section anchor. ^rst-6ecfcba1028a8ce1

To convert the meta to a real mesh, use [object-convert-to](../../scene_layout/object/editing/convert.md#^rst-c6dd79acbfcca6d8) in Object Mode.

Reference anchor: `meta-ball-object-families`. ^rst-7b0a607c8d4fa04c

## Object Families

Section anchor. ^rst-eb744e443b6bf9ca

A "family" is a way to regroup several meta objects,
producing something very similar to having several metas inside the same object.

It is defined by the left part of an object's name (the one before the first dot).
Remember, an object's name is the one in the *Object Name* field, in most panels,
**not** the *Metaball Name* field, which is the meta data-block's name...
For example, the *family* part of "MetaPlane.001" is `MetaPlane`.
Each meta object in the same "family" is associated with one another as discussed below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_metas_editing_family.png).
> Figure option: :align: center
> Figure option: :width: 450px
Metaball family.

Families of metas are controlled by a *base* meta object which is identified by
an object name **without** a dot in it. For example,
if we have three metas called `MetaThing`, `MetaThing.001`,
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/metas/editing.rst), the *base* meta object would be `MetaThing`.

The *base* meta object determines the basis, the resolution, the threshold,
*and* the transformations. It also has the material and texture area.
In a way, the *base* meta is the "owner" of the other metas in the family
(i.e. it is as if the other metas were "included" or joined into the base one).

**Hint**
When working with multiple scenes,
take care naming your meta objects so the *base* is always in the same scene as other metas.

Failing to do so will give confusing behaviors (like invisible meta objects).

## Examples

Section anchor. ^rst-980211215b8affa5

Fig. [fig-meta-ball-base](editing.md#^rst-9e413a742f5435fa) shows the *base* meta labeled "B".
The other two *Meta* objects are *children*. Children's selection rings are always black,
while the group's mesh is orange. Because the metas are grouped,
they form a unified mesh which can always be selected by selecting the mesh of any meta in the group.

Reference anchor: `fig-meta-ball-base`. ^rst-9e413a742f5435fa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_metas_editing_base-example.png).
> Figure option: :align: center
> Figure option: :width: 450px
Meta ball base.

For example, in Fig. [fig-meta-ball-base](editing.md#^rst-9e413a742f5435fa), only the lower sphere (the parent) has been selected,
and you see that both the parent's mesh *and* all of the children's meshes are now highlighted.

Reference anchor: `fig-meta-ball-scale`. ^rst-9216bb314cedfb7e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_metas_editing_base-example-scale.png).
> Figure option: :align: center
> Figure option: :width: 450px
Scaling the "base".

The *base* meta object controls the *polygonalization* (mesh structure) for the group, and
as such, also controls the polygonalization for the children (non-base) metas.
If we transform the *base* meta, the children's polygonalization changes.
However, if we transform the children, the polygonalization remains unchanged.

**Hint**
This discussion of "polygonalization" does *not* mean that the various meshes do not deform
towards or away from each other (meta objects always influence one another in the usual way,
within a same family).

Rather, it means that the underlying mesh structure changes only when the *base* object transforms.
For example, if you scale the *base*, the children's mesh structure changes.

In Fig. [fig-meta-ball-scale](editing.md#^rst-9216bb314cedfb7e), the *base* has been scaled down,
which has the effect of scaling the mesh structure of each of the children. As you can see,
the children's mesh resolution has increased, while the *base* decreased.
The children did *not* change size!

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/metas/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/metas/editing.html)
