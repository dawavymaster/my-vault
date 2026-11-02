---
title: Adaptive timestepping — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: physics/adaptive-timestepping.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/adaptive-timestepping.md
license: CC-BY-4.0 prose; MIT code samples
---

# Adaptive timestepping

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/physics/adaptive-timestepping.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The Roblox physics engine simulates all parts inside the 3D workspace through Newton's second law of motion. This law of motion is solved over time via **timesteps** and a single timestep is done within a **worldstep** in Roblox.

By default, Roblox simulates physics at 240&nbsp;Hz. Given cycles of approximately 60 frames per second, around 4&nbsp;worldsteps are advanced per frame. With **adaptive timestepping**, the physics engine automatically assigns parts to three "solver&nbsp;islands" by varying their simulation timestep, with an emphasis on 60&nbsp;Hz for best performance. However, parts that are "harder" to solve will use a faster timestep like 240&nbsp;Hz to ensure physical stability.

[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/Diagram-Labels.png)

Assignment criterions are subject to change, but parts assigned to the 240&nbsp;Hz island include [assemblies](assemblies.md) with high velocity values, high acceleration values, and complex mechanisms that are hard to solve.

## Enable adaptive mode

To enable adaptive timestepping in Studio:

1. In the **Explorer** window, select the **Workspace** object.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/Workspace.png)

2. In the **Properties** window, locate **PhysicsSteppingMethod** and select **Adaptive**.

   [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/PhysicsSteppingMethod-Adaptive.png)

To observe the timestepping process in action, you can open the Studio **Microprofiler** (<kbd>Ctrl</kbd><kbd>F6</kbd>; <kbd>⌘</kbd><kbd>F6</kbd>). Once the game is running, press <kbd>Ctrl</kbd><kbd>P</kbd> (<kbd>⌘</kbd><kbd>P</kbd>) to pause at the current frame.

Under the scope named **physicsStepped**, observe that the scope name of **worldStep** now reads **worldStep&nbsp;-&nbsp;Adaptive**.

[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/Adaptive-Timestepping-Microprofiler-A.png)

Hovering your cursor above **LDLPGSSolver::solve** will reveal the status of how many islands belong in each frequency bucket; **1dt&nbsp;Islands**&nbsp;(240&nbsp;Hz), **2dt&nbsp;Islands**&nbsp;(120&nbsp;Hz) and **4dt&nbsp;Islands**&nbsp;(60&nbsp;Hz).

[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/Adaptive-Timestepping-Microprofiler-B.png)

## Debug visualization

During testing, it may be useful to visualize frequencies for simulated parts. To enable this option:

1. Open [Studio Settings](../studio/setup.md#customization).
2. From the **Physics** tab, enable **Are Timesteps Shown**.

Once enabled, simulated parts will be outlined by their current simulation rate. If a part stops being simulated, either via the [sleep system](sleep-system.md) or a network ownership change, the part will no longer be outlined.

[Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/Diagram-Labels.png)



  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/adaptive-timestepping/Adaptive-Timestepping.mp4)

  
Simulated parts outlined by the color representing their current simulation rate




## Fixed-rate scenarios

Adaptive timestepping can improve physics performance by up to 2.5 times and it is recommended in most cases. However, some games should use **Fixed** mode (240&nbsp;Hz), including:

Games that require highly accurate simulations and stability, such as racing games, "destruction" simulations, or games featuring complex mechanisms like tanks.

Simulations where most parts default to the 240&nbsp;Hz solver island (red outlines during [debugging](#debug-visualization)). When 240&nbsp;Hz islands interact with islands of different frequencies (60&ndash;120&nbsp;Hz), those islands are converted to 240&nbsp;Hz with an overhead that may negate any performance gains resulting from adaptive timestepping.

Related: [Subject index](../../Indexes/physics.md) · [Reference home](../../INDEX.md)
