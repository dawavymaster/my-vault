---
title: MicroProfiler walkthrough — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: performance-optimization/microprofiler/use-microprofiler.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/microprofiler/use-microprofiler.md
license: CC-BY-4.0 prose; MIT code samples
---

# MicroProfiler walkthrough

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/microprofiler/use-microprofiler.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

This walkthrough shows how to use the MicroProfiler to find a problematic aspect of a game and identify the root cause. Download the game, **Open from File** in Studio, and follow along.

<a href="../../assets/optimization/microprofiler/RaycastSpam.rbxl">
  <Button variant="contained">Download the game</Button>
</a>




## Identify the issue

1. After you open the game in Studio, start testing it with <kbd>F5</kbd> or the **Play** button.

1. The frame rate feels decent, but not as smooth as it should be for a game of this size and scope. Press <kbd>Ctrl</kbd><kbd>Shift</kbd><kbd>F5</kbd> (<kbd>⌘</kbd><kbd>Shift</kbd><kbd>F5</kbd>) to show the **Performance Summary** overlay.

   [Upstream media: Performance summary showing 45 FPS.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-framerate.png)

   Note that the frame rate is below 60 frames per second (FPS).

1. Open the MicroProfiler by pressing <kbd>Ctrl</kbd><kbd>Alt</kbd><kbd>F6</kbd> (<kbd>⌘</kbd><kbd>⌥</kbd><kbd>F6</kbd>).

   [Upstream media: The MicroProfiler after opening it.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-bar-graph.png)

   Note that the frame times are **consistent**—the bars are roughly the same height—so whatever is causing the low frame rate is running every single frame as opposed to running occasionally and causing frame time spikes.

1. Pause the MicroProfiler by pressing <kbd>Ctrl</kbd><kbd>P</kbd> (<kbd>⌘</kbd><kbd>P</kbd>). Pausing with the keyboard shortcut opens [detailed mode](modes.md#detailed-mode).

1. Click and drag to pan the graph. Note how one particular task in the worker threads seems to be using a lot of processing time compared to the main thread. Hover over [RunService.Stepped](../../reference/engine/classes/RunService.md) and note how long it's taking to render.

   [Upstream media: Detailed mode with long labels for processes.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-stepped.png)

1. Stacked bars in the timeline indicate a hierarchy of code, so keep hovering on lower and lower layers to try and identify the issue.

   [Upstream media: On-hover details for various processes, with LocalScript highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-localscript.png)

   [Upstream media: On-hover details for various processes, with Raycast highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-raycast-label.png)

   Note the `LocalScript` label, which indicates the name of the script, and the `Raycast` label, which indicates that the problem might be related to raycasting.

## Create troubleshooting labels

Now that the MicroProfiler has provided a starting point, you can troubleshoot the problematic code.

1. Stop the play test and filter the Explorer window for `localscript` to find the file.

   [Upstream media: A view of filtering in the Explorer window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-explorer-filter.png)

   A search for `raycast` indicates that this portion of code is probably the culprit for the game's poor performance:

   ```lua
   local RAYS_PER_SECOND = 1500

   local function onStepped()

   	for _ = 1, RAYS_PER_SECOND do
   		local startPosition = getRandomPosition()
   		local endPosition = getRandomPosition()
   		local direction = endPosition - startPosition

   		Workspace:Raycast(
            startPosition,
            endPosition
         )
   	end

   end

   RunService.Stepped:Connect(onStepped)
   ```

   Specifically, you can see that the code is casting 1,500 rays per second in random directions.

1. To verify that this portion of code is causing the rendering delay, wrap the contents of the function with [debug.profilebegin()](../../reference/engine/libraries/debug.md) and [debug.profileend()](../../reference/engine/libraries/debug.md):

   ```lua
   local function onStepped()

      debug.profilebegin("Raycast Spam")

      for _ = 1, RAYS_PER_SECOND do
         local startPosition = getRandomPosition()
         local endPosition = getRandomPosition()
         local direction = endPosition - startPosition

         Workspace:Raycast(
            startPosition,
            endPosition
         )
      end

      debug.profileend()

   end
   ```

## Confirm and fix the issue

1. Start testing the game, and open the MicroProfiler again.

1. Note how the MicroProfiler now shows the custom label, indicating that this function was indeed the root cause.

   [Upstream media: MicroProfiler detailed view with ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-spam.png)

1. Stop the play test.

1. Delete or comment out the `onStepped()` function and the `RunService.Stepped:Connect(onStepped)` connection.

1. Start testing the game again, and check the **Performance Summary** again.

   [Upstream media: Performance summary showing 60 FPS.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/microprofiler/micro-tut-framerate2.png)

   Note the huge improvement to frame rate and corresponding drop in frame times on the MicroProfiler graph.

Related: [Subject index](../../../Indexes/performance-optimization.md) · [Reference home](../../../INDEX.md)
