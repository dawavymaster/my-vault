---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Blender's physics system allows you to simulate a number of different real-world physical phenomena.
You can use these systems to create a variety of static and dynamic effects such as:

- Hair, grass, and flocks
- Rain
- Smoke and dust
- Water
- Cloth
- Jello
- etc.

Reference anchor: `bpy.ops.object.quick`. ^rst-62bcd6049d303b44

## Quick Effects

Section anchor. ^rst-b0eb54ff4e11f502

**UI reference**
:Editor:    3D Viewport
:Mode:      Object Mode
:Menu:      **Object → Quick Effects**
Sets up a basic simulation scene or effect including the selected objects.
The tool will add essential objects like domains or particle systems both with predefined settings,
so that there will be an instant viewable result.

Reference anchor: `bpy.ops.object.quick_fur`. ^rst-2498bce42008a81b

### Quick Fur

Section anchor. ^rst-65795142eddc6653

Adds a fur setup to the selected objects.
The fur setup is based on [Geometry Nodes](../modeling/geometry_nodes/index.md) and built with
[Hair Node Groups](../modeling/geometry_nodes/hair/index.md) that come with Blender as bundled assets.

**Density**
Surface density of generated hair curves.
**Length**
Length of the generated hair curves.
**Hair Radius**
The width of the hair, used for rendering engines.
**View Percentage**
Factor applied on the density for the viewport.
**Apply Hair Curves**
Applies the modifier that uses the [Generate Hair Curves](../modeling/geometry_nodes/hair/generation/generate_hair_curves.md) node group.
**Noise**
Deforms hair curves using a noise texture.
See the [Hair Curves Noise](../modeling/geometry_nodes/hair/deformation/hair_curves_noise.md) node group for more information.
**Frizz**
Deforms hair curves using a random vector per point to frizz them.
See the [Frizz Hair Curves](../modeling/geometry_nodes/hair/deformation/frizz_hair_curves.md) node group for more information.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/introduction.html)
