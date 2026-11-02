---
title: Text & image labels — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/labels.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/labels.md
license: CC-BY-4.0 prose; MIT code samples
---

# Text & image labels

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/labels.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import TextFiltering from '../includes/text-filtering/text-filtering.md'

**Labels** are [GuiObjects](../reference/engine/classes/GuiObject.md) that let you display customizable text and images [on‑screen](on-screen-containers.md) or [in-game](in-experience-containers.md). There are two types of labels:

- A [TextLabel](../reference/engine/classes/TextLabel.md) is a rectangle with text that you can style through customizable properties. This is the primary way to display text in a game.

- An [ImageLabel](../reference/engine/classes/ImageLabel.md) is a rectangle with an image [asset](../projects/assets/index.md) that you can style through customizable properties. Alongside [textures and decals](../parts/textures-decals.md), this lets you display images in a game.

## Create labels on the screen

Labels on a screen are useful for things like displaying images of characters
with dialog.

To add a label to a screen:

1. In the **Explorer** window, select **StarterGui** and add a **ScreenGui**.

   1. Hover over StarterGui and click the &CirclePlus; button. A contextual menu displays.

   1. From the menu, insert a **ScreenGui**.

2. Select the new **ScreenGui** and add a label.

   1. Hover over **ScreenGui** and click the &CirclePlus; button. A contextual menu displays.

   1. From the menu, insert a **TextLabel** or **ImageLabel**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-Screen-New.jpg)

## Create labels on part faces

Labels on a part are useful for things like creating billboards, posters, and
wallpaper.

To add a label to the face of a part:

1. In the **Explorer** window, insert a **SurfaceGui** onto the part.

   1. Hover over the part instance and click the &CirclePlus; button. A contextual menu displays.

   1. From the menu, insert a **SurfaceGui**.

2. Select the new **SurfaceGui** and add a label.

   1. Hover over the **SurfaceGui** and click the &CirclePlus; button. A contextual menu displays.

   1. From the menu, insert a **TextLabel** or **ImageLabel**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/button-text-input/ImageButton-SurfaceGui-New.jpg)

   

   If you don't see the button, try [choosing a different face](../parts/textures-decals.md#choose-a-face) in the <b>Face</b> property of the <b>SurfaceGui</b>.
   


## Adjust ImageLabel properties

All images within an [ImageLabel](../reference/engine/classes/ImageLabel.md) must be assets that have been [imported](../projects/assets/manager.md#asset-import) to Studio. While the image automatically scales to fit the area of the rectangle, the image looks best when it displays at its native resolution.

You can customize the visual appearance of an image with the following
properties:

- [ImageColor3](../reference/engine/classes/ImageLabel.md)

- [ImageTransparency](../reference/engine/classes/ImageLabel.md)

- [BackgroundTransparency](../reference/engine/classes/GuiObject.md)

For example, to display only the image and hide the rectangle, set the [BackgroundTransparency](../reference/engine/classes/GuiObject.md) property to `1`.

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
