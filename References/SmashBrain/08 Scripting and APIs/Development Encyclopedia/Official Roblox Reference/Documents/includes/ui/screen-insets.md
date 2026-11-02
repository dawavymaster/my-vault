---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/ui/screen-insets.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/screen-insets.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/ui/screen-insets.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Modern phones take advantage of the entire screen but typically include notches, cutouts, and other elements that occupy screen space. Every Roblox game also includes the **top bar controls** for quick access to the main menu, [chat](../../chat/in-experience-text-chat.md), [leaderboard](../../players/leaderboards.md), and more.

[Upstream media: Mobile device showing Roblox top bar buttons and device cutout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/Top-Bar-Cutout.png)

To ensure players can see and access all UI easily and without obstruction, Roblox provides the [ScreenInsets](../../reference/engine/classes/ScreenGui.md) property which controls the **safe area** insets for the contents of a [ScreenGui](../../reference/engine/classes/ScreenGui.md).





### CoreUISafeInsets


The default of [CoreUISafeInsets](../../reference/engine/enums/ScreenInsets.md) keeps all descendant [GuiObjects](../../reference/engine/classes/GuiObject.md) inside the core UI safe area, clear of the top bar buttons and other screen cutouts. This setting is recommended if the [ScreenGui](../../reference/engine/classes/ScreenGui.md) contains interactive UI elements.

[Upstream media: Mobile device showing the core UI safe area.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/CoreUISafeInsets.png)




### DeviceSafeInsets


A setting of [DeviceSafeInsets](../../reference/engine/enums/ScreenInsets.md) guarantees that no descendant [GuiObjects](../../reference/engine/classes/GuiObject.md) are occluded by any device screen cutouts such as the camera notch, although no inset is added for Roblox core UI elements like the top bar buttons.

[Upstream media: Mobile device showing the device safe area.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/DeviceSafeInsets.png)




### TopbarSafeInsets


A setting of [TopbarSafeInsets](../../reference/engine/enums/ScreenInsets.md) keeps all descendant [GuiObjects](../../reference/engine/classes/GuiObject.md) between the top bar controls and the right edge of the device safe area. The [ScreenGui](../../reference/engine/classes/ScreenGui.md) will then automatically flex in horizontal size based on the top bar's content.

[Upstream media: Mobile device showing the top bar safe area within the Roblox controls.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/TopbarSafeInsets.png)




### None


No insets are added to the fullscreen area. This mode may result in UI that is obscured or completely hidden by device notches and cutouts, so you should only use it for a [ScreenGui](../../reference/engine/classes/ScreenGui.md) that contains non‑interactive content like background images.

[Upstream media: Mobile device showing the entire screen region with no account for safe areas.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/None.png)

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
