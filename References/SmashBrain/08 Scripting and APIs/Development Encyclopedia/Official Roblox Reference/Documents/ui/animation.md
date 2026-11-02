---
title: UI animation/tweens — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/animation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/animation.md
license: CC-BY-4.0 prose; MIT code samples
---

# UI animation/tweens

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/animation.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

import BetaAlert from '../includes/beta-features/beta-alert.md'

In animation, **tweening** is the process of generating intermediate frames between two key points in a sequence. When designing a user interface, you can use tweening to transition a [GuiObject](../reference/engine/classes/GuiObject.md) smoothly from one state to another, such as:

- Smoothly increasing the size of a button when a user selects it.
- Sliding UI menus in and out from the screen edges.
- Gradually animating a health bar between two widths when a user receives a health boost.

## Single-property tweens

### Position

To tween the **position** of a [GuiObject](../reference/engine/classes/GuiObject.md):

1. Set the [AnchorPoint](../reference/engine/classes/GuiObject.md) for the object.
1. Determine [UDim2](../reference/engine/datatypes/UDim2.md) coordinates for the object's target position, using the **scale** parameters of [UDim2](../reference/engine/datatypes/UDim2.md) instead of exact pixel values so that the object tweens to the exact center of the screen.
1. Pass a [TweenInfo](../reference/engine/datatypes/TweenInfo.md) and the target position to [TweenService:Create()](../reference/engine/classes/TweenService.md).
1. Play the tween with [Tween:Play()](../reference/engine/classes/Tween.md).

The following code snippet moves an [ImageLabel](../reference/engine/classes/ImageLabel.md) within a [ScreenGui](../reference/engine/classes/ScreenGui.md) to the exact center of the screen:

```lua title="UI Tween - Position" highlight="8,10,12,13,15"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local targetPosition = UDim2.new(0.5, 0, 0.5, 0)

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {Position = targetPosition})

tween:Play()
```

### Size

To tween the **size** of a [GuiObject](../reference/engine/classes/GuiObject.md):

1. Determine [UDim2](../reference/engine/datatypes/UDim2.md) coordinates for the object's target size, using the **scale** parameters of [UDim2](../reference/engine/datatypes/UDim2.md) instead of exact pixel values so that the object tweens to a relative percentage of the screen size.
1. Attach a [UIAspectRatioConstraint](../reference/engine/classes/UIAspectRatioConstraint.md) to the object to maintain its designed aspect ratio when tweening.
1. Pass a [TweenInfo](../reference/engine/datatypes/TweenInfo.md) and the target size to [TweenService:Create()](../reference/engine/classes/TweenService.md).
1. Play the tween with [Tween:Play()](../reference/engine/classes/Tween.md).

The following code snippet scales an [ImageLabel](../reference/engine/classes/ImageLabel.md) within a [ScreenGui](../reference/engine/classes/ScreenGui.md) to 40% of the screen width or height (whichever is smaller) from the object's center anchor point:

```lua title="UI Tween - Size" highlight="8,10,11,13,16,18"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local aspectRatioConstraint = Instance.new("UIAspectRatioConstraint")
aspectRatioConstraint.Parent = object

local targetSize = UDim2.new(0.4, 0, 0.4, 0)

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {Size = targetSize})

tween:Play()
```

### Rotation

To tween the **rotation** of a [GuiObject](../reference/engine/classes/GuiObject.md):

1. Set the [AnchorPoint](../reference/engine/classes/GuiObject.md) for the object to rotate around.
1. Determine the target [Rotation](../reference/engine/classes/GuiObject.md) for the object.
1. Pass a [TweenInfo](../reference/engine/datatypes/TweenInfo.md) and the target rotation to [TweenService:Create()](../reference/engine/classes/TweenService.md).
1. Play the tween with [Tween:Play()](../reference/engine/classes/Tween.md).

```lua title="UI Tween - Size" highlight="8,10,13,15"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local targetRotation = 45

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {Rotation = targetRotation})

tween:Play()
```

### Transparency

Multiple properties control UI transparency, depending on the object type. You can tween each of these properties individually or combined through a [multi-property tween](#multi-property-tweens). Alternatively, you can tween an object's overall transparency by placing it inside a [CanvasGroup](../reference/engine/classes/CanvasGroup.md) and tweening the group's [GroupTransparency](../reference/engine/classes/CanvasGroup.md).

<table>
    <thead>
        <tr>
            <th>UI Object</th>
            <th>Properties</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Frame](../reference/engine/classes/Frame.md)</td>
            <td>[BackgroundTransparency](../reference/engine/classes/GuiObject.md)</td>
        </tr>
		<tr>
            <td>[TextLabel](../reference/engine/classes/TextLabel.md)</td>
            <td>[BackgroundTransparency](../reference/engine/classes/GuiObject.md), [TextTransparency](../reference/engine/classes/TextLabel.md), [TextStrokeTransparency](../reference/engine/classes/TextLabel.md)</td>
        </tr>
		<tr>
            <td>[TextButton](../reference/engine/classes/TextButton.md)</td>
            <td>[BackgroundTransparency](../reference/engine/classes/GuiObject.md), [TextTransparency](../reference/engine/classes/TextButton.md), [TextStrokeTransparency](../reference/engine/classes/TextButton.md)</td>
        </tr>
		<tr>
            <td>[ImageLabel](../reference/engine/classes/ImageLabel.md)</td>
            <td>[BackgroundTransparency](../reference/engine/classes/GuiObject.md), [ImageTransparency](../reference/engine/classes/ImageLabel.md)</td>
        </tr>
		<tr>
            <td>[ImageButton](../reference/engine/classes/ImageButton.md)</td>
            <td>[BackgroundTransparency](../reference/engine/classes/GuiObject.md), [ImageTransparency](../reference/engine/classes/ImageButton.md)</td>
        </tr>
    </tbody>
</table>



As a modern alternative to [TextLabel.TextStrokeTransparency](../reference/engine/classes/TextLabel.md) and [TextButton.TextStrokeTransparency](../reference/engine/classes/TextButton.md), you can tween stroke transparency on a [UIStroke](../reference/engine/classes/UIStroke.md) object as outlined in [Stroke](#stroke).



```lua title="UI Tween - Image Transparency" highlight="8,11,13"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

local targetTransparency = 0.8

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {ImageTransparency = targetTransparency})

tween:Play()
```

```lua title="UI Tween - Canvas Group Transparency" highlight="8,11,13"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local canvasGroup = ScreenGui:WaitForChild("CanvasGroup")

local targetTransparency = 0.8

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(canvasGroup, tweenInfo, {GroupTransparency = targetTransparency})

tween:Play()
```

### Color

Multiple properties control UI color, depending on the object type. You can tween each of these properties individually or combined through a [multi-property tween](#multi-property-tweens). Alternatively, you can tween an object's overall color by placing it inside a [CanvasGroup](../reference/engine/classes/CanvasGroup.md) and tweening the group's [GroupColor3](../reference/engine/classes/CanvasGroup.md).

<table>
    <thead>
        <tr>
            <th>UI Object</th>
            <th>Properties</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Frame](../reference/engine/classes/Frame.md)</td>
            <td>[BackgroundColor3](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md)</td>
        </tr>
		<tr>
            <td>[TextLabel](../reference/engine/classes/TextLabel.md)</td>
            <td>[BackgroundColor3](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [TextColor3](../reference/engine/classes/TextLabel.md), [TextStrokeColor3](../reference/engine/classes/TextLabel.md)</td>
        </tr>
		<tr>
            <td>[TextButton](../reference/engine/classes/TextButton.md)</td>
            <td>[BackgroundColor3](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [TextColor3](../reference/engine/classes/TextButton.md), [TextStrokeColor3](../reference/engine/classes/TextButton.md)</td>
        </tr>
		<tr>
            <td>[ImageLabel](../reference/engine/classes/ImageLabel.md)</td>
            <td>[BackgroundColor3](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [ImageColor3](../reference/engine/classes/ImageLabel.md)</td>
        </tr>
		<tr>
            <td>[ImageButton](../reference/engine/classes/ImageButton.md)</td>
            <td>[BackgroundColor3](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [ImageColor3](../reference/engine/classes/ImageButton.md)</td>
        </tr>
    </tbody>
</table>



As a modern alternative to [GuiObject.BorderColor3](../reference/engine/classes/GuiObject.md), [TextLabel.TextStrokeColor3](../reference/engine/classes/TextLabel.md), and [TextButton.TextStrokeColor3](../reference/engine/classes/TextButton.md), you can tween stroke color on a [UIStroke](../reference/engine/classes/UIStroke.md) object as outlined in [Stroke](#stroke).



```lua title="UI Tween - Image Color" highlight="8,11,13"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

local targetColor = Color3.fromRGB(255, 0, 0)

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {ImageColor3 = targetColor})

tween:Play()
```

```lua title="UI Tween - Canvas Group Color" highlight="8,11,13"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local canvasGroup = ScreenGui:WaitForChild("CanvasGroup")

local targetColor = Color3.fromRGB(255, 0, 0)

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(canvasGroup, tweenInfo, {GroupColor3 = targetColor})

tween:Play()
```

### Stroke

Multiple properties control UI borders, depending on the object type.

<table>
    <thead>
        <tr>
            <th>UI object</th>
            <th>Properties</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[Frame](../reference/engine/classes/Frame.md)</td>
            <td>[BorderSizePixel](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md)</td>
        </tr>
		<tr>
            <td>[TextLabel](../reference/engine/classes/TextLabel.md)</td>
            <td>[BorderSizePixel](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [TextStrokeColor3](../reference/engine/classes/TextLabel.md), [TextStrokeTransparency](../reference/engine/classes/TextLabel.md)</td>
        </tr>
		<tr>
            <td>[TextButton](../reference/engine/classes/TextButton.md)</td>
            <td>[BorderSizePixel](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md), [TextStrokeColor3](../reference/engine/classes/TextButton.md), [TextStrokeTransparency](../reference/engine/classes/TextButton.md)</td>
        </tr>
		<tr>
            <td>[ImageLabel](../reference/engine/classes/ImageLabel.md)</td>
            <td>[BorderSizePixel](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md)</td>
        </tr>
		<tr>
            <td>[ImageButton](../reference/engine/classes/ImageButton.md)</td>
            <td>[BorderSizePixel](../reference/engine/classes/GuiObject.md), [BorderColor3](../reference/engine/classes/GuiObject.md)</td>
        </tr>
    </tbody>
</table>

Alternatively, you can apply a [UIStroke](../reference/engine/classes/UIStroke.md) child and tween its thickness, color, and/or transparency.

<table>
    <thead>
        <tr>
            <th>UI Object</th>
            <th>Properties</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>[UIStroke](../reference/engine/classes/UIStroke.md)</td>
            <td>[Color](../reference/engine/classes/UIStroke.md), [Thickness](../reference/engine/classes/UIStroke.md), [Transparency](../reference/engine/classes/UIStroke.md)</td>
        </tr>
	</tbody>
</table>

```lua title="UI Tween - UIStroke Color & Thickness" highlight="8-11,13,14,17,19"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("TextLabel")

local stroke = Instance.new("UIStroke")
stroke.Color = Color3.fromRGB(255, 255, 255)
stroke.Thickness = 5
stroke.Parent = object

local targetColor = Color3.fromRGB(255, 0, 0)
local targetThickness = 10

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(stroke, tweenInfo, {Color = targetColor, Thickness = targetThickness})

tween:Play()
```

## Multi-property tweens

You can combine any of the [single-property tweens](#single-property-tweens) into more complex tweens by passing multiple target properties to [TweenService:Create()](../reference/engine/classes/TweenService.md), for example **position&nbsp;+&nbsp;rotation** or **size&nbsp;+&nbsp;transparency**.

```lua title="UI Tween - Position & Rotation" highlight="8,10,11,14,16"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local targetPosition = UDim2.new(0.5, 0, 0.5, 0)
local targetRotation = 45

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {Position = targetPosition, Rotation = targetRotation})

tween:Play()
```

```lua title="UI Tween - Size & Transparency" highlight="13,14,17,19"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local aspectRatioConstraint = Instance.new("UIAspectRatioConstraint")
aspectRatioConstraint.Parent = object

local targetSize = UDim2.new(0.4, 0, 0.4, 0)
local targetTransparency = 0.8

local tweenInfo = TweenInfo.new(2)
local tween = TweenService:Create(object, tweenInfo, {Size = targetSize, ImageTransparency = targetTransparency})

tween:Play()
```

## Tween sequences

You can chain UI animations to occur one after another by playing subsequent tweens upon the previous tween's [Completed](../reference/engine/classes/TweenBase.md) event. For example, the following script moves an object to the center of the screen, then rotates it by 45&deg;.

```lua title="UI Tween Sequence" highlight="10,11,14,15,18,21-23"
local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")

local PlayerGui = Players.LocalPlayer:WaitForChild("PlayerGui")
local ScreenGui = PlayerGui:WaitForChild("ScreenGui")
local object = ScreenGui:WaitForChild("ImageLabel")

object.AnchorPoint = Vector2.new(0.5, 0.5)

local targetPosition = UDim2.new(0.5, 0, 0.5, 0)
local targetRotation = 45

local tweenInfo = TweenInfo.new(2)
local positionTween = TweenService:Create(object, tweenInfo, {Position = targetPosition})
local rotationTween = TweenService:Create(object, tweenInfo, {Rotation = targetRotation})

-- Initially play position tween
positionTween:Play()

-- Play rotation tween upon completion of position tween
positionTween.Completed:Connect(function()
	rotationTween:Play()
end)
```

## Style transitions

UI objects can also be animated through **style transitions**, comparable to [CSS transitions](styling/css-comparisons.md#transitions), where one or more UI properties are tweened through [StyleRule](../reference/engine/classes/StyleRule.md) definitions. See the [Style Editor](styling/editor.md#style-transitions) guide for details.

[Upstream media: Final styled state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Result.png)

## Easing options

Using the easing options of [TweenInfo](../reference/engine/datatypes/TweenInfo.md), you can control the easing **style** and **direction** of UI animations.

### Style

[EasingStyle](../reference/engine/enums/EasingStyle.md) sets the rate of interpolation from start to end. By default, easing style is set to [EasingStyle.Quad](../reference/engine/enums/EasingStyle.md).

<table size="small">
<thead>
  <tr>
    <th>Style</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**Linear**</td>
    <td>Moves at a constant speed.</td>
  </tr>
  <tr>
    <td>**Sine**</td>
    <td>Speed is determined by a sine wave for a gentle easing motion.</td>
  </tr>
  <tr>
    <td>**Quad**</td>
    <td>Similar to **Sine** but with a slightly sharper curve based on quadratic interpolation.</td>
  </tr>
  <tr>
    <td>**Cubic**</td>
    <td>Similar to **Quad** but with a slightly sharper curve based on cubic interpolation.</td>
  </tr>
  <tr>
    <td>**Quart**</td>
    <td>Similar to **Cubic** but with an even sharper curve based on quartic interpolation.</td>
  </tr>
  <tr>
    <td>**Quint**</td>
    <td>Similar to **Quart** but with an even sharper curve based on quintic interpolation.</td>
  </tr>
  <tr>
    <td>**Exponential**</td>
    <td>The sharpest curve based on exponential interpolation.</td>
  </tr>
  <tr>
    <td>**Circular**</td>
    <td>Follows a circular arc, such that acceleration is more sudden and deceleration more gradual versus **Quint** or **Exponential**.</td>
  </tr>
  <tr>
    <td>**Back**</td>
    <td>Slightly overshoots the target, then backs into place.</td>
  </tr>
  <tr>
    <td>**Bounce**</td>
    <td>Bounces backwards multiple times after reaching the target, before eventually settling.</td>
  </tr>
  <tr>
    <td>**Elastic**</td>
    <td>Moves as if attached to a rubber band, overshooting the target several times.</td>
  </tr>
</tbody>
</table>





### EasingDirection = In


[Upstream media: Graphs of EasingStyle variations with an ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/EasingStyle/Easing-Styles-In.png)




### EasingDirection = Out


[Upstream media: Graphs of EasingStyle variations with an ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/EasingStyle/Easing-Styles-Out.png)




### EasingDirection = InOut


[Upstream media: Graphs of EasingStyle variations with an ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/EasingStyle/Easing-Styles-InOut.png)





```lua title="Easing Style - Cubic" highlight="1"
local tweenInfo = TweenInfo.new(2, Enum.EasingStyle.Cubic)
local tween = TweenService:Create(object, tweenInfo, {Rotation = 45})
```

### Direction

[EasingDirection](../reference/engine/enums/EasingDirection.md) defines how the [easing style](#style) interpolation applies to an object, with a default of **Out**. Note that a tween with **Linear** easing style is not affected, as linear interpolation is constant from start to end.

<table>
<thead>
  <tr>
    <th>Direction</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**In**</td>
    <td>The easing style applies in a forward direction.</td>
  </tr>
  <tr>
    <td>**Out**</td>
    <td>The easing style applies in a reverse direction.</td>
  </tr>
  <tr>
    <td>**InOut**</td>
    <td>The easing style applies forward for the first half and in reverse for the second half.</td>
  </tr>
</tbody>
</table>

```lua title="Easing direction - InOut" highlight="1"
local tweenInfo = TweenInfo.new(2, Enum.EasingStyle.Cubic, Enum.EasingDirection.InOut)
local tween = TweenService:Create(object, tweenInfo, {Rotation = 45})
```

## Typewriter effect on text

You can easily enhance text-based UI, such as cutscene banners, player instructions, and prompts, with animated effects. The "typewriter" effect is ideal for [TextLabels](../reference/engine/classes/TextLabel.md) that tell a story, output NPC conversations, etc.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-animation/Text-Typewriter.mp4)


1. Create a new [ModuleScript](../reference/engine/classes/ModuleScript.md) within **ReplicatedStorage**.
1. Rename the new script **AnimateUI**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-animation/ModuleScript-AnimateUI.png)

1. Paste the following code into the script:

   ```lua title="ModuleScript - AnimateUI"
   local LocalizationService = game:GetService("LocalizationService")
   local Players = game:GetService("Players")

   local SOURCE_LOCALE = "en"
   local translator = nil

   local AnimateUI = {}

   function AnimateUI.loadTranslator()
   	pcall(function()
   		translator = LocalizationService:GetTranslatorForPlayerAsync(Players.LocalPlayer)
   	end)
   	if not translator then
   		pcall(function()
   			translator = LocalizationService:GetTranslatorForLocaleAsync(SOURCE_LOCALE)
   		end)
   	end
   end

   function AnimateUI.typeWrite(guiObject, text, delayBetweenChars)
   	guiObject.Visible = true
   	guiObject.AutoLocalize = false
   	local displayText = text

   	-- Translate text if possible
   	if translator then
   		displayText = translator:Translate(guiObject, text)
   	end

   	-- Replace line break tags so grapheme loop will not miss those characters
   	displayText = displayText:gsub("<br%s*/>", "\n")
    	-- Remove RichText tags since char-by-char animation will break the tags
   	displayText = displayText:gsub("<[^<>]->", "")

   	-- Set translated/modified text on parent
   	guiObject.Text = displayText

   	local index = 0
   	for first, last in utf8.graphemes(displayText) do
   		index += 1
   		guiObject.MaxVisibleGraphemes = index
   		task.wait(delayBetweenChars)
   	end
   end

   return AnimateUI
   ```

   

   If your game's **source language** is not English (`"en"`), change the locale code for `SOURCE_LOCALE` to match the source language in [localization settings](../production/localization/index.md#localization-settings).
   


1. Create a [TextLabel](../reference/engine/classes/TextLabel.md) in a suitable location, such as within a [ScreenGui](../reference/engine/classes/ScreenGui.md) parented to [StarterGui](../reference/engine/classes/StarterGui.md).
1. Insert a new [LocalScript](../reference/engine/classes/LocalScript.md) as a direct child of the label and paste in the following code. Note that each message is output by calling `AnimateUI.typeWrite()` with parameters for the parent object, the string to output, and the delay between characters.

   ```lua title="LocalScript" highlight="3,5,10,11,15,16"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local AnimateUI = require(ReplicatedStorage:WaitForChild("AnimateUI"))

   local label = script.Parent

   -- Load translator if game is localized
   --AnimateUI.loadTranslator()

   local message1 = [[Beyond this door is the<br /><font size="46" color="rgb(255,50,25)">Great Zorgoth...</font> <font size="40">🗡</font>]]
   AnimateUI.typeWrite(label, message1, 0.05)

   task.wait(1)

   local message2 = [[...who rules this dungeon <font color="rgb(255,200,50)">unchallenged!</font> <font size="30">😈</font>]]
   AnimateUI.typeWrite(label, message2, 0.05)
   ```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
