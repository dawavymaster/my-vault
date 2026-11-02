---
title: User interface — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/beyond-the-dark/user-interface.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/beyond-the-dark/user-interface.md
license: CC-BY-4.0 prose; MIT code samples
---

# User interface

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/beyond-the-dark/user-interface.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

We wanted to add an interactive map UI to let users consume information in the space station that looked and felt like it lived in this world. We decided to build the map inside the 3D space instead of on a screen that overlays the experience. This type of diegetic visualization allows for more immersion with the world as opposed to feeling like it is a completely separate experience.

## Design the map

To design the map:

1. We mocked the UI in an external application and came up with a rough idea of how we wanted it to look.
   [Upstream media: UI Mock](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/UI-Mock.png)

2. We exported the individual pieces of the map as `.png` and imported them into Studio.

   [Upstream media: UI Elements Exported](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/UI-Export.png)

## Build the map

Building the map inside Studio involved using [Parts](../../reference/engine/classes/Part.md) and [SurfaceGuis](../../reference/engine/classes/SurfaceGui.md).

1. For non-interactive elements, all we needed to do is add a [SurfaceGui](../../reference/engine/classes/SurfaceGui.md) object to the part.
2. For interactive elements, the [SurfaceGui](../../reference/engine/classes/SurfaceGui.md) also needs to be inside the [StarterGui](../../reference/engine/classes/StarterGui.md) container, with the `Adornee` property linked to the appropriate part in the 3D workspace. Doing so allows you to add button events.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/StarterGui-Adornee.mp4)


3. To achieve a parallax effect, we used three separate [ScreenGui](../../reference/engine/classes/ScreenGui.md) instances assigned to three unique `Parts` with different **X** values.

   [Upstream media: Parallax Example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/Parallax-Example.png)

4. We then added a glow effect with the [SurfaceGui.LightInfluence](../../reference/engine/classes/SurfaceGui.md) property. If you set the property value to anything less than 1, it enables the [SurfaceGui.Brightness](../../reference/engine/classes/SurfaceGui.md) property. By adjusting the brightness, you can increase the glow emitting from the image.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/Light-Properties.mp4)


5. To let users toggle the display of the map, we used a [ProximityPrompt](../../reference/engine/classes/ProximityPrompt.md) that we attached to a 3D model. This is an easy way to allow user interaction with world elements.

   [Upstream media: Proximity Prompt in Explorer](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/Proximity-Prompt.png)

6. Finally, using a UITweenModule ModuleScript inside ReplicatedStorage, we animated hiding and showing the UI with TweenService and a bit of logic for determining the state. By tracking what the user clicked, we could hide and show elements by tweening various properties like alpha, position, and size.

   [Upstream media: PUI Tween Module in Explorer](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/UITweenModule.png)

   ```lua title="UITweenModule ModuleScript"
   local TweenService = game:GetService("TweenService")
   local UITween = {}

   -- for fading images
   function UITween.fadePart(object, amount, time, delay)

   	local tweenAlpha = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quad, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay --Delay time
   	)

   	local tween = TweenService:Create(object, tweenAlpha, {Transparency = amount})
   	tween:Play()
   end

   function UITween.fade(object, amount, time, delay)

   	local tweenAlpha = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quad, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay --Delay time
   	)

   	local tween = TweenService:Create(object, tweenAlpha, {ImageTransparency = amount})
   	tween:Play()
   end

   -- for fading images
   function UITween.fadeBackground(object, amount, time, delay)

   	local tweenAlpha = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quad, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay --Delay time
   	)

   	local tween = TweenService:Create(object, tweenAlpha, {BackgroundTransparency = amount})
   	tween:Play()
   end

   -- for fading text
   function UITween.fadeText(object, amount, time, delay)

   	local tweenAlpha = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quad, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay --Delay time
   	)

   	local tween1 = TweenService:Create(object, tweenAlpha, {TextTransparency = amount})
   	tween1:Play()
   end

   -- for moving text and images
   function UITween.move(object, position, time, delay)

   	task.wait(delay)
   	object:TweenPosition(position, Enum.EasingDirection.Out, Enum.EasingStyle.Quint, time)
   end

   -- for changing size
   function UITween.size(object, size, time, delay, override, callback)

   	local tweenSize = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quint, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay, --Delay time
   		override,
   		callback
   	)

   	local tween = TweenService:Create(object, tweenSize, {Size = size})
   	tween:Play()
   end

   function UITween.rotate(object, rotation, time, delay, override, callback)

   	local tweenSize = TweenInfo.new(
   		time, --Time
   		Enum.EasingStyle.Quint, --EasingStyle
   		Enum.EasingDirection.Out, --EasingDirection
   		0, --Repeat count
   		false, --Reverses if true
   		delay, --Delay time
   		override,
   		callback
   	)

   	local tween = TweenService:Create(object, tweenSize, {Rotation = rotation})
   	tween:Play()
   end

   -- for blurring the game camera
   function UITween.blur(object, amount, time)

   	local tweenInfo = TweenInfo.new(time, Enum.EasingStyle.Linear, Enum.EasingDirection.Out, 0, false, 0)
   	local tween = TweenService:Create(object, tweenInfo, {Size = amount})
   	tween:Play()
   end

   -- for blurring the game camera
   function UITween.turnOn(object, amount, time)

   	local tweenInfo = TweenInfo.new(time, Enum.EasingStyle.Linear, Enum.EasingDirection.Out, 0, false, 0)
   	local tween = TweenService:Create(object, tweenInfo, {Brightness = amount})
   	tween:Play()
   end

   return UITween
   ```

   ```lua title="Applying UI Tween to Objects"
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   -- Add UITween Module
   local UITween = require(ReplicatedStorage.UITweenModule)

   -- Find player Guis and UI objects
   local playerGui = game:GetService('Players').LocalPlayer:WaitForChild('PlayerGui')
   local screenGuiMapUIFrame = playerGui:WaitForChild("ScreenGuiMapUIFrame").SurfaceGui
   local mapUIFrameStroke = screenGuiMapUIFrame.FrameStroke
   local mapUIFrameFill = screenGuiMapUIFrame.FrameFill

   -- Sizes used for tweening
   local frameSizeStart = UDim2.new(0, 0, 0, 0)
   local frameSizeMid = UDim2.new(1, 0, 0.05, 0)
   local frameSizeEnd = UDim2.new(1, 0, 1, 0)

   -- Example Tweening
   UITween.fade(mapUIFrameStroke, 0, 2, 0)
   UITween.size(mapUIFrameStroke, frameSizeMid, 0.4, 0)
   UITween.fade(mapUIFrameFill, 0, 2, 0.5)
   UITween.size(mapUIFrameFill, frameSizeEnd, 0.4, 0.25)
   task.wait(0.25)
   UITween.size(mapUIFrameStroke, frameSizeMid, 0.4, 0)
   UITween.size(mapUIFrameFill, frameSizeMid, 0.4, 0.25)
   task.wait(0.25)
   UITween.size(mapUIFrameStroke, frameSizeEnd, 0.4, 0)
   UITween.size(mapUIFrameFill, frameSizeEnd, 0.4, 0.25)
   ```

Here's the final result of the interactive map:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/resources/beyond-the-dark/user-interface/Final-UI.mp4)

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
