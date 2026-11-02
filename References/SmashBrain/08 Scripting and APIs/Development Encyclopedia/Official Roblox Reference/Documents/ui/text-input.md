---
title: Text input fields — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/text-input.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/text-input.md
license: CC-BY-4.0 prose; MIT code samples
---

# Text input fields

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/text-input.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import TextFiltering from '../includes/text-filtering/text-filtering.md'

A [TextBox](../reference/engine/classes/TextBox.md) is a rectangle that allows a user to provide text input while it's in focus. When you [script](#script-text-inputs) a [TextBox](../reference/engine/classes/TextBox.md), you can use it as a search bar or an input field on a form. To help users know what type of text they should input, you can also provide a prompt through the [PlaceholderText](../reference/engine/classes/TextBox.md) property.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/TextBox-Example.jpg)

Because these objects are [GuiObjects](../reference/engine/classes/GuiObject.md), you can customize
properties such as [BackgroundColor3](../reference/engine/classes/GuiObject.md),
[BorderMode](../reference/engine/classes/GuiObject.md),
[Transparency](../reference/engine/classes/GuiObject.md), and
[Rotation](../reference/engine/classes/GuiObject.md) to fit the aesthetics of your game.

## Create text inputs on the screen

A [TextBox](../reference/engine/classes/TextBox.md) on a screen is useful for
things like an input field for a form.

To add a [TextBox](../reference/engine/classes/TextBox.md) to a screen:

1. In the **Explorer** window, select **StarterGui** and add a **ScreenGui**.

   1. Hover over StarterGui and click the &CirclePlus; button. A contextual menu displays.

   1. Insert a **ScreenGui**.

2. Select the new **ScreenGui** and add a **TextBox**.

   1. Hover over **ScreenGui** and click the &CirclePlus; button. A contextual menu displays.

   1. Insert a **TextBox**.

## Create text inputs on part faces

To add a [TextBox](../reference/engine/classes/TextBox.md) to the face of a part:

1. In the **Explorer** window, select **StarterGui** and add a **SurfaceGui**.

   1. Hover over StarterGui and click the &CirclePlus; button. A contextual menu displays.

   1. Insert a **ScreenGui**.

2. Select the new **SurfaceGui** and add a **TextBox**.

   1. Hover over **SurfaceGui** and click the &CirclePlus; button. A contextual menu displays.

   1. Insert a **TextBox**.

3. Adorn the **SurfaceGui** to the **part** on which you want to display the **TextBox**.

   1. In the **Properties** window, select the **Adornee** property. Your cursor changes.

   1. In the **Explorer** window, select the part.



  If you don't see the [TextBox](../reference/engine/classes/TextBox.md), try [choosing a different face](../parts/textures-decals.md#choose-a-face) in the <b>Face</b> property of the <b>SurfaceGui</b>.



## Script text inputs

Like [buttons](buttons.md), you can script any action for a [TextBox](../reference/engine/classes/TextBox.md) object when a user interacts with it. For example, the following script connects the [FocusLost](../reference/engine/classes/TextBox.md) event which fires when the user presses the <kbd>Enter</kbd> button or clicks outside the box. If `enterPressed` is `true`, meaning the user submitted the input instead of merely clicking outside the box, the script prints the contents of the entry to the [Output](../studio/output.md) window.

```lua title="Basic Text Input Handling"
local textBox = script.Parent

local function onFocusLost(enterPressed, inputObject)
	if enterPressed then
		print(textBox.Text)
	end
end

textBox.FocusLost:Connect(onFocusLost)
```

As another example, you might want to allow only numbers in a [TextBox](../reference/engine/classes/TextBox.md). The following code uses the [TextBox.GetPropertyChangedSignal](../reference/engine/classes/TextBox.md) event to detect when the [TextBox.Text](../reference/engine/classes/TextBox.md) changes, such as when a user starts typing, then it uses the [string.gsub()](../reference/engine/libraries/string.md) function to disallow non‑numbers.

```lua title="Restricting Text Input to Numbers"
local textBox = script.Parent

local function allowOnlyNumbers()
	textBox.Text = string.gsub(textBox.Text, "%D", "")
end

textBox:GetPropertyChangedSignal("Text"):Connect(allowOnlyNumbers)
```

## Text filtering

<TextFiltering components={props.components} context="characters/strings that users input through text inputs" />

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
