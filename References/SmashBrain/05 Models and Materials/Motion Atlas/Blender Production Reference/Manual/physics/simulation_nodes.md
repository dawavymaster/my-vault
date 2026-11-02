---
title: "Simulation Nodes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/simulation_nodes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/simulation_nodes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/simulation_nodes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Simulation Nodes

Section anchor. ^rst-a65bf7b5637f2dda

Through the use of [Simulation Zones](../modeling/geometry_nodes/simulation/simulation_zone.md),
[Geometry Nodes](../modeling/geometry_nodes/index.md) can be used to create custom physics simulations through nodes.
Simulation zones allow the result of one frame to influence the next one.
That way even a set of simple rules can lead to complex results, with the passing of time.
The most common type of them is physics simulation, with specific solvers for physical phenomena.

**See also**
Read more about [Simulation Zones](../modeling/geometry_nodes/simulation/simulation_zone.md)

## Baking

Section anchor. ^rst-e140046d5e1f27cf

The simulation is automatically cached during playback.
The valid cache can be seen as a strong purple line in the timeline editor.
This allows for animators to quickly inspect all the previous frames of a simulation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_baking_timeline.png).
> Figure option: :align: center
Cached frames in the Timeline.

When the result is ready to be sent to a render-farm, it can be baked to disk.
This allows for the simulation to be rendered in a non-sequential order.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_baking.png).
> Figure option: :align: center
Simulation and Physics, Geometry Nodes user interface.

**Note**
Baking the simulation will bake all the simulations in all modifiers for the selected objects.

Reference anchor: `bpy.ops.object.simulation_nodes_cache_calculate_to_frame`. ^rst-1a88cddaa2b1fa8a

**Calculate to Frame**
Calculate simulations in geometry nodes modifiers from the start to current frame.

Reference anchor: `bpy.ops.object.simulation_nodes_cache_bake`. ^rst-218b8f32e7232c6f

**Bake**
Bake simulations in geometry nodes modifiers.
In order to bake the simulation, the blend-file must be saved to your computer.
The location the file is saved determines where the baked data is also saved.
The directory the baked data is saved to can be changed per modifier in the
[Internal Dependencies](../modeling/modifiers/geometry_nodes.md#^rst-5f92427dae65d50d).

Reference anchor: `bpy.ops.object.simulation_nodes_cache_delete`. ^rst-9678c471685a2f94

**Delete Cached Simulation**
Delete cached/baked simulations in geometry nodes modifiers

Reference anchor: `bpy.types.Object.use_simulation_cache`. ^rst-a422bdb57fbe4b51

**Cache**
For the cases where the current frame is the only one relevant,
users can opt-out of caching the results to save memory.

## Examples

Section anchor. ^rst-c51806218284e352

Combined with the [Index of Nearest](../modeling/geometry_nodes/geometry/sample/index_of_nearest.md),
this can be used for a number of sphere-based simulations.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_example.png).
> Figure option: :align: center
Index of Nearest sample file CC-BY Sean Christofferson.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/simulation_nodes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/simulation_nodes.html)
