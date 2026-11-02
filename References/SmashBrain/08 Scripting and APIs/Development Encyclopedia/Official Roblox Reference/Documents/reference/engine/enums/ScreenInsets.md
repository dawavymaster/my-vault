---
title: ScreenInsets — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScreenInsets.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenInsets.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScreenInsets

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScreenInsets.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Insets associated with various screen safe areas.


This enum specifies screen edge insets that are associated with a particular
screen safe area. The insets are relative to the **fullscreen area**, meaning
the rectangular region that encompasses all visible pixels on the screen.

[Upstream media: Mobile device screen showing inset regions.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/Inset-Regions-All.png)


## Items

### None

No insets are added to the fullscreen area. This mode may result in UI
that is obscured or completely hidden by device notches and cutouts, so
you should only use it for a [ScreenGui](../classes/ScreenGui.md) that contains
non‑interactive content like background images.


**Value:** 0

### DeviceSafeInsets

Device safe area insets are added to the fullscreen area. The resulting
area is guaranteed to not be occluded by any **device** screen cutouts
such as the camera notch, although no inset is added for Roblox core UI
elements like the top bar buttons. As a result, it's recommended that you
use `CoreUISafeInsets` for a [ScreenGui](../classes/ScreenGui.md) whose contents should
remain unobscured by both device cutouts **and** core screen elements.


**Value:** 1

### CoreUISafeInsets

Core UI insets are added to the `DeviceSafeInsets` area, resulting in an
area guaranteed to be unobscured by both device screen cutouts and Roblox
core UI elements like the top bar buttons. This mode is recommended for
any [ScreenGui](../classes/ScreenGui.md) that contains interactive and/or important UI
elements such as buttons and status messages.


**Value:** 2

### TopbarSafeInsets

Top bar safe area insets are added to the `DeviceSafeInsets` area,
resulting in an area guaranteed to be unobscured by both device screen
cutouts and Roblox core UI elements like the experience controls. Unlike
`CoreUISafeInsets`, this area's position and size is dynamic and is
limited to the space available within the top bar area itself, outside of
`CoreUISafeInsets`. See the [GuiService.TopbarInset](../classes/GuiService.md) property which
represents the absolute size and position of the unobstructed area within
the top bar space.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
