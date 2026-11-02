---
title: Page layouts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/page-layouts.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/page-layouts.md
license: CC-BY-4.0 prose; MIT code samples
---

# Page layouts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/page-layouts.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

When you parent a [UIPageLayout](../reference/engine/classes/UIPageLayout.md) to a UI container, every sibling [GuiObject](../reference/engine/classes/GuiObject.md) becomes a unique page that you can transition to through scripting. This layout is useful when you want to create user interfaces such as tabbed modals, tutorials, or character customization screens.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/UIPageLayout.png)

After you create multiple pages within the [UIPageLayout](../reference/engine/classes/UIPageLayout.md), you need to use scripting to transition from page to page. For example, the following code, pasted into a client‑side sibling [Script](../reference/engine/classes/Script.md) of the layout, transitions forward and then backward between the pages every two seconds.

```lua
local frame = script.Parent

local pageLayout = frame:FindFirstChildWhichIsA("UIPageLayout")

task.wait(2)
pageLayout:Next()

task.wait(2)
pageLayout:Next()

task.wait(2)
pageLayout:Previous()

task.wait(2)
pageLayout:Previous()
```

If you want to view pages while editing in Studio, you can use the [Command Bar](../studio/ui-overview.md#command-bar) to navigate from one page to another, letting you review where you need to make changes without having to play your game each time.

1. In the [Explorer](../studio/explorer.md) window hierarchy, select the [UIPageLayout](../reference/engine/classes/UIPageLayout.md) object.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/UIPageLayout.png)

2. Open the [Command Bar](../studio/ui-overview.md#command-bar).
3. Input any of the following commands and press <kbd>Enter</kbd>.

   <table>
	<thead>
     <tr>
       <td>Action</td>
       <td>Command</td>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>**Next Page**</td>
       <td>`game:GetService("Selection"):Get()[1]:Next()`</td>
     </tr>
     <tr>
       <td>**Previous Page**</td>
       <td>`game:GetService("Selection"):Get()[1]:Previous()`</td>
     </tr>
     <tr>
       <td>**First Page**</td>
       <td>`game:GetService("Selection"):Get()[1]:JumpToIndex(0)`</td>
     </tr>
   </tbody>
   </table>

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
