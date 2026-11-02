---
title: StyleSheet — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleSheet.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleSheet.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleSheet

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleSheet.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Aggregates [StyleRules](StyleRule.md) and can be linked to [DataModel](DataModel.md)
trees to apply style properties to instances.


Aggregates [StyleRules](StyleRule.md) and can be linked to [DataModel](DataModel.md)
trees to apply style properties to instances. Note that a `StyleSheet` may
exist outside the [DataModel](DataModel.md), but it cannot be derived or linked to a
[DataModel](DataModel.md) tree in such a case.


**Inherits:** [StyleBase](StyleBase.md)

**Memory Category:** Gui

## Methods

### StyleSheet:GetDerives

Returns an array of other `StyleSheets` from which the `StyleSheet` is
deriving [StyleRules](StyleRule.md) and token definitions.


Returns an array of other `StyleSheets` from which the `StyleSheet` is
deriving [StyleRules](StyleRule.md) and token definitions.


**Returns**

- result (`List<StyleSheet>`): Array of other `StyleSheets`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleSheet:SetDerives

Sets the `StyleSheet` to derive [StyleRules](StyleRule.md) and token
definitions from one or more other `StyleSheets`.


Sets the `StyleSheet` to derive [StyleRules](StyleRule.md) and token
definitions from one or more other `StyleSheets` in the order they are
listed. This method spawns the appropriate [StyleDerive](StyleDerive.md) instances
and sets their priorities to establish the specified derivations.

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local coreSheet = ReplicatedStorage:FindFirstChild("CoreSheet")

-- Create a tokens style sheet
local tokensSheet = Instance.new("StyleSheet")
tokensSheet.Name = "Tokens"
tokensSheet.Parent = ReplicatedStorage
-- Set tokens (attributes) on tokens sheet
tokensSheet:SetAttribute("LightGray", Color3.new(0.9, 0.9, 0.9))
tokensSheet:SetAttribute("DarkGray", Color3.new(0.2, 0.2, 0.2))

-- Create theme style sheets
local lightThemeSheet = Instance.new("StyleSheet")
lightThemeSheet.Name = "LightTheme"
lightThemeSheet:SetAttribute("Background", "$LightGray")
lightThemeSheet.Parent = ReplicatedStorage
local darkThemeSheet = Instance.new("StyleSheet")
darkThemeSheet.Name = "DarkTheme"
darkThemeSheet:SetAttribute("Background", "$DarkGray")
darkThemeSheet.Parent = ReplicatedStorage

-- Set theme sheets to derive from tokens sheet
lightThemeSheet:SetDerives({ tokensSheet })
darkThemeSheet:SetDerives({ tokensSheet })

local themeDerive = Instance.new("StyleDerive")
themeDerive.Parent = coreSheet
themeDerive.StyleSheet = lightThemeSheet

-- Function to dynamically change the derived theme for the core sheet
local function changeTheme()
	if themeDerive.StyleSheet == lightThemeSheet then
		themeDerive.StyleSheet = darkThemeSheet
	elseif themeDerive.StyleSheet == darkThemeSheet then
		themeDerive.StyleSheet = lightThemeSheet
	end
end
```

Note that if you've created a design using the
[Style Editor](../../../ui/styling/editor.md), the **StyleSheet** sheet in
the **Design** folder of [ReplicatedStorage](ReplicatedStorage.md) will contain a
[StyleDerive](StyleDerive.md) to the **BaseStyleSheet** also in the **Design**
folder. When setting derives with `SetDerives()`, be sure to include the
base style sheet in the spot of least priority in relation to other
`StyleSheets` in the `derives` array.


**Parameters**

- derives (`Instances`): Array of other `StyleSheets` to derive [StyleRules](StyleRule.md)
and token definitions from.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#stylesheet) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
