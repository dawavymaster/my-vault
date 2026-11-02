---
title: CSS Comparisons — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/styling/css-comparisons.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/css-comparisons.md
license: CC-BY-4.0 prose; MIT code samples
---

# CSS Comparisons

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/css-comparisons.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

import BetaAlert from '../../includes/beta-features/beta-alert.md'

Most CSS concepts map to Roblox styling concepts. The following examples show how CSS and HTML align with Luau and Roblox classes/properties.

To test each of the following Luau script examples:

1. In the [Explorer](../../studio/explorer.md), create the following:

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/CSS-Test-Setup.png)

	 1. [StyleSheet](../../reference/engine/classes/StyleSheet.md) instance inside [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md).
	 2. [ScreenGui](../../reference/engine/classes/ScreenGui.md) container in [StarterGui](../../reference/engine/classes/StarterGui.md).
	 3. [LocalScript](../../reference/engine/classes/LocalScript.md) instance inside the [ScreenGui](../../reference/engine/classes/ScreenGui.md).
	 4. [StyleLink](../../reference/engine/classes/StyleLink.md) object inside the [ScreenGui](../../reference/engine/classes/ScreenGui.md).

2. In the [LocalScript](../../reference/engine/classes/LocalScript.md), paste the following supporting code:

		```lua title="LocalScript"
		local CollectionService = game:GetService("CollectionService")
		local ReplicatedStorage = game:GetService("ReplicatedStorage")

		local coreSheet = ReplicatedStorage:FindFirstChildWhichIsA("StyleSheet")
		local screenGui = script.Parent
		local styleLink = screenGui:FindFirstChildWhichIsA("StyleLink")
		styleLink.StyleSheet = coreSheet
		```

3. For each example below, paste the **Luau** code lines following the supporting lines 1–7.

## Selectors

The [Selector](../../reference/engine/classes/StyleRule.md) property of a [StyleRule](../../reference/engine/classes/StyleRule.md) specifies which instances the rule should affect. The following selector types map from CSS to Luau and can be used with combinators.

### Element

Equivalent to CSS element selectors are Roblox **class selectors** which select all instances of a given [GuiObject](../../reference/engine/classes/GuiObject.md) class, for example [Frame](../../reference/engine/classes/Frame.md), [ImageLabel](../../reference/engine/classes/ImageLabel.md), [TextButton](../../reference/engine/classes/TextButton.md), etc.





<GridContainer numColumns="2">
	

	```text title="CSS"
	button {
		background-color: #335FFF;
		color: #E1E1E1;
		width: 15%;
		height: 40px;
		border: none;
	}
	```
	

	

	```text title="HTML"
	<button>Main Menu</button>
	```
	

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = "TextButton" -- Roblox class selector
	rule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.15, 0, 0, 40),
		BorderSizePixel = 0
	})

	local button = Instance.new("TextButton")
	button.Text = "Main Menu"
	button.Parent = screenGui
	```





### Class

The Roblox equivalent to CSS `class` selectors are **tag selectors** which utilize [tags](../../studio/properties.md#instance-tags) applied through [CollectionService](../../reference/engine/classes/CollectionService.md).





<GridContainer numColumns="2">
	

	```text title="CSS"
	.button-primary {
		background-color: #335FFF;
		color: #E1E1E1;
	}
	```
	

	

	```text title="HTML"
	<button class="button-primary">Main Menu</button>
	```
	

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = ".ButtonPrimary" -- Roblox tag selector
	rule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		AutomaticSize = Enum.AutomaticSize.XY
	})

	local button = Instance.new("TextButton")
	button.Text = "Main Menu"
	button.Parent = screenGui
	-- Apply tag to button
	CollectionService:AddTag(button, "ButtonPrimary")
	```





### Identifier

The closest Roblox comparison to CSS `id` is the `#[name]` selector which selects according to the value of [Instance.Name](../../reference/engine/classes/Instance.md). Unlike the W3C specification of the `id` attribute, names are not expected to be unique.





<GridContainer numColumns="2">
	

	```text title="CSS"
	#modal-frame {
		background-color: #000022;
		opacity: 0.5;
		width: 50%;
		min-height: 100px;
	}
	```
	

	

	```text title="HTML"
	<div id="modal-frame"></div>
	```
	

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = "#ModalFrame" -- Instance name selector
	rule:SetProperties({
		BackgroundColor3 = Color3.fromHex("000022"),
		BackgroundTransparency = 0.5,
		Size = UDim2.new(0.5, 0, 0, 100),
		AutomaticSize = Enum.AutomaticSize.Y
	})

	local frame = Instance.new("Frame")
	frame.Parent = screenGui
	-- Rename frame to match selector
	frame.Name = "ModalFrame"
	```





## Combinators

Combinators let you mix basic [selectors](#selectors) to match deeper hierarchy relationships.

### Child

The child selector of `>` is identical between CSS and Roblox.





<GridContainer numColumns="2">
	

	```text title="CSS"
	.menu-container {
		width: 25%;
	}

	.menu-container > button {
		background-color: #335FFF;
		color: #E1E1E1;
		width: 80%;
		height: 40px;
		border: none;
	}
	```
  

	

	```text title="HTML"
	<div class="menu-container">
		<button>Options</button>
	</div>
	```
	

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = ".MenuContainer > TextButton" -- Child selector
	rule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.8, 0, 0, 40),
		BorderSizePixel = 0
	})

	-- Create menu container
	local menuContainer = Instance.new("Frame")
	menuContainer.Size = UDim2.new(0.25, 0, 0, 0)
	menuContainer.AutomaticSize = Enum.AutomaticSize.Y
	menuContainer.Parent = screenGui
	-- Apply tag
	CollectionService:AddTag(menuContainer, "MenuContainer")

	-- Create button
	local button = Instance.new("TextButton")
	button.Text = "Options"
	-- Set menu container as parent of button
	button.Parent = menuContainer
	```





### Descendant

Unlike the CSS whitespace syntax, for example 
`.menu-container button`
 seen here, Roblox uses the `>>` combinator to indicate a descendant relationship.





<GridContainer numColumns="2">
	

	```text title="CSS"
	.menu-container {
		width: 25%;
	}

	.sub-container {
		width: 75%;
	}

	.menu-container button {
		background-color: #335FFF;
		color: #E1E1E1;
		width: 80%;
		height: 40px;
		border: none;
	}
	```
  

	

	```text title="HTML"
	<div class="menu-container">
		<div class="sub-container">
			<button>Options</button>
		</div>
	</div>
	```
	

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = ".MenuContainer >> TextButton" -- Descendant selector
	rule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.8, 0, 0, 40),
		BorderSizePixel = 0
	})

	-- Create menu container
	local menuContainer = Instance.new("Frame")
	menuContainer.Size = UDim2.new(0.25, 0, 0, 0)
	menuContainer.AutomaticSize = Enum.AutomaticSize.Y
	menuContainer.Parent = screenGui
	-- Apply tag
	CollectionService:AddTag(menuContainer, "MenuContainer")

	-- Create sub-container
	local subContainer = Instance.new("Frame")
	subContainer.Size = UDim2.new(0.75, 0, 0, 0)
	subContainer.AutomaticSize = Enum.AutomaticSize.Y
	-- Set menu container as parent of sub-container
	subContainer.Parent = menuContainer

	-- Create button
	local button = Instance.new("TextButton")
	button.Text = "Options"
	-- Set sub-container as parent of button
	button.Parent = subContainer
	```





### Selector list

Multiple selectors (including selectors with combinators) can be declared with the same property block, separated by commas, to reduce redundancy.





<GridContainer numColumns="2">
	

	```text title="CSS"
	img, p {
		background-color: #FF0033;
	}
	```
  

	

	```text title="HTML"
	<img src="gear.png" width="100" height="100">

	<p>Main Menu</p>
	```
  

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = "ImageLabel, TextLabel" -- Selector for image labels AND text labels
	rule:SetProperty("BackgroundColor3", Color3.fromHex("ff0033"))

	-- Create image label
	local imageLabel = Instance.new("ImageLabel")
	imageLabel.Image = "rbxassetid://104919049969988"
	imageLabel.Size = UDim2.new(0, 100, 0, 100)
	imageLabel.Parent = screenGui

	-- Create text label
	local textLabel = Instance.new("TextLabel")
	textLabel.Size = UDim2.new(1, 0, 0, 0)
	textLabel.AutomaticSize = Enum.AutomaticSize.Y
	textLabel.TextXAlignment = Enum.TextXAlignment.Left
	textLabel.TextYAlignment = Enum.TextYAlignment.Top
	textLabel.Text = "Main Menu"
	textLabel.Parent = screenGui
	```





## Pseudo-classes

The Roblox equivalent to CSS [pseudo-class](https://developer.mozilla.org/docs/Web/CSS/Pseudo-classes) selectors are **state selectors** which correspond to one of the four [GuiState](../../reference/engine/enums/GuiState.md) values such as [Hover](../../reference/engine/enums/GuiState.md) or [Press](../../reference/engine/enums/GuiState.md).





<GridContainer numColumns="2">
	

	```text title="CSS"
	img:hover {
		opacity: 0.5;
	}
	```
  

	

	```text title="HTML"
	<img src="gear.png" width="100" height="100">
	```
  

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	rule.Selector = "ImageLabel:Hover" -- State selector
	rule:SetProperty("ImageTransparency", 0.5)

	-- Create image label
	local imageLabel = Instance.new("ImageLabel")
	imageLabel.Image = "rbxassetid://104919049969988"
	imageLabel.Size = UDim2.new(0, 100, 0, 100)
	imageLabel.BackgroundTransparency = 1
	imageLabel.Parent = screenGui
	```





## Pseudo-instances

Similar to how CSS [pseudo-elements](https://developer.mozilla.org/docs/Web/CSS/Pseudo-elements) can modify specific parts of an element, Roblox can create phantom [UIComponents](../../reference/engine/classes/UIComponent.md) through a style rule's [Selector](../../reference/engine/classes/StyleRule.md) property. For example, the following rule effectively creates a [UICorner](../../reference/engine/classes/UICorner.md) modifier under every [Frame](../../reference/engine/classes/Frame.md) tagged with `RoundedCorner20` and sets each modifier's [CornerRadius](../../reference/engine/classes/UICorner.md) to `20` pixels.

```lua title="Luau"
local rule = Instance.new("StyleRule")
rule.Parent = coreSheet

rule.Selector = "Frame.RoundedCorner20::UICorner" -- UI component selector
rule:SetProperty("CornerRadius", UDim.new(0, 20))

-- Create frame
local frame = Instance.new("Frame")
frame.Size = UDim2.new(0.4, 0, 0.2, 0)
frame.Parent = screenGui
-- Apply tag to frame
CollectionService:AddTag(frame, "RoundedCorner20")
```

## Queries

Roblox **style queries** bridge the gap between CSS [media queries](https://developer.mozilla.org/docs/Web/CSS/CSS_media_queries) and [container queries](https://developer.mozilla.org/docs/Web/CSS/CSS_containment/Container_queries). Using the `@` prefix, you can toggle styles based on parent dimensions, input device types, or user accessibility settings.

In CSS, `@container` applies styles based on the size of a parent element. In Roblox, you define a pseudo‑instance query using `::StyleQuery` followed by an [identifier](#identifier) for the condition's [Selector](../../reference/engine/classes/StyleRule.md) property, for example 
`"::StyleQuery #WideContainer"`
, alongside a [StyleQuery](../../reference/engine/classes/StyleQuery.md) condition name like `"MinSize"` to evaluate the parent's [GuiObject.AbsoluteSize](../../reference/engine/classes/GuiObject.md). Then, to apply styles to the instance or its children when the query is active, create a [StyleRule](../../reference/engine/classes/StyleRule.md) with the `@[identifier]` prefix as its [Selector](../../reference/engine/classes/StyleRule.md), for example `@WideContainer`.





<GridContainer numColumns="2">
	

	```text title="CSS"
	.container {
		container-type: inline-size;
		background-color: rgba(0, 0, 34, 0.5);
	}
	button {
		background-color: #335FFF;
		color: #E1E1E1;
		width: 75%;
		height: 40px;
		border: none;
	}

	@container (min-width: 400px) {
		button {
			background-color: #cc0033;
		}
	}
	```
  

  

	```text title="HTML"
	<div class="container" style="width: 80%; height: 200px;">
		<button>Main Menu</button>
	</div>
	```
  

</GridContainer>










	```lua title="Luau"
	-- Container rule
	local containerRule = Instance.new("StyleRule")
	containerRule.Selector = "Frame" -- Roblox class selector
	containerRule:SetProperties({
		BackgroundColor3 = Color3.fromRGB(0, 0, 34),
		BackgroundTransparency = 0.5,
		BorderSizePixel = 0
	})
	containerRule.Parent = coreSheet

	-- Button rule
	local buttonRule = Instance.new("StyleRule")
	buttonRule.Selector = "TextButton" -- Roblox class selector
	buttonRule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.75, 0, 0, 40),
		BorderSizePixel = 0
	})
	buttonRule.Parent = containerRule -- Child of container rule

	-- Query condition (#WideContainer)
	local queryCondition = Instance.new("StyleRule")
	queryCondition.Selector = "::StyleQuery #WideContainer"
	queryCondition:SetProperty("MinSize", Vector2.new(400, 0))
	queryCondition.Parent = containerRule -- Child of container rule

	-- Rule that applies when condition is active (@WideContainer)
	local queryStyle = Instance.new("StyleRule")
	queryStyle.Selector = "@WideContainer Frame > TextButton" -- Child selector
	queryStyle:SetProperty("BackgroundColor3", Color3.fromHex("CC0033"))
	queryStyle.Parent = containerRule -- Child of container rule

	-- Create instances
	local container = Instance.new("Frame")
	container.Size = UDim2.new(0.8, 0, 0, 200)
	container.Parent = screenGui
	local button = Instance.new("TextButton")
	button.Text = "Main Menu"
	button.Parent = container
	```






Roblox also provides **built-in queries** that map directly to global environment states such as [ViewportDisplaySize](../../reference/engine/classes/GuiService.md) or [ReducedMotionEnabled](../../reference/engine/classes/GuiService.md). These do not require a `::StyleQuery` definition and can be used directly with a `@` prefix.

| CSS Media Feature | Roblox Style Query Selector |
| :--- | :--- |
| `(max-width: 600px)` | `@ViewportDisplaySizeSmall` |
| `(min-width: 601px) and (max-width: 1200px)` | `@ViewportDisplaySizeMedium` |
| `(min-width: 1201px)` | `@ViewportDisplaySizeLarge` |
| `(pointer: fine)` | `@PreferredInputKeyboardAndMouse` |
| `(pointer: coarse)` | `@PreferredInputTouch` |
| `(any-pointer: coarse)` | `@PreferredInputGamepad` |
| `(prefers-reduced-motion: reduce)` | `@ReducedMotionEnabledTrue` |
| `(prefers-reduced-motion: no-preference)` | `@ReducedMotionEnabledFalse` |





<GridContainer numColumns="2">
	

	```text title="CSS"
	.container {
		container-type: inline-size;
		background-color: rgba(0, 0, 34, 0.5);
	}

	@media (prefers-reduced-motion: reduce) {
		.container {
			background-color: rgba(0, 0, 34, 1);
		}
	}
	```
  

  

	```text title="HTML"
	<div class="container" style="width: 80%; height: 200px;">

	</div>
	```
  

</GridContainer>










	```lua title="Luau"
	-- Container rule
	local containerRule = Instance.new("StyleRule")
	containerRule.Selector = "Frame" -- Roblox class selector
	containerRule:SetProperties({
		BackgroundColor3 = Color3.fromRGB(0, 0, 34),
		BackgroundTransparency = 0.5,
		BorderSizePixel = 0
	})
	containerRule.Parent = coreSheet

	-- Built-in query
	local motionRule = Instance.new("StyleRule")
	motionRule.Selector = "@ReducedMotionEnabledTrue Frame"
	motionRule:SetProperty("BackgroundTransparency", 0)
	motionRule.Parent = containerRule -- Child of container rule

	-- Create instances
	local container = Instance.new("Frame")
	container.Size = UDim2.new(0.8, 0, 0, 200)
	container.Parent = screenGui
	```






## Variables

CSS lets you declare and reference [variables](https://developer.mozilla.org/docs/Web/CSS/--*) throughout a style system. Roblox achieves this through tokens and the [instance attributes](../../studio/properties.md#instance-attributes) system. Using `$` as a prefix, you can reference attributes declared in a [StyleRule](../../reference/engine/classes/StyleRule.md) or [StyleSheet](../../reference/engine/classes/StyleSheet.md) inheritance chain when setting style properties.





<GridContainer numColumns="2">
	

	```text title="CSS"
	:root {
		--button-bg-color: #335FFF;
		--button-text-color: #E1E1E1;
	}

	button {
		background-color: var(--button-bg-color);
		color: var(--button-text-color);
	}
	```
  

	

	```text title="HTML"
	<button>Main Menu</button>
	```
  

</GridContainer>










	```lua title="Luau"
	local rule = Instance.new("StyleRule")
	rule.Parent = coreSheet

	-- Set style sheet tokens using attributes
	coreSheet:SetAttribute("ButtonBgColor", Color3.fromHex("335FFF"))
	coreSheet:SetAttribute("ButtonTextColor", Color3.fromHex("E1E1E1"))

	rule.Selector = "TextButton" -- Class selector
	rule:SetProperties({
		BackgroundColor3 = "$ButtonBgColor",
		TextColor3 = "$ButtonTextColor"
	})

	-- Create button
	local button = Instance.new("TextButton")
	button.AutomaticSize = Enum.AutomaticSize.XY
	button.Text = "Main Menu"
	button.Parent = screenGui
	```





## Transitions

CSS [transitions](https://developer.mozilla.org/docs/Web/CSS/Guides/Transitions) let you tween property values over a set duration. You can achieve this in Roblox by setting property transitions on a [StyleRule](../../reference/engine/classes/StyleRule.md) through [SetPropertyTransition()](../../reference/engine/classes/StyleRule.md) (single) or [SetPropertyTransitions()](../../reference/engine/classes/StyleRule.md) (multiple).





<GridContainer numColumns="2">
	

	```text title="CSS"
	button {
		background-color: #335FFF;
		color: #E1E1E1;
		width: 15%;
		height: 40px;
		border: none;
		transition:
			background-color 1s ease-out,
			transform 1.25s ease-out
	}
	button:hover {
		background-color: #33AAFF;
		transform: rotate(-5deg);
	}
	```
  

	

	```text title="HTML"
	<button>Main Menu</button>
	```
  

</GridContainer>










	```lua title="Luau"
	-- Button rule
	local buttonRule = Instance.new("StyleRule")
	buttonRule.Selector = "TextButton" -- Roblox class selector
	buttonRule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.15, 0, 0, 40),
		BorderSizePixel = 0
	})
	-- Set property transition behaviors
	buttonRule:SetPropertyTransitions({
		BackgroundColor3 = TweenInfo.new(1, Enum.EasingStyle.Cubic, Enum.EasingDirection.Out),
		Rotation = TweenInfo.new(1.25, Enum.EasingStyle.Cubic, Enum.EasingDirection.Out)
	})
	buttonRule.Parent = coreSheet

	-- Button hover rule
	local hoverRule = Instance.new("StyleRule")
	hoverRule.Selector = "TextButton:Hover" -- State selector
	hoverRule:SetProperties({
		AutoButtonColor = false,
		BackgroundColor3 = Color3.fromHex("33AAFF"),
		Rotation = -5
	})
	hoverRule.Parent = coreSheet

	-- Create text button
	local button = Instance.new("TextButton")
	button.Text = "Main Menu"
	button.Parent = screenGui
	```





## Nesting and merging

Borrowing a concept from [SCSS](https://sass-lang.com/guide/#nesting), [StyleRules](../../reference/engine/classes/StyleRule.md) can be nested together and their selectors will **merge**.





<GridContainer numColumns="2">
	

	```text title="SCSS"
	#menu-frame {
		background-color: #000022;
		width: 25%;
		min-height: 200px;
		display: flex;
		flex-direction: column;
		justify-content: space-evenly;
		align-items: center;
		
		> button {
			background-color: #335FFF;
			color: #E1E1E1;
			width: 80%;
			height: 40px;
			border: none;
			
			&:hover {
				opacity: 0.5;
			}
		}
	}
	```
  

	

	```text title="HTML"
	<div id="menu-frame">
		<button>Charms</button>
		<button>Mana</button>
		<button>Scrolls</button>  
	</div>
	```
  

</GridContainer>










	```lua title="Luau"
	-- Menu frame rule
	local menuFrameRule = Instance.new("StyleRule")
	menuFrameRule.Selector = "#MenuFrame"
	menuFrameRule:SetProperties({
		BackgroundColor3 = Color3.fromHex("000022"),
		Size = UDim2.new(0.25, 0, 0, 200),
		AutomaticSize = Enum.AutomaticSize.Y
	})
	menuFrameRule.Parent = coreSheet

	-- Menu layout rule
	local menuLayoutRule = Instance.new("StyleRule")
	menuLayoutRule.Selector = "::UIListLayout"
	menuLayoutRule:SetProperties({
		FillDirection = Enum.FillDirection.Vertical,
		VerticalFlex = Enum.UIFlexAlignment.SpaceEvenly,
		HorizontalAlignment = Enum.HorizontalAlignment.Center
	})
	menuLayoutRule.Parent = menuFrameRule -- Set menu frame rule as parent

	-- Button rule
	local buttonRule = Instance.new("StyleRule")
	buttonRule.Selector = "> TextButton"
	buttonRule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("E1E1E1"),
		Size = UDim2.new(0.8, 0, 0, 40),
		BorderSizePixel = 0
	})
	buttonRule.Parent = menuFrameRule -- Set menu frame rule as parent

	-- Button hover rule
	local buttonHoverRule = Instance.new("StyleRule")
	buttonHoverRule.Selector = ":Hover"
	buttonHoverRule:SetProperties({
		AutoButtonColor = false,
		BackgroundTransparency = 0.5,
		TextTransparency = 0.5
	})
	buttonHoverRule.Parent = buttonRule -- Set button rule as parent

	-- Create parent frame
	local menuFrame = Instance.new("Frame")
	menuFrame.Name = "MenuFrame"
	menuFrame.Parent = screenGui

	-- Create buttons inside frame
	local button1 = Instance.new("TextButton")
	button1.Text = "Charms"
	button1.Parent = menuFrame
	local button2 = Instance.new("TextButton")
	button2.Text = "Mana"
	button2.Parent = menuFrame
	local button3 = Instance.new("TextButton")
	button3.Text = "Scrolls"
	button3.Parent = menuFrame
	```

Related: [Subject index](../../../Indexes/ui.md) · [Reference home](../../../INDEX.md)
