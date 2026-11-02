---
title: "Simulation Zone"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/simulation/simulation_zone.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/simulation_zone.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/simulation_zone.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Simulation
Reference anchor: `bpy.types.GeometryNodeSimulationInput`. ^rst-47c8e3fc9d4a524c

Reference anchor: `bpy.types.GeometryNodeSimulationOutput`. ^rst-9643a3d647c2c9fc

# Simulation Zone

Section anchor. ^rst-55a889c77b309aa8

Simulation zones allow the result of one frame to influence the next one.
That way even a set of simple rules can lead to complex results, with the passing of time.
The most common type of them is physics simulation, with specific solvers for physical phenomena.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_zone.png).
> Figure option: :align: center
Initial simulation nodes and simulation zone.

When adding a simulation, two nodes are added, defining between them a "Simulation Zone".

The inputs that are connected to the Simulation Input node are evaluated only once,
at the beginning of the simulation, passed to the next simulation state and eventually outputted.
Other nodes can be linked inside the simulation region from the outside.
Those are re-evaluated every step based on their value at the given frame.

It is not possible to have any link going towards outside.
The result of the simulation can only be accessed via the Simulation Output node.
This also allows sub-frame interpolation for motion blur.

**Note**
This node cannot be used in the [Tool context](../tools.md#^rst-ae0e9531332d51a2)—only in the *Modifier* context.

**Note**
Anonymous attributes are not propagated by the simulation nodes unless they are explicitly stored in the simulation
state. This is because detecting which anonymous attributes will be required for the simulation and afterwards
would require looking into the future to see what data is necessary.

## Clock

Section anchor. ^rst-a744030c3141c28d

The simulation is tied to the animation system.
It will only be evaluated while the animation frame changes, and is cached like
the existing physics simulations in Blender.

## Properties

Section anchor. ^rst-bb8bddb70783a01d

In the Node Editor the inputs can be renamed, shuffled and removed.

### Inputs

Section anchor. ^rst-62342e952b348226

**Geometry**
Standard geometry input, which is available by default to input geometry into the simulation zone.
More bake items can be added by dragging sockets into the blank socket or in the *Simulation State* panel.
Items can be renamed by **Ctrl-LMB** on the socket name or in the nodes *Properties* panel.

**Delta Time**
The time in seconds between frames.
Essentially this is the inverse of the render [Frame Rate](../../../render/output/properties/format.md#^rst-0f7d0b8d36df4ac8).

This delta is used to drive the simulation by connecting it node setups that depend on a rate.
This will keep the simulation playback consistent when the frame rate changes.

**Skip**
Forward the output of the simulation input node directly
to the output node and ignore the nodes in the simulation zone.

Reference anchor: `geometry_nodes-simulation-baking`. ^rst-b03a3a867bf2c3cf

## Baking

Section anchor. ^rst-7a5573ea8f94ec41

The simulation is automatically cached during playback.
The valid cache can be seen as a strong purple line in the timeline editor.
This allows for animators to quickly inspect all the previous frames of a simulation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_baking_timeline.png).
> Figure option: :align: center
Cached frames in the Timeline.

For the cases where the current frame is the only one relevant, users can opt-out of "Cache" to save memory.

When the result is ready to be sent to a render-farm, it can be baked to disk.
This allows for the simulation to be rendered in a non-sequential order.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_baking.png).
> Figure option: :align: center
Simulation and Physics, Simulation Nodes user interface.

**Note**
Baking the simulation will bake all the simulations in all modifiers for the selected objects.

## Examples

Section anchor. ^rst-a8e71d597d0f31d7

Combined with the [Index of Nearest](../geometry/sample/index_of_nearest.md),
this can be used for a number of sphere-based simulations.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_simulation_example.png).
> Figure option: :align: center
Index of Nearest sample file CC-BY Sean Christofferson.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/simulation/simulation_zone.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/simulation/simulation_zone.html)
