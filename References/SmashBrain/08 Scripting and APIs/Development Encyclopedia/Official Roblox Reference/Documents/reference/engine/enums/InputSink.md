---
title: InputSink — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/InputSink.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputSink.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InputSink

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/InputSink.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how a [GuiObject](../classes/GuiObject.md) or [GuiButton](../classes/GuiButton.md) absorbs pointer and
activation input events relative to GUI elements beneath it.


Controls how a [GuiObject](../classes/GuiObject.md) or [GuiButton](../classes/GuiButton.md) absorbs pointer and
activation input events relative to GUI elements layered beneath it. Use this
enum with the [GuiObject.InputSink](../classes/GuiObject.md) property, which defaults to
[InputSink.None](InputSink.md) on [GuiObject](../classes/GuiObject.md) and [InputSink.Activate](InputSink.md) on
[GuiButton](../classes/GuiButton.md).


## Items

### None

The element does not sink any input events; pointer and activation events
pass through to elements beneath it.


**Value:** 0

### Activate

The element sinks activation input (button presses and taps) but allows
hover, `MouseEnter`, and `MouseLeave` events to pass through to elements
beneath it.


**Value:** 1

### All

The element sinks all input events, preventing them from reaching any GUI
element beneath it.


**Value:** 100

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
