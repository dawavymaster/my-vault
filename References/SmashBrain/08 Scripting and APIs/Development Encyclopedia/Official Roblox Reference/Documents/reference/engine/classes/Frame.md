---
title: Frame — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Frame.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Frame.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Frame

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Frame.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A [GuiObject](GuiObject.md) that renders as a plain rectangle, generally used as a
container.


[Frame](Frame.md) is a [GuiObject](GuiObject.md) that acts as a container for other
[GuiObjects](GuiObject.md). You can use it for UI that either displays on a
user's [screen](../../../ui/on-screen-containers.md) or on a
[surface](../../../ui/in-experience-containers.md) within the experience.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/Frame-Example.jpg)

[Frames](Frame.md) are ideal containers for responsive layouts such as
[list and flex layouts](../../../ui/list-flex-layouts.md), allowing you to
change the size of the frame and dynamically adjust how layout items fit
within it. [Frames](Frame.md) are also core [GuiObjects](GuiObject.md), so
you can customize properties such as
[BackgroundColor3](GuiObject.md),
[Transparency](GuiObject.md), apply a
[background gradient](../../../ui/appearance-modifiers.md#gradient) or
[border](../../../ui/appearance-modifiers.md#stroke), and more.


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

## Properties

### Frame.Style

Sets what the frame looks like from a selection of pre-determined styles.


Sets what the frame looks like from a selection of pre-determined styles.
See [FrameStyle](../enums/FrameStyle.md) for a description of each style.


**Type:** FrameStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#frame) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
