---
title: StudioTheme — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StudioTheme.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTheme.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StudioTheme

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioTheme.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A collection of colors that make up a Roblox Studio theme, letting a plugin
query the color of a Studio UI element for the theme the user currently has
active.


A **StudioTheme** represents one of Roblox Studio's UI color themes, such as
the built-in **Light** and **Dark** themes, as a palette of colors loaded from
the theme's definition. Each color is identified by a
[StudioStyleGuideColor](../enums/StudioStyleGuideColor.md) element (the UI element) together with a
[StudioStyleGuideModifier](../enums/StudioStyleGuideModifier.md) (the element's state, which defaults to
`Default`), so a plugin can match its appearance to whichever theme the user
currently has active.

Access the currently active theme through [Studio.Theme](Studio.md), then call
[StudioTheme:GetColor()](StudioTheme.md) to look up an individual color:

```lua
local theme = settings().Studio.Theme
local color = theme:GetColor(Enum.StudioStyleGuideColor.MainBackground)
```

Because a user can switch the active theme at any time, listen for
[Studio.ThemeChanged](Studio.md) to refresh your plugin's colors when the theme
changes.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### StudioTheme:GetColor

Returns the color corresponding to the arguments provided.


The **GetColor()** function returns the [Color3](../datatypes/Color3.md) corresponding to
the arguments provided. For instance, if you would like to get the
[Color3](../datatypes/Color3.md) of the Studio "MainButton" when it's **disabled**, you
can use the following code:

```lua
settings().Studio.Theme:GetColor(Enum.StudioStyleGuideColor.MainButton, Enum.StudioStyleGuideModifier.Disabled)
```

See the [StudioStyleGuideColor](../enums/StudioStyleGuideColor.md) reference for a list of Studio
elements and [StudioStyleGuideModifier](../enums/StudioStyleGuideModifier.md) for a list of modifiers.


**Parameters**

- styleguideitem (`StudioStyleGuideColor`): The element you want to get the theme color for.


- modifier (`StudioStyleGuideModifier`): The modifier you want to place on the `StyleGuideColor` element.


**Returns**

- result (`Color3`): The corresponding Color3 theme value.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#studiotheme) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
