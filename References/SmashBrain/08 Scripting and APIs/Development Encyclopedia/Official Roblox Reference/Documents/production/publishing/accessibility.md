---
title: Accessibility guidelines — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/publishing/accessibility.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/accessibility.md
license: CC-BY-4.0 prose; MIT code samples
---

# Accessibility guidelines

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/accessibility.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Accessibility** is the practice of designing products and services to be usable by people with disabilities. Recent stats cite that over 26% of people have some type of disability, so making your Roblox game accessible can help you reach a wider audience.

## Text size

Players may find it difficult to read small text. Compare the following in-game shop menu with a blur applied, simulating what it might look like to somebody with impaired vision.



  

### Sighted


		

    [Upstream media: Example of small text on user interface](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Text-Size-SM.jpg)
		

  

  

### Low Vision


		

    [Upstream media: Example of small text on user interface with blur applied to simulate viewing with impaired vision](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Text-Size-SM-Blur.jpg)
		

  




If you increase the size of the smaller font labels, it will be clearer to most players.



  

### Sighted


		

    [Upstream media: Example of larger text on user interface](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Text-Size-LG.jpg)
		

  

  

### Low Vision


		

    [Upstream media: Example of larger text on user interface with blur applied to simulate viewing with impaired vision](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Text-Size-LG-Blur.jpg)
		

  




## Color contrast

Players might find it difficult to read light text on a light background, or dark text on a dark background. To improve accessibility, it's recommended that you pick text and background colors with sufficient color contrast.

<GridContainer numColumns="2">
	

    [Upstream media: Example UI elements with high contrast](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Contrast-High.png)
    

      
High contrast

    

  

	

    [Upstream media: Example UI elements with low contrast](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Contrast-Low.png)
    

      
Low contrast

    

  

</GridContainer>

## Color non-reliance

Over 5% of people in the world have some form of color blindness. Although it's rare for someone to see **only** in black and white, imagine viewing a game in grayscale:



  

### No Color Blindness


    [Upstream media: Example user interface shown in full color](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Normal.jpg)
  

  

### Color Blindness


    [Upstream media: Example user interface shown in grayscale to simulate color blindness](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Grayscale.jpg)
  






By modifying the image to use different **symbols** alongside colors, more players can tell the difference in gameplay and in other contexts:



  

### No Color Blindness


    [Upstream media: Example user interface shown in full color](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Symbols-Normal.jpg)
  

  

### Color Blindness


    [Upstream media: Example user interface shown in grayscale to simulate color blindness](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Color-Symbols-Grayscale.jpg)
  




## Sound non-reliance

Sound is an excellent addition for immersive games, but hearing-impaired players or anyone who turns their volume off will be confused by in-game events that are **only** conveyed with sound.

Consider the following scene where a ringing phone is signalled only by sound, and then signalled with both sound **and** visual aids.

[Upstream media: Video showing comparison between sound usage only and sound plus visual aids](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Sound-Reliance.mp4)


## Player preferences

Various visual settings are available to players from the Roblox and in-game **Settings** menus, including [preferred transparency](#preferred-transparency), [preferred text size](#preferred-text-size), and [reduced motion](#reduced-motion). For optimal accessibility, your [user interface](../../ui/index.md) should accommodate each.

### Preferred transparency

The **Background&nbsp;Transparency** setting maps to the [GuiService.PreferredTransparency](../../reference/engine/classes/GuiService.md) property. A value of `1` indicates the player prefers the default background transparency, while a value of `0` indicates the player prefers fully opaque (non‑transparent) background transparency for improved readability and contrast.

Multiplying a UI element's [BackgroundTransparency](../../reference/engine/classes/GuiObject.md) with [PreferredTransparency](../../reference/engine/classes/GuiService.md) is the recommended way to use this setting; backgrounds will become more opaque as [PreferredTransparency](../../reference/engine/classes/GuiService.md) approaches `0`.

1. Using the [tagging](../../studio/properties.md#instance-tags) system, apply a tag of `TransparentBack` to all UI items with [BackgroundTransparency](../../reference/engine/classes/GuiObject.md) such as [TextLabels](../../reference/engine/classes/TextLabel.md) or [Frames](../../reference/engine/classes/Frame.md).

   

	 [Upstream media: Four TextLabel elements with varying BackgroundTransparency levels](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Preferred-Transparency-Labels.png)
	 
Four [TextLabel](../../reference/engine/classes/TextLabel.md) elements with varying [BackgroundTransparency](../../reference/engine/classes/GuiObject.md) levels

	 


2. Paste the following code into a [LocalScript](../../reference/engine/classes/LocalScript.md) within [StarterPlayerScripts](../../reference/engine/classes/StarterPlayerScripts.md).

		```lua title="Dynamic Adjustment for Preferred Transparency"
		local GuiService = game:GetService("GuiService")
		local CollectionService = game:GetService("CollectionService")

		local TAG = "TransparentBack"

		local transparentBackObjects = {}

		local function onInstanceAdded(object)
			if object.BackgroundTransparency then
				local defaultTransparency = object.BackgroundTransparency
				transparentBackObjects[object] = defaultTransparency
				object.BackgroundTransparency = defaultTransparency * GuiService.PreferredTransparency
			end
		end

		local function onInstanceRemoved(object)
			transparentBackObjects[object] = nil
		end

		-- Store initial tagged instances
		for _, object in CollectionService:GetTagged(TAG) do
			onInstanceAdded(object)
		end

		-- Detect when tagged instance is added or removed
		CollectionService:GetInstanceAddedSignal(TAG):Connect(onInstanceAdded)
		CollectionService:GetInstanceRemovedSignal(TAG):Connect(onInstanceRemoved)

		-- When in-game setting is changed, adjust tagged instances
		GuiService:GetPropertyChangedSignal("PreferredTransparency"):Connect(function()
			for object, defaultTransparency in transparentBackObjects do
				object.BackgroundTransparency = defaultTransparency * GuiService.PreferredTransparency
			end
		end)
		```

3. Playtest the game, open the **Settings** menu, and adjust **Background Transparency**. The tagged UI elements should update between their default [BackgroundTransparency](../../reference/engine/classes/GuiObject.md) and fully opaque.

   

   

### Default


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Preferred-Transparency-Default.png)
   

   

### 50% More Opaque


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Preferred-Transparency-Half.png)
   

	 

### Fully Opaque


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Preferred-Transparency-Full.png)
   

   


### Preferred text size

The **Text Size** setting maps to the [GuiService.PreferredTextSize](../../reference/engine/classes/GuiService.md) property which defaults to [Medium](../../reference/engine/enums/PreferredTextSize.md). Players can choose to increase text size through the engine's font rendering pipeline to [Large](../../reference/engine/enums/PreferredTextSize.md), [Larger](../../reference/engine/enums/PreferredTextSize.md), or [Largest](../../reference/engine/enums/PreferredTextSize.md).

When working with UI elements, note the following behaviors:

- Text that is constrained to a minimum and/or maximum size through a [UITextSizeConstraint](../../reference/engine/classes/UITextSizeConstraint.md) will **not** shrink below or expand above the set [MinTextSize](https://create.roblox.com/docs/reference/engine/classes/UITextSizeConstraint.md%29/reference/engine/classes/UITextSizeConstraint), regardless of the player's text size setting.

- When [TextScaled](../../reference/engine/classes/TextLabel.md) is enabled for a [TextLabel](../../reference/engine/classes/TextLabel.md) or [TextButton](../../reference/engine/classes/TextButton.md), the element's text will **not** be scaled by the [PreferredTextSize](../../reference/engine/classes/GuiService.md) value.

- UI elements with [AutomaticSize](../../reference/engine/classes/GuiObject.md) enabled will shrink/grow as [PreferredTextSize](../../reference/engine/classes/GuiService.md) decreases/increases (element bounds will resize to fit the resized text).

- When [TextWrapped](../../reference/engine/classes/TextLabel.md) is enabled for a [TextLabel](../../reference/engine/classes/TextLabel.md) or [TextButton](../../reference/engine/classes/TextButton.md), the element's text will wrap to additional lines as [PreferredTextSize](../../reference/engine/classes/GuiService.md) increases, within limits of the element's absolute size.

- The results returned by [TextService:GetTextSize()](../../reference/engine/classes/TextService.md) and [TextService:GetTextBoundsAsync()](../../reference/engine/classes/TextService.md) honor changes related to [PreferredTextSize](../../reference/engine/classes/GuiService.md).

### Reduced motion

The **Reduce&nbsp;Motion** toggle maps to the [GuiService.ReducedMotionEnabled](../../reference/engine/classes/GuiService.md) property. A value of `true` indicates the player wants motion effects through [UI&nbsp;animations/tweens](../../ui/animation.md) to be reduced or completely removed.

A basic approach to removing motion from UI tweens is to set the [Time](../../reference/engine/datatypes/TweenInfo.md) parameter of a [TweenInfo](../../reference/engine/datatypes/TweenInfo.md) to `0` when [ReducedMotionEnabled](../../reference/engine/classes/GuiService.md) is `true`, effectively making the UI object snap to its target instantly.

```lua title="UI Tween Snap-to-Target for Reduced Motion"
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player.PlayerGui
local menuUI = playerGui:WaitForChild("MenuUI")

-- Use tween time of 0.75 seconds unless reduced motion is enabled
local TWEEN_TIME = if GuiService.ReducedMotionEnabled then 0 else 0.75
local tweenInfo = TweenInfo.new(TWEEN_TIME, Enum.EasingStyle.Cubic, Enum.EasingDirection.Out)

local tween = TweenService:Create(menuUI.SettingsFrame, tweenInfo, {Position = UDim2.fromScale(0.5, 0.5)})

tween:Play()
```

Alternatively to instant snapping, you can handle [ReducedMotionEnabled](../../reference/engine/classes/GuiService.md) with more distinct `true`/`false` logic. For example, the following [LocalScript](../../reference/engine/classes/LocalScript.md) uses motion tweening by default, but switches to fade‑in for players who enable reduced motion, resulting in a more elegant transition without positional movement.

```lua title="Fallback to Fade Tween for Reduced Motion"
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player.PlayerGui
local menuUI = playerGui:WaitForChild("MenuUI")

-- Create a canvas group to tween all children uniformly
local canvasGroup = Instance.new("CanvasGroup")
canvasGroup.Size = UDim2.fromScale(1, 1)
canvasGroup.BackgroundTransparency = 1
canvasGroup.Parent = menuUI

-- Add children to canvas group
menuUI.SettingsFrame.Parent = canvasGroup

local tweenInfo = TweenInfo.new(0.75, Enum.EasingStyle.Cubic, Enum.EasingDirection.Out)
local tween

-- Use fading tween for reduced motion, or a motion tween otherwise
if GuiService.ReducedMotionEnabled then
	-- Initially set canvas group to fully transparent (invisible)
	canvasGroup.GroupTransparency = 1
	-- Fade in canvas group
	tween = TweenService:Create(canvasGroup, tweenInfo, {GroupTransparency = 0})
else
	-- Initially set canvas group off screen
	canvasGroup.Position = UDim2.fromScale(0, -1)
	-- Move canvas group on screen
	tween = TweenService:Create(canvasGroup, tweenInfo, {Position = UDim2.fromScale(0, 0)})
end

tween:Play()
```

## Volume controls

Different sounds playing at the same time can be overwhelming, distracting, or difficult to distinguish. Providing users with volume controls for different "groups" of audio such as sound effects, music, and speech lets them customize their game and focus on what they need to.

Consider the following example of a very noisy game where the user is able to modify music and sound effect volumes separately.

[Upstream media: Video showing how separate volume controls for sounds and music can help players focus on what they need to](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/accessibility/Audio-Volume.mp4)

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)
