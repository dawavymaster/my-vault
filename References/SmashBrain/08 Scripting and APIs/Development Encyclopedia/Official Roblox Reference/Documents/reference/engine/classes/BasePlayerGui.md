---
title: BasePlayerGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BasePlayerGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePlayerGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BasePlayerGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BasePlayerGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

`BasePlayerGui` is an abstract class which the GUI drawing storage classes
inherit from.


`BasePlayerGui` is an abstract class that all GUI drawing storage classes
inherit from.


**Inherits:** [Instance](Instance.md)

**Descendants:** [CoreGui](CoreGui.md), [PlayerGui](PlayerGui.md), [StarterGui](StarterGui.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Methods

### BasePlayerGui:GetGuiObjectsAtPosition

Returns a list of all [GuiObject](GuiObject.md) instances occupying the given


Takes a screen position and returns a list of all the [GuiObject](GuiObject.md)
instances which are occupying that screen position, sorted in the order
they appear on screen from top to bottom as the first and last index,
respectively. The main use case is to get GUI objects under the player's
mouse or touch inputs to allow for selection or highlighting.

Since the child classes of [BasePlayerGui](BasePlayerGui.md) inherit this function, it
can be fired by container classes such as [PlayerGui](PlayerGui.md) and
[StarterGui](StarterGui.md).


**Code Samples:** ["selecting-guis-at-a-position"]

**Parameters**

- x (`int`): The **X** position on the screen relative to the top-left corner after
the GUI inset is applied (see [GuiService:GetGuiInset()](https://create.roblox.com/docs/reference/engine/classes/GuiService.md%29).


- y (`int`): The **Y** position on the screen relative to the top-left corner after
the GUI inset is applied (see [GuiService:GetGuiInset()](https://create.roblox.com/docs/reference/engine/classes/GuiService.md%29).


**Returns**

- result (`Instances`): A table of the [GuiObject](GuiObject.md) instances that occupy the given
screen space.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#baseplayergui) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
