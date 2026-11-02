---
title: "Mesh Cache Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/mesh_cache.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_cache.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_cache.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Mesh Cache Modifier
Reference anchor: `bpy.types.MeshCacheModifier`. ^rst-ba4fab42eb567dcd

# Mesh Cache Modifier

Section anchor. ^rst-22f7ab651aa5f49c

The *Mesh Cache* modifier applies animated mesh data from an external file to a mesh, allowing it to deform over time.
It is commonly used for importing animations from other applications, enabling smooth playback of cached deformations.

This modifier functions similarly to [shape keys](../../../animation/shape_keys/introduction.md),
but is specifically designed for playback of externally stored animations rather than keyframe-based deformations.

**Important**
Both `.mdd` and `.pc2` file formats rely on a consistent vertex order throughout the animation.
Adding, removing, or reordering vertices after this modifier may cause unintended results.

## Options

Section anchor. ^rst-44d340da7e05782a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_mesh-cache_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
Mesh Cache Modifier.

**Format**
Specifies the input file format. The modifier currently supports `.mdd` and `.pc2`.

**File Path**
Path to the external cache file containing the animation data.

**Influence**
Controls the strength of the deformation. Lower values blend the cached animation with the original mesh shape.

**Deform Mode**
Determines how the cache data influences the mesh:

**:Overwrite:**
Replaces vertex positions with those from the cache file.
**:Integrate:**
Blends the cache deformation with existing deformations, such as shape keys or modifiers.

**Note**
This mode is best suited for minor, localized adjustments.
Large transformations, such as reposing limbs, may not work as expected.

**Interpolation**
Controls how frames between cache data are handled:

**:None:**
Uses only the raw frame data from the cache without interpolation.
**:Linear:**
Blends between frames for smoother transitions, useful when cache frames do not align perfectly with the scene
frames.

**Vertex Group**
If set, restrict the effect to only the vertices in that vertex group.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

### Time Remapping

Section anchor. ^rst-b0837235b8639544

**Time Mode**
Defines how animation time is interpreted:

**:Frame:**
Ignores timing data from the cache and plays back frames directly.
This mode provides direct control over playback speed.
**:Time:**
Uses the cache's timing data, including offsets and frame durations.
**:Factor:**
Maps the entire animation to a range between `0` and `1` for precise control.

**Play Mode**
Specifies how playback timing is determined:

**:Scene:**
Uses the scene's current frame for playback.

**Frame Start**
Defines the starting frame for playback.
**Frame Scale**
Adjusts the playback speed by scaling time.

**:Custom:**
Allows manual control of animation timing.

**Evaluation Value**
Determines animation playback position, which can be animated for precise control.

### Axis Mapping

Section anchor. ^rst-becd3837ae398837

**Forward/Up Axis**
Specifies the forward and up axes of the imported animation, ensuring proper orientation.

**Flip Axis**
Flips the animation along a chosen axis if the imported data requires correction.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/mesh_cache.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/mesh_cache.html)
