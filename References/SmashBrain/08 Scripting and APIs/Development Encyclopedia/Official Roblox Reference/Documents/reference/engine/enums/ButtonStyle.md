---
title: ButtonStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ButtonStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ButtonStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ButtonStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ButtonStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used by [GuiButton.Style](../classes/GuiButton.md) to set a special hardcoded appearance.


Used by [GuiButton.Style](../classes/GuiButton.md) to set a special hardcoded appearance.

These should generally be avoided in favor of setting other appearance
properties, but they can be useful for wireframing.

Despite the Roblox naming, these are not used by any official Roblox UI.


## Items

### Custom

The button will respect the [GuiObject.BorderColor3](../classes/GuiObject.md) and
[GuiObject.BackgroundColor3](../classes/GuiObject.md) properties.


**Value:** 0

### RobloxButtonDefault

A black background with a red border, and rounded corners.


**Value:** 1

### RobloxButton

A black background with a grey border, and rounded corners.


**Value:** 2

### RobloxRoundButton

A grey background with rounded corners, and a slight drop shadow.


**Value:** 3

### RobloxRoundDefaultButton

A blue background with rounded corners, and a slight drop shadow.


**Value:** 4

### RobloxRoundDropdownButton

A white background with a thin grey border, rounded corners, and a slight
drop shadow.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
