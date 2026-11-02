---
title: Loading screens — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: players/loading-screens.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/loading-screens.md
license: CC-BY-4.0 prose; MIT code samples
---

# Loading screens

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/players/loading-screens.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox displays a default loading screen when users are connecting to a game, but you can personalize your game with a custom loading screen that contains static or animated content.



This article covers the loading screens that display when a user initially joins a game. To customize loading screens that display when a user teleports between places, see [Teleport between places](../projects/teleport.md#create-custom-teleport-screens).



## Implementation

To display a custom loading screen, you can either design a [ScreenGui](../reference/engine/classes/ScreenGui.md) instance directly within a [LocalScript](../reference/engine/classes/LocalScript.md), or you can reference a [ScreenGui](../reference/engine/classes/ScreenGui.md) object in your place hierarchy. Both options utilize [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md), as this service that replicates instances to clients before anything else is replicated. This ensures that your loading screen is the first thing users see when they enter your game.

### From script

To design and display a custom loading screen entirely from a [LocalScript](../reference/engine/classes/LocalScript.md):

1. In [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md), create a [LocalScript](../reference/engine/classes/LocalScript.md).
2. Paste in the following code sample to create and customize a [ScreenGui](../reference/engine/classes/ScreenGui.md) object. You can modify the following code with your own values to create your design.

```lua title="Script-Created Loading Screen"
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local loadingScreen = Instance.new("ScreenGui")
loadingScreen.IgnoreGuiInset = true
loadingScreen.Parent = playerGui

-- Replace ScreenGui values with your own
local textLabel = Instance.new("TextLabel")
textLabel.Size = UDim2.new(1, 0, 1, 0)
textLabel.BackgroundColor3 = Color3.fromRGB(0, 20, 40)
textLabel.Font = Enum.Font.DenkOne
textLabel.TextColor3 = Color3.new(0.8, 0.8, 0.8)
textLabel.Text = "Loading"
textLabel.TextSize = 32
textLabel.Parent = loadingScreen

-- Remove the default loading screen
ReplicatedFirst:RemoveDefaultLoadingScreen()

task.wait(5)  -- Force custom loading screen to appear for a minimum time

if not game:IsLoaded() then
	game.Loaded:Wait()
end

loadingScreen:Destroy()
```

### From existing GUI

Instead of creating a loading screen [ScreenGui](../reference/engine/classes/ScreenGui.md) entirely through a [LocalScript](../reference/engine/classes/LocalScript.md), you can also reference an existing [ScreenGui](../reference/engine/classes/ScreenGui.md) in your place hierarchy. Ensure that your game includes the referenced [ScreenGui](../reference/engine/classes/ScreenGui.md) within [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md) and that the [ScreenGui](../reference/engine/classes/ScreenGui.md) includes UI elements like [TextLabels](../reference/engine/classes/TextLabel.md) and [ImageLabels](../reference/engine/classes/ImageLabel.md).

To demonstrate this process, the following [LocalScript](../reference/engine/classes/LocalScript.md) references a [ScreenGui](../reference/engine/classes/ScreenGui.md) named **LoadingScreen** within [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md), then it removes the default loading screen so the only loading screen a player can see is your own custom loading screen.



Remember that you can design your loading screen [ScreenGui](../reference/engine/classes/ScreenGui.md) within the [StarterGui](../reference/engine/classes/StarterGui.md) container to preview it, then move it to [ReplicatedFirst](../reference/engine/classes/ReplicatedFirst.md) once you're satisfied with the result.



```lua title="Reference Existing Loading Screen"
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local loadingScreen = ReplicatedFirst:FindFirstChild("LoadingScreen")
if loadingScreen then
	loadingScreen.IgnoreGuiInset = true
	loadingScreen.Parent = playerGui

	-- Remove the default loading screen
	ReplicatedFirst:RemoveDefaultLoadingScreen()

	task.wait(5)  -- Force screen to appear for a minimum number of seconds

	if not game:IsLoaded() then
		game.Loaded:Wait()
	end

	loadingScreen:Destroy()
end
```

## Add animations

In addition to static custom loading screens, you can add animations to enhance the loading screen and indicate loading progress. The easiest way to do this is to create a UI element, such as a [TextLabel](../reference/engine/classes/TextLabel.md) or [ImageLabel](../reference/engine/classes/ImageLabel.md), then to animate it using [TweenService](../reference/engine/classes/TweenService.md). For example, the following code sample creates a new [ScreenGui](../reference/engine/classes/ScreenGui.md) with a child [ImageLabel](../reference/engine/classes/ImageLabel.md), removes the default loading screen, then [TweenService](../reference/engine/classes/TweenService.md) fades in and rotates the central elements until the game loads.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/misc/Loading-Animation.mp4)



```lua title="Script-Created Loading Screen (Animated)"
local Players = game:GetService("Players")
local ReplicatedFirst = game:GetService("ReplicatedFirst")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local loadingScreen = Instance.new("ScreenGui")
loadingScreen.IgnoreGuiInset = true
loadingScreen.Parent = playerGui

local textLabel = Instance.new("TextLabel")
textLabel.Size = UDim2.new(1, 0, 1, 0)
textLabel.BackgroundColor3 = Color3.fromRGB(0, 20, 40)
textLabel.Font = Enum.Font.DenkOne
textLabel.TextColor3 = Color3.new(0.8, 0.8, 0.8)
textLabel.Text = "Loading"
textLabel.TextSize = 32
textLabel.TextTransparency = 1
textLabel.Parent = loadingScreen

local loadingRing = Instance.new("ImageLabel")
loadingRing.Size = UDim2.new(0, 256, 0, 256)
loadingRing.BackgroundTransparency = 1
loadingRing.Image = "rbxassetid://4965945816"
loadingRing.AnchorPoint = Vector2.new(0.5, 0.5)
loadingRing.Position = UDim2.new(0.5, 0, 0.5, 0)
loadingRing.ImageTransparency = 1
loadingRing.Parent = loadingScreen

-- Remove the default loading screen
ReplicatedFirst:RemoveDefaultLoadingScreen()

-- Initiate and start fade-in tweens
local fadeTweenInfo = TweenInfo.new(1, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, 2)
local fadeTween1 = TweenService:Create(textLabel, fadeTweenInfo, {TextTransparency = 0})
local fadeTween2 = TweenService:Create(loadingRing, fadeTweenInfo, {ImageTransparency = 0})
fadeTween1:Play()
fadeTween2:Play()

-- Initiate and start rotation tween
local tweenInfo = TweenInfo.new(4, Enum.EasingStyle.Linear, Enum.EasingDirection.In, -1)
local tween = TweenService:Create(loadingRing, tweenInfo, {Rotation = 360})
tween:Play()

task.wait(5)  -- Force screen to appear for a minimum number of seconds

if not game:IsLoaded() then
	game.Loaded:Wait()
end

loadingScreen:Destroy()
```

Related: [Subject index](../../Indexes/players.md) · [Reference home](../../INDEX.md)
