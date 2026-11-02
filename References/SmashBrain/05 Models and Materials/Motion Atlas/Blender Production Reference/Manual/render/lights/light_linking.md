---
title: "Light Linking"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/lights/light_linking.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_linking.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_linking.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Object.light_linking`. ^rst-ab43820c4f791bde

# Light Linking

Section anchor. ^rst-a21be8e934b30abd

With light linking, you can set up lights that only illuminate specific objects in the scene.
Shadow linking additionally gives control over which objects block the light (cast shadows).

This adds more artistic control by breaking the laws of physics. For example, you could
have a rim light that *only* illuminates a character in a scene (light linking) and is
not blocked by any objects in the scene (shadow linking).

## Setup

Section anchor. ^rst-b90ce72087fac302

- Select the light or emissive mesh object and go to the
[Cycles Shading panel](../cycles/object_settings/object_data.md#^rst-0e403ba31f76a246) or
[EEVEE Shading panel](../eevee/object_settings/object_data.md#^rst-8bbc2c20d25b35b6).
- Create a new light/shadow linking collection.
- Drag & drop objects or collections from the [Outliner](../../editors/outliner/introduction.md)
onto the list.

You can also use the [Link Data](../../scene_layout/object/editing/link_transfer/link_data.md) menu for this:
select the objects, add the light to the selection, press **Ctrl-L**, and choose
**Link Receivers/Blockers to Emitter**.

**Note**
Emissive mesh objects only support light linking with Cycles.

[Grease Pencil](../../grease_pencil/introduction.md) objects don't support light linking at all.

Multiple light objects can use the same linking collection. They can also use an existing scene collection,
but in general, it's recommended to create dedicated linking collections so you can change these
without affecting the scene layout.

## Include & Exclude

Section anchor. ^rst-3a698de68f4941ac

Light receiver/blocker objects can be set to be either included or excluded.
The behavior is as follows:

- If only included objects are specified, the light only affects those objects.
- If only excluded objects are specified, the light affects all objects in the scene except those specified.
- If both included and excluded objects are specified, the light affects only included objects minus the excluded
objects. This can be used to for example set a character collection to be included, and then exclude specific
objects part of the character.

## Performance

Section anchor. ^rst-f50ab84ea9fc1368

Sampling for light linking is most efficient with the [light tree](../cycles/render_settings/sampling.md#^rst-f295f8f35e5513e9) enabled, where a specialized acceleration structure is built for
light linking.

When using shadow linking, renders can be slower and trace additional rays,
as direct and indirect lighting take different paths.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_linking.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/lights/light_linking.html)
