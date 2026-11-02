---
title: "Data-Blocks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/data_blocks.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.ID`. ^rst-3ffaa4659a9e5e11

Reference anchor: `bpy.types.BlendData`. ^rst-77dbd5039aefe624

# Data-Blocks

Section anchor. ^rst-8160d2877758ccb2

The base unit for any Blender project is the data-block. Examples of data-blocks include:
meshes, objects, materials, textures, node trees, scenes, texts, brushes, and even Workspaces.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/files_data-blocks_outliner-blender-file-view.png).
> Figure option: :align: right
Blender File view of the Outliner.

A data-block is a generic abstraction of very different kinds of data,
which features a common set of basic features, properties and behaviors.

Some common characteristics:

- They are the primary contents of the blend-file.
- They can reference each other, for reuse and instancing.
(Child/parent, object/object-data, materials/images, in modifiers or constraints too...)
- Their names are unique within a blend-file, for a given type.
- They can be added/removed/edited/duplicated.
- They can be linked between files (only enabled for a limited set of data-blocks).
- They can have their own animation data.
- They can have [Custom Properties](custom_properties.md).

You will typically interact with the higher level data types (objects, meshes, etc.).
When doing more complex projects, managing data-blocks becomes more important,
especially when inter-linking blend-files.
The main editor for that is the [Outliner](../editors/outliner/index.md).

Not all data in Blender is a data-block. E.g.
bones, sequence strips or vertex groups are not;
they belong to armature, scene and mesh types respectively.

Reference anchor: `data-system-datablock-types`. ^rst-f5ffaa2abf71128f

## Data-Block Types

Section anchor. ^rst-518f8d03a18e05a2

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst#L45).

For reference, here is a table of data-blocks types stored in blend-files.

**Link**
Library Linking, supports being linked into other blend-files.
**Pack**
File Packing, supports file contents being packed into the blend-file
(**not** applicable for most data-blocks which have no file reference).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst#L61).

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst#L70).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst#L72).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst#L74).

**Table — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 20 5 5 70
**Row 1**
**Column 1:**
Type
**Column 2:**
Link
**Column 3:**
Pack
**Column 4:**
Description
**Row 2**
**Column 1:**
[icon omitted: action] [Action](../animation/actions.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Stores animation F-Curves.
Used as data-block animation data, and the Nonlinear Animation editor.
**Row 3**
**Column 1:**
[icon omitted: armature_data] [Armature](../animation/armatures/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Skeleton used to deform meshes.
Used as data of armature objects, and by the Armature Modifier.
**Row 4**
**Column 1:**
[icon omitted: brush_data] [Brush](../sculpt_paint/brush/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used as brush assets in sculpt and paint modes.
**Row 5**
**Column 1:**
[icon omitted: file_blank] [Cache File](../modeling/modifiers/modify/mesh_sequence_cache.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used by Mesh Cache modifiers.
**Row 6**
**Column 1:**
[icon omitted: camera_data] [Camera](../render/cameras.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used as data by camera objects.
**Row 7**
**Column 1:**
[icon omitted: outliner_collection] [Collection](../scene_layout/collections/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Group and organize objects in scenes.
Used to instance objects, and in library linking.
**Row 8**
**Column 1:**
[icon omitted: curve_data] [Curve](../modeling/curves/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used as data by curve, font & surface objects.
**Row 9**
**Column 1:**
[icon omitted: curve_data] [Curves](../modeling/curves_new/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
New curve data type (replacing curve).
**Row 10**
**Column 1:**
[icon omitted: font_data] [Font](../modeling/texts/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
References font files.
Used by curve object-data of text objects.
**Row 11**
**Column 1:**
[icon omitted: greasepencil] [Grease Pencil](../grease_pencil/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
2D/3D sketch data used by Grease Pencil objects.
Used as overlay *helper* info, by the 3D Viewport, Image, Sequencer & Movie Clip editors.
**Row 12**
**Column 1:**
[icon omitted: greasepencil] [Grease Pencil v3](../grease_pencil/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
2D/3D sketch data used by Grease Pencil objects.
Used as overlay *helper* info, by the 3D Viewport, Image, Sequencer & Movie Clip editors.
**Row 13**
**Column 1:**
[icon omitted: image_data] [Image](../editors/image/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
Image files.
Used by shader nodes and textures.
**Row 14**
**Column 1:**
[icon omitted: shapekey_data] [Key (Shape Keys)](../animation/shape_keys/introduction.md)
**Column 2:**
✗
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Geometry shape storage, which can be animated.
Used by mesh, curve, and lattice objects.
**Row 15**
**Column 1:**
[icon omitted: lattice_data] [Lattice](../animation/lattice.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Grid based lattice deformation.
Used as data of lattice objects, and by the Lattice Modifier.
**Row 16**
**Column 1:**
[icon omitted: library_data_direct] [Library](linked_libraries/index.md)
**Column 2:**
✗
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
References to an external blend-file.
Access from the Outliner's *Blender File* view.
**Row 17**
**Column 1:**
[icon omitted: light_data] [Light](../render/lights/light_object.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used as object data by light objects.
**Row 18**
**Column 1:**
[icon omitted: lightprobe_sphere] [Light Probe](../render/eevee/light_probes/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Help achieve complex real-time lighting in EEVEE.
**Row 19**
**Column 1:**
[icon omitted: line_data] [Line Style](../render/freestyle/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Used by the Freestyle renderer.
**Row 20**
**Column 1:**
[icon omitted: mod_mask] [Mask](../movie_clip/masking/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
2D animated mask curves.
Used by compositing nodes & sequencer strip.
**Row 21**
**Column 1:**
[icon omitted: material_data] [Material](../render/materials/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Set shading and texturing render properties.
Used by objects, meshes & curves.
**Row 22**
**Column 1:**
[icon omitted: mesh_data] [Mesh](../modeling/meshes/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Geometry made of vertices/edges/faces.
Used as data of mesh objects.
**Row 23**
**Column 1:**
[icon omitted: meta_data] [Metaball](../modeling/metas/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
An isosurface in 3D space.
Used as data of metaball objects.
**Row 24**
**Column 1:**
[icon omitted: tracker] [Movie Clip](../movie_clip/movie_clips.md#^rst-96b0ca66117d9ab1)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
✗
**Column 4:**
Reference to an image sequence or video file.
Used in the *Movie Clip* editor.
**Row 25**
**Column 1:**
[icon omitted: nodetree] [Node Tree](../render/shader_nodes/groups.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Groups of re-usable nodes.
Used in the node editors.
**Row 26**
**Column 1:**
[icon omitted: object_data] [Object](../scene_layout/object/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
An entity in the scene with location, scale, rotation.
Used by scenes & collections.
**Row 27**
**Column 1:**
[icon omitted: curve_bezcurve] [Paint Curve](../sculpt_paint/brush/stroke.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Stores a paint or sculpt stroke.
Access from the paint tools.
**Row 28**
**Column 1:**
[icon omitted: color] [Palette](../sculpt_paint/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Store color presets.
Access from the paint tools.
**Row 29**
**Column 1:**
[icon omitted: particles] [Particle](../physics/particles/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Particle settings.
Used by particle systems.
**Row 30**
**Column 1:**
[icon omitted: pointcloud_data] [Point Cloud](../modeling/point_cloud/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Collection of points in 3D space.
**Row 31**
**Column 1:**
[icon omitted: scene_data] [Scene](../scene_layout/scene/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Primary store of all data displayed and animated.
Used as top-level storage for objects & animation.
**Row 32**
**Column 1:**
[icon omitted: workspace] [Screen](../interface/window_system/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Low level user interface storage.
**Row 33**
**Column 1:**
[icon omitted: sound] [Sound](../render/output/audio/speaker.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
Reference to sound files.
Used as data of speaker objects.
**Row 34**
**Column 1:**
[icon omitted: speaker] [Speaker](../render/output/audio/speaker.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Sound sources for a 3D scene.
Used as data of speaker object.
**Row 35**
**Column 1:**
[icon omitted: text] [Text](../editors/text_editor.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
✗
**Column 4:**
Text data.
Used by Python scripts and OSL shaders.
**Row 36**
**Column 1:**
[icon omitted: texture_data] [Texture](../render/materials/legacy_textures/introduction.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
2D/3D textures.
Used by brushes and modifiers.
**Row 37**
**Column 1:**
[icon omitted: volume_data] [Volume](../modeling/volumes/index.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Volumetric objects used to contain grids of data.
**Row 38**
**Column 1:**
[icon omitted: window] [Window Manager](../interface/window_system/introduction.md)
**Column 2:**
✗
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
The overarching manager for all of Blender's user interface.
Includes Workspaces, notification system, operators, and keymaps.
**Row 39**
**Column 1:**
[icon omitted: workspace] [Workspace](../interface/window_system/workspaces.md)
**Column 2:**
✗
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
UI layout.
Used by each window, which has its own workspace.
**Row 40**
**Column 1:**
[icon omitted: world_data] [World](../render/lights/world.md)
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
[unresolved substitution: none; see source]
**Column 4:**
Define global render environment settings.

Reference anchor: `data-system-datablock-life-time`. ^rst-bbc46348d8ca983c

## Life Time

Section anchor. ^rst-9bf1748e6f4b079d

Every data-block has its usage counted (reference count), when there is more than one,
you can see the number of current users of a data-block to the right of its name in the interface.
Blender follows the general rule that unused data is eventually removed.

Since it is common to add and remove a lot of data while working,
this has the advantage of not having to manually manage every single data-block.
This works by skipping zero user data-blocks when writing blend-files.

Reference anchor: `data-system-datablock-fake-user`. ^rst-352fc6324e1ad566

### Protected

Section anchor. ^rst-40f885010cb2f898

Since zero user data-blocks are not saved,
there are times when you want to force the data to be kept irrespective of its users.

If you are building a blend-file to serve as a library of assets that you intend to link to and from other files,
you will need to make sure that they do not accidentally get deleted from the library file.

To protect a data-block, use the button with the shield icon next to its name.
The data-block will then never be silently deleted by Blender,
but you can still manually remove it if needed.

**Note**
[Linked data](linked_libraries/link_append.md#^rst-096b86673d3d53f4) cannot be protected that way.
Reference anchor: `data-system-datablock-name-and-rename`. ^rst-7deacc69a9fed796

## Name & Rename

Section anchor. ^rst-ca8e78b4f2727de0

A data-block's name is unique within its namespace. A data-block namespace is defined by its type, and the blendfile
it is stored in.

This means that there can be for example an Object and a Mesh named the same, but there cannot be two local objects
named the same in a blendfile. However, it is possible to have one local and several linked Objects sharing the same
name.

Data-block names have a fixed length of 255 bytes and are UTF-8 encoded. This is room for 255 basic ASCII characters,
or less when using diacritics or non-latin glyphs, which use more than one byte per character. Data-block names cannot
contain a Null character (`U+0000`).

When Blender has to name a new data-block or rename an existing one, it will check for name collisions. If a
data-block with the same name already exists, the (re)named data-block will get a numeric extension added as a
post-fix to its 'root name', like e.g. `.001`. The first available index is used up to the `999` value - after that
the postfix index values are simply incremented until no collision happens anymore.

In case adding the numeric suffix would make the data-block name too long, the root name part will be shortened as
needed.

Blender will never rename another data-block when doing automatic naming. So e.g. when adding a new `Cube` object and
there are already `Cube` and `Cube.001` local objects, the new one will be named `Cube.002`.

Local data-blocks can be renamed by the user in several places in the UI (like the ID selection widget, or the
Outliner view). When renamed from the UI, the behavior in case of name collision is as follows:

- If the original root name is different than in the new requested name, the renamed data-block gets the first
available numerical suffix.

- E.g. assuming that there are three objects named `Sphere`, `Cube` and `Cube.001`, renaming `Sphere` to `Cube` will
rename the data-block to `Cube.002`.

- If the original root name is the same as in the new requested name, the renamed data-block gets the requested name,
and the conflicting data-block is renamed accordingly.

- E.g. assuming that there are three objects named `Sphere`, `Cube` and `Cube.001`, renaming `Cube.001` to `Cube`
will rename the data-block to `Cube`, and the other data-block to `Cube.001`.

Reference anchor: `data-system-datablock-name-hidden`. ^rst-7ad532813bca1a87

### Dot-Prefixed Names (Hidden Data)

Section anchor. ^rst-d68098e9960ff8ad

Data-block names that begin with a dot (`.`) are considered *hidden*.

Hidden data-blocks:

- Are not shown in File Browsers by default.
- Are hidden in most data-block selection menus.
- Are commonly used for internal, temporary, or helper data.

This naming convention is useful for marking implementation details
that should not normally be selected or edited directly by users.

Hidden data-blocks can be made visible through user preferences:

- Enable
[Defaults -- Show Hidden Files/Data-Blocks](../editors/preferences/save_load.md#^rst-aec1558ad96e8f89)
to display dot-prefixed data-blocks in File Browsers and data ID selectors.
- Enable [Search -- Show Hidden](../editors/preferences/interface.md#^rst-ee656256738b8f14)
to display dot-prefixed data-blocks in search menus.

Even when hidden in the interface, dot-prefixed data-blocks behave like any other data-block
in terms of linking, usage counting, and saving.

## Sharing

Section anchor. ^rst-37dfbfa87664f7e2

Data-blocks can be shared among other data-blocks.

Examples where sharing data is common:

- Sharing textures among materials.
- Sharing meshes between objects (instances).
- Sharing animated actions between objects,
for example to make all the lights dim together.

You can also share data-blocks between files, see
[linked libraries](linked_libraries/index.md).

Reference anchor: `data-system-datablock-make-single-user`. ^rst-7432b099247326f6

## Making Single User

Section anchor. ^rst-5905bb0435e5b94e

When a data-block is shared between several users, you can make a copy of it for a given user.
To do so, click on the user count button to the right of its name.
This will duplicate that data-block and assign the newly created copy to that usage only.

**Note**
Objects have a set of more advanced actions to become single-user,
see [their documentation](../scene_layout/object/editing/relations/make_single_user.md#^rst-6d71e661e6034ea4).

## Removing Data-Blocks

Section anchor. ^rst-95e1172b18021dad

As covered in [Life Time](data_blocks.md#^rst-9bf1748e6f4b079d), data-blocks are typically removed when they are no longer used.
They can also be manually *unlinked* or *deleted*.

Unlinking a data-block means that its user won't use it anymore.
This can be achieved by clicking on the "X" icon next to a data-block's name.
If you unlink a data-block from all of its users,
it will eventually be deleted by Blender as described above (unless it is a protected one).

Deleting a data-block directly erases it from the blend-file, automatically unlinking it from all of its users.
This can be achieved by **Shift-LMB** on the "X" icon next to its name.

**Warning**
Deleting some data-blocks can lead to deletion of some of their users, which would become invalid without them.
The main example is that object-data deletion (like mesh, curve, camera...) will also delete all objects using it.

Those two operations are also available in the context menu
when **RMB**-clicking on a data-block in the *Outliner*.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/data_blocks.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/data_blocks.html)
