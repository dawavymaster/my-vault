---
title: "Geometry Nodes Performance"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/performance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/performance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/performance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `geometry-nodes-performance`. ^rst-40453f9ca288436e

# Geometry Nodes Performance

Section anchor. ^rst-a0f7aa02f1f616a5

Geometry Nodes can process large amounts of data efficiently, but performance depends heavily
on how node trees are structured and how much geometry is evaluated.

This page outlines common considerations and techniques for improving performance.

## General Principles

Section anchor. ^rst-11af221041011e38

- Minimize the amount of geometry processed.
- Avoid unnecessary evaluations or repeated calculations.
- Prefer simple operations over complex ones when possible.
- Use fields efficiently to delay computation until needed.

## Reduce Geometry Complexity

Section anchor. ^rst-ff4678997ee88698

High geometry counts are one of the most common causes of slow performance.

- Use lower-resolution meshes where possible.
- Reduce subdivision levels.
- Limit the number of instances or points generated.
- Use [bpy.types.GeometryNodeRealizeInstances](instances/realize_instances.md#^rst-da4e7c16107b8af8) only when necessary.

Keeping geometry lightweight ensures faster evaluation across the node tree.

## Use Instances Instead of Real Geometry

Section anchor. ^rst-2e85b2a64d00703c

Instancing is significantly more efficient than duplicating geometry.

- Use [bpy.types.GeometryNodeInstanceOnPoints](instances/instance_on_points.md#^rst-b8c08331f125f6ec) to place repeated geometry.
- Avoid converting instances to real geometry unless required.
- Perform operations on instances before realizing them.

Instances reduce memory usage and improve evaluation speed.

## Limit Expensive Operations

Section anchor. ^rst-6e60f474abfd8d95

Some nodes are more computationally expensive than others.

- Boolean operations can be slow on dense meshes.
- Proximity and raycast nodes may be costly depending on input size.
- Simulation zones evaluate every frame and can add overhead.

Use these nodes carefully and limit their input size where possible.

## Control Field Evaluation

Section anchor. ^rst-6da36ba63a9c42bf

Fields are evaluated lazily, but inefficient usage can still impact performance.

- Avoid recalculating the same field multiple times.
- Store intermediate results when reused.
- Use *Capture Attribute* to cache values.

Efficient field usage reduces redundant computation.

## Use Selection to Limit Work

Section anchor. ^rst-ee943e0ee2da9ed3

Restrict operations to only the necessary elements.

- Use the *Selection* input on nodes whenever possible.
- Avoid applying operations to entire geometry if only part needs modification.

This reduces the number of elements processed.

## Optimize Node Tree Structure

Section anchor. ^rst-0484baedc1b42a59

Well-structured node trees are easier to evaluate efficiently.

- Group related operations into node groups.
- Avoid unnecessary node chains.
- Remove unused nodes and connections.
- Keep data flow simple and direct.

Simpler graphs generally perform better.

## Baking

Section anchor. ^rst-503839049c2bbdf1

[Baking](baking.md) can significantly improve performance
by storing the result of expensive computations.

- Use simulation baking to cache results over time.
- Bake geometry that does not need to update every frame.
- Avoid recalculating complex node trees when results can be reused.

Baking trades flexibility for performance, so it is most useful once a setup is finalized.

## Geometry Nodes Stack Limit

Section anchor. ^rst-d7e1060151f81e2b

Geometry Nodes evaluation is subject to a stack limit.
This stack limit can be adjusted in the User Preferences if more resources are available.

- Deep or highly nested node trees may hit this limit.
- Recursive-like setups or excessive node group nesting can increase stack usage.

If the stack limit is reached, evaluation may fail or produce incomplete results.

To avoid this:

- Reduce node group nesting depth.
- Simplify overly complex node chains.
- Break large setups into smaller, separate systems when possible.

## Viewport and Evaluation Settings

Section anchor. ^rst-a2daeb53f5ee1ab1

Performance can also be affected by viewport settings.

- Lower viewport subdivision levels.
- Use simpler shading modes while working.
- Disable unnecessary modifiers during editing.

Reducing viewport load improves interactivity.

## Profiling and Debugging

Section anchor. ^rst-229e963f53f92d73

To identify bottlenecks:

- Use [bpy.types.SpaceNodeOverlay.show_timing](../../interface/controls/nodes/node_editors.md#^rst-d16a15eae421148d) overlay to find slow nodes.
- Temporarily mute nodes to isolate slow operations.
- Reduce input sizes to test performance impact.
- Use simpler geometry to compare results.

Iterative testing helps pinpoint performance issues.

## Notes

Section anchor. ^rst-427fc374f9136797

- Performance depends on hardware, especially CPU and memory bandwidth.
- Complex procedural setups may require trade-offs between quality and speed.
- Optimizing early can help avoid costly redesigns later.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/performance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/performance.html)
