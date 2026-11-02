---
title: Task scheduler — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: performance-optimization/microprofiler/task-scheduler.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/microprofiler/task-scheduler.md
license: CC-BY-4.0 prose; MIT code samples
---

# Task scheduler

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/microprofiler/task-scheduler.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The **task scheduler** coordinates tasks done each frame as the game runs, even when it is paused. These tasks include detecting player input, animating characters, updating the physics simulation, and resuming scripts in a [task.wait()](../../reference/engine/libraries/task.md) state.

While there may be multiple tasks running, the task scheduler can potentially be overloaded, especially in the following situations:

- Using a custom character rig or input scheme.
- Animating parts yourself (instead of using an [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator.md%29).
- Depending heavily on precise physics.
- Replicating objects regularly.

## RunService

The most direct way to add frame-by-frame tasks is through the following members of [RunService](../../reference/engine/classes/RunService.md):

- [RunService.PreAnimation](../../reference/engine/classes/RunService.md)
- [RunService.PreSimulation](../../reference/engine/classes/RunService.md)
- [RunService.PostSimulation](../../reference/engine/classes/RunService.md)
- [RunService.Heartbeat](../../reference/engine/classes/RunService.md)
- [RunService:BindToRenderStep()](../../reference/engine/classes/RunService.md)
- [RunService.PreRender](../../reference/engine/classes/RunService.md)

## Scheduler priority

The task scheduler categorizes and completes tasks in the following order. Some tasks may not perform work in a frame, while others may run multiple times.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/task-scheduler/task-scheduler.svg)

\* Script execution during [RunService.Heartbeat](../../reference/engine/classes/RunService.md) differs depending on your game's [Workspace.SignalBehavior](../../reference/engine/classes/Workspace.md) setting. See [Deferred events](../../scripting/events/deferred.md).

## Best practices

To build performant games with efficiency in mind, note the following:

- **Don't connect/bind functions to the render step unless absolutely necessary.**
  Only tasks that must be done after input but before rendering should be done in such a way, like camera movement. For strict control over order, use [BindToRenderStep()](../../reference/engine/classes/RunService.md) instead of [PreRender](../../reference/engine/classes/RunService.md).

- **Manage physical states carefully.**
  [PreSimulation](../../reference/engine/classes/RunService.md) happens **before** physics, while [PostSimulation](../../reference/engine/classes/RunService.md) happens **after** physics. Therefore, gameplay logic that affects the physics state should be done in [PreSimulation](../../reference/engine/classes/RunService.md), such as setting the [Velocity](../../reference/engine/classes/BasePart.md) of parts. In contrast, gameplay logic that relies on or reacts to the physics state should be handled in [PostSimulation](../../reference/engine/classes/RunService.md), such as reading the [Position](../../reference/engine/classes/BasePart.md) of parts to detect when they enter defined zones.

- **Motor6D transform changes should be done on the PreSimulation event.**
  If you don't, [Animators](../../reference/engine/classes/Animator.md) will overwrite changes on the next frame. Even without an [Animator](../../reference/engine/classes/Animator.md), [PreSimulation](../../reference/engine/classes/RunService.md) is the last Luau event fired before [Motor6D.Transform](../../reference/engine/classes/Motor6D.md) is applied to part positions.

Related: [Subject index](../../../Indexes/performance-optimization.md) · [Reference home](../../../INDEX.md)
