---
title: Frames — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/frames.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/frames.md
license: CC-BY-4.0 prose; MIT code samples
---

# Frames

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/frames.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import Clipping from '../includes/ui/clipping.md'

Basic [Frames](../reference/engine/classes/Frame.md) act as containers for other [GuiObjects](../reference/engine/classes/GuiObject.md) such as [labels](labels.md) and [buttons](buttons.md). You can apply frames to display on a user's [screen](on-screen-containers.md) or on a [surface](in-experience-containers.md) within the game.

[Upstream media: Example Frame on the screen containing a TextLabel, TextBox, and ImageButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/Frame-Example.jpg)

Frames are ideal containers for responsive layouts such as [list and flex layouts](list-flex-layouts.md), allowing you to change the size of the frame and dynamically adjust how layout items fit within it. [Frames](../reference/engine/classes/Frame.md) are also core [GuiObjects](../reference/engine/classes/GuiObject.md), so you can customize properties such as [BackgroundColor3](../reference/engine/classes/GuiObject.md), [Transparency](../reference/engine/classes/GuiObject.md), apply a [background gradient](appearance-modifiers.md#gradient) or [border](appearance-modifiers.md#stroke), and more.

Aside from their common use as containers, you can also use [Frames](../reference/engine/classes/Frame.md) for UI design. For example, as a visual separator between other UI elements, you can scale a frame to be thin and long until it becomes a line.



See also [scrolling frames](scrolling-frames.md), [viewport frames](viewport-frames.md), and [video frames](video-frames.md) as specialty frame types with unique built‑in capabilities.



## Clipping

<Clipping components={props.components} />

## Automatic sizing

Frames can be set to [automatically size](size-modifiers.md#automatic-sizing) depending on their content. To achieve this, set the frame's [Size](../reference/engine/classes/Frame.md) to the **minimum** width and/or height, then set its [AutomaticSize](../reference/engine/classes/Frame.md) property to either [X](../reference/engine/enums/AutomaticSize.md), [Y](../reference/engine/enums/AutomaticSize.md), or [XY](../reference/engine/enums/AutomaticSize.md) depending on which axes automatic sizing should apply to. Once set, the frame will automatically resize based on the size of [GuiObjects](../reference/engine/classes/GuiObject.md) and layouts within it.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
