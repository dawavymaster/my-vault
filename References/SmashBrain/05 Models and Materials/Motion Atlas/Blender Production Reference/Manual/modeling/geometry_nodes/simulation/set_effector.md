---
title: "Set Effector"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/set_effector.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/set_effector.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/set_effector.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Set Effector
# Set Effector

Section anchor. ^rst-23ceb74fd208152b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSetEffector.webp).
> Figure option: :align: right
> Figure option: :alt: Set Effector node.
Add an effector definition to a geometry. Simulations can access this information and include the
effector in the simulation world.

## Inputs

Section anchor. ^rst-17811d4e6e40dd4f

**Geometry**
Geometry in which to store the effector.

**Effector**
Bundle making up the effector definition. This can be generated using for example the
[Custom Effector](custom_effector.md) node.

**Name**
Unique name of the effector. If the name is empty then the effector is stored as the default
effector.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Geometry**
Geometry with the effector stored in its
[Geometry Bundle](../geometry/write/set_geometry_bundle.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/set_effector.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/set_effector.html)
