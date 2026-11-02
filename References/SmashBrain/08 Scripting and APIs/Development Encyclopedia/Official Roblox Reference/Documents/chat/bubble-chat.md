---
title: Customize bubble chat — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/bubble-chat.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/bubble-chat.md
license: CC-BY-4.0 prose; MIT code samples
---

# Customize bubble chat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/bubble-chat.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

With [TextChatService](in-experience-text-chat.md), you can use bubble chat to display customizable speech chat bubbles above user avatars and NPCs. Bubble chat can make your game more visually immersive and help users easily identify messages and their speakers in a contextually relevant manner. This feature is especially useful for games where users need to focus on the content in the meantime communicating with others in a less obtrusive way.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Player-Conversation-Bubbles.mp4)


## Enable bubble chat

To enable bubble chat in your game:

1. In the **Explorer** window, select [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md) under [TextChatService](../reference/engine/classes/TextChatService.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatService-BubbleChatConfiguration.png)

2. In the **Properties** window, check the [BubbleChatConfiguration.Enabled](../reference/engine/classes/BubbleChatConfiguration.md) checkbox.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatService-BubbleChatConfiguration-Enabled.png)

## Bubble customization

After enabling bubble chat, you can customize the appearance and behavior of your chat bubbles to match your game's theme. Use the **Properties** window of [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md) for [basic](#basic-customization) changes like text color and spacing, or implement [advanced](#advanced-customization) customization for bubble background images and other visual adjustments.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatService-BubbleChatConfiguration.png)

Alternatively, add a [LocalScript](../reference/engine/classes/LocalScript.md) in [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md) with all your customization settings. This allows the engine to apply your customizations during runtime, overriding the settings in Studio. It's useful for adding special effects to chat bubbles when users trigger certain events or conditions.

### Basic customization

The following table shows common bubble chat customization properties. For a full list of customization properties, see [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md).





### Appearance


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BackgroundColor3](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Background color of bubbles in [Color3](../reference/engine/datatypes/Color3.md).</td>
		<td>
`[250, 250, 250]`
</td>
	</tr>
	<tr>
		<td>[FontFace](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>[Font](../reference/engine/datatypes/Font.md) of the bubble text.</td>
		<td>[BuilderSansMedium](../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>[TextColor3](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Color of bubble text in [Color3](../reference/engine/datatypes/Color3.md).</td>
		<td>`[57, 59, 61]`</td>
	</tr>
	<tr>
		<td>[TextSize](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Size of bubble text.</td>
		<td>`16`</td>
	</tr>
</tbody>
</table>




### Behavior


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[Enabled](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Indicating whether bubble chat is enabled in the game.</td>
		<td>`true` (checked)</td>
	</tr>
	<tr>
		<td>[AdorneeName](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>String name of the body part or [Attachment](../reference/engine/classes/Attachment.md) that bubbles attach to; if multiple instances of the same name exist, the system attaches to the first instance found.</td>
		<td>`HumanoidRootPart`</td>
	</tr>
	<tr>
		<td>[BubbleDuration](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Time before a bubble fades out, in seconds.</td>
		<td>`30`</td>
	</tr>
	<tr>
		<td>[BubblesSpacing](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Vertical space between stacked bubbles, in pixels.</td>
		<td>`6`</td>
	</tr>
	<tr>
		<td>[LocalPlayerStudsOffset](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>If adorned to the local player, the offset of bubbles in studs from their adornee, relative to the camera orientation ([Vector3](https://create.roblox.com/docs/reference/engine/datatypes/Vector3.md%29).</td>
		<td>`(0, 0, 0)`</td>
	</tr>
	<tr>
		<td>[MaxDistance](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Maximum distance from the camera that bubbles are shown.</td>
		<td>`100`</td>
	</tr>
	<tr>
		<td>[MinimizeDistance](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Distance from the camera when bubbles turn into a single bubble with an ellipsis&nbsp;(**&ctdot;**) to indicate chatter.</td>
		<td>`40`</td>
	</tr>
	<tr>
		<td>[VerticalStudsOffset](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Extra space between bubbles and their adornee, in studs.</td>
		<td>`0`</td>
	</tr>
	<tr>
		<td>[MaxBubbles](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Maximum number of bubbles displayed before older bubbles disappear.</td>
		<td>`3`</td>
	</tr>
</tbody>
</table>





### Advanced customization

For advanced customization of your bubble, add UI objects representing certain aspects of the bubble appearance as children under [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md), including:

- [ImageLabel](../reference/engine/classes/ImageLabel.md) for background image settings.
- [UIGradient](../reference/engine/classes/UIGradient.md) for background gradient settings.
- [UICorner](../reference/engine/classes/UICorner.md) for the corner shape of bubbles.
- [UIPadding](../reference/engine/classes/UIPadding.md) for the padding space between the text and bubble edges, relative to the parent's normal size.

After adding these objects, you can modify properties of these objects applicable to chat bubbles for advanced bubble customization. The following example [LocalScript](../reference/engine/classes/LocalScript.md) adds a background image and sharp corners to bubbles:

```lua title="Advanced Bubble Customization"
local TextChatService = game:GetService("TextChatService")

local bubbleChatConfiguration = TextChatService.BubbleChatConfiguration
bubbleChatConfiguration.TailVisible = false
bubbleChatConfiguration.TextColor3 = Color3.fromRGB(220, 50, 50)
bubbleChatConfiguration.FontFace = Font.fromEnum(Enum.Font.LuckiestGuy)

local bubbleUICorner = bubbleChatConfiguration:FindFirstChildOfClass("UICorner")
if not bubbleUICorner then
	bubbleUICorner = Instance.new("UICorner")
	bubbleUICorner.Parent = bubbleChatConfiguration
end
bubbleUICorner.CornerRadius = UDim.new(0, 0)

local bubbleUIPadding = bubbleChatConfiguration:FindFirstChildOfClass("UIPadding")
if not bubbleUIPadding then
	bubbleUIPadding = Instance.new("UIPadding")
	bubbleUIPadding.Parent = bubbleChatConfiguration
end
bubbleUIPadding.PaddingTop = UDim.new(0, 20)
bubbleUIPadding.PaddingRight = UDim.new(0, 10)
bubbleUIPadding.PaddingBottom = UDim.new(0, 15)
bubbleUIPadding.PaddingLeft = UDim.new(0, 10)

local bubbleImageLabel = bubbleChatConfiguration:FindFirstChildOfClass("ImageLabel")
if not bubbleImageLabel then
	bubbleImageLabel = Instance.new("ImageLabel")
	bubbleImageLabel.Parent = bubbleChatConfiguration
end
bubbleImageLabel.Image = "rbxassetid://109157529833093"
bubbleImageLabel.ScaleType = Enum.ScaleType.Slice
bubbleImageLabel.SliceCenter = Rect.new(40, 40, 320, 120)
bubbleImageLabel.SliceScale = 0.5
```

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Advanced-Bubble.png)

The following tables outline the available [GuiObject](../reference/engine/classes/GuiObject.md) and [appearance modifier](../ui/appearance-modifiers.md) children along with their valid customization properties:





### ImageLabel


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[Image](../reference/engine/classes/ImageLabel.md)</td>
		<td>Asset ID of the bubble background image.</td>
		<td></td>
	</tr>
	<tr>
		<td>[ImageColor3](../reference/engine/classes/ImageLabel.md)</td>
		<td>Color tint of the bubble background image in [Color3](../reference/engine/datatypes/Color3.md).</td>
		<td>
`[255, 255, 255]`
</td>
	</tr>
	<tr>
		<td>[ImageRectOffset](../reference/engine/classes/ImageLabel.md)</td>
		<td>Offset of the image area to be displayed from the top-left in pixels.</td>
		<td>`(0, 0)`</td>
	</tr>
	<tr>
		<td>[ImageRectSize](../reference/engine/classes/ImageLabel.md)</td>
		<td>Size of the image area to be displayed in pixels. To display the entire image, set either dimension to `0`.</td>
		<td>`(0, 0)`</td>
	</tr>
	<tr>
		<td>[ScaleType](../reference/engine/classes/ImageLabel.md)</td>
		<td>The scale type for rendering the image when its size is different from the absolute size of the bubble.</td>
		<td>[Stretch](../reference/engine/enums/ScaleType.md)</td>
	</tr>
	<tr>
		<td>[SliceCenter](../reference/engine/classes/ImageLabel.md)</td>
		<td>Slice boundaries of the image if the image is a 9-sliced image. Only applicable when you set [ScaleType](../reference/engine/classes/ImageLabel.md) as [Slice](../reference/engine/enums/ScaleType.md). </td>
		<td>`(0, 0, 0, 0)`</td>
	</tr>
	<tr>
		<td>[SliceScale](../reference/engine/classes/ImageLabel.md)</td>
		<td>Scale ratio of slice edges if the image is a 9-sliced image. Only applicable when you set [ScaleType](../reference/engine/classes/ImageLabel.md) as [Slice](../reference/engine/enums/ScaleType.md).</td>
		<td>`1`</td>
	</tr>
	<tr>
		<td>[TileSize](../reference/engine/classes/ImageLabel.md)</td>
		<td>Tiling size of the image. Only applicable when you set [ScaleType](../reference/engine/classes/ImageLabel.md) as [Tile](../reference/engine/enums/ScaleType.md).</td>
		<td>`(1, 0, 1, 0)`</td>
	</tr>
</tbody>
</table>




### UIGradient


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[Enabled](../reference/engine/classes/UIGradient.md)</td>
		<td>Indicating whether the bubble background gradient is enabled. </td>
		<td>`false`&nbsp;(unchecked)</td>
	</tr>
	<tr>
		<td>[Color](../reference/engine/classes/UIGradient.md)</td>
		<td>Color of the background gradient.</td>
		<td>
`[250, 250, 250]`
</td>
	</tr>
	<tr>
		<td>[Offset](../reference/engine/classes/UIGradient.md)</td>
		<td>Scalar translation of the gradient from the center of the bubble.</td>
		<td>`(0, 0)`</td>
	</tr>
	<tr>
		<td>[Rotation](../reference/engine/classes/UIGradient.md)</td>
		<td>Clockwise rotation, in degrees, of the gradient starts from left to right.</td>
		<td>`0`</td>
	</tr>
	<tr>
		<td>[Transparency](../reference/engine/classes/UIGradient.md)</td>
		<td>Transparency of the background gradient.</td>
		<td>`(1, 0)`</td>
	</tr>
</tbody>
</table>




### UICorner


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[CornerRadius](../reference/engine/classes/UICorner.md)</td>
		<td>Radius of the bubble corner shape in pixels.</td>
		<td>
`(0, 12)`
</td>
	</tr>
</tbody>
</table>




### UIPadding


<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[PaddingBottom](../reference/engine/classes/UIPadding.md)</td>
		<td>Padding on the bottom. </td>
		<td>[UDim.new(0,8)](../reference/engine/datatypes/UDim.md)</td>
	</tr>
	<tr>
		<td>[PaddingLeft](../reference/engine/classes/UIPadding.md)</td>
		<td>Padding on the left.</td>
		<td>[UDim.new(0,8)](../reference/engine/datatypes/UDim.md)</td>
	</tr>
	<tr>
		<td>[PaddingRight](../reference/engine/classes/UIPadding.md)</td>
		<td>Padding on the right.</td>
		<td>[UDim.new(0,8)](../reference/engine/datatypes/UDim.md)</td>
	</tr>
	<tr>
		<td>[PaddingTop](../reference/engine/classes/UIPadding.md)</td>
		<td>Padding on the top.</td>
		<td>[UDim.new(0,8)](../reference/engine/datatypes/UDim.md)</td>
	</tr>
</tbody>
</table>





## Per-bubble customization

You can individually style and modify chat bubble behaviors based on specific conditions in order to override your general settings. For example, you can use chat bubbles to differentiate NPCs and users, highlight critical health status, and apply special effects to messages with pre-defined keywords.

To set per-bubble customization, add a client-side [LocalScript](../reference/engine/classes/LocalScript.md) using [BubbleChatMessageProperties](../reference/engine/classes/BubbleChatMessageProperties.md), which overrides matching properties of [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md), and the [TextChatService.OnBubbleAdded](../reference/engine/classes/TextChatService.md) callback to specify how to customize each bubble. The callback supplies you with the [TextChatMessage](../reference/engine/classes/TextChatMessage.md) property as well as the adornee, so you can apply the customization based on attributes associated with users, the chat text content, user character properties, and any special conditions you want to define.

The following basic customization properties are available for per-bubble customization:

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BackgroundColor3](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Background color of bubbles in [Color3](../reference/engine/datatypes/Color3.md).</td>
		<td>`(250, 250, 250)`</td>
	</tr>
		<tr>
		<td>[BackgroundTransparency](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Background transparency of bubbles.</td>
		<td>`0.1`</td>
	</tr>
	<tr>
		<td>[FontFace](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>[Font](../reference/engine/datatypes/Font.md) of the bubble text.</td>
		<td>[BuilderSansMedium](../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>[TextColor3](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Color of bubble text in [Color3](../reference/engine/datatypes/Color3.md).</td>
		<td>`[57, 59, 61]`</td>
	</tr>
	<tr>
		<td>[TextSize](../reference/engine/classes/BubbleChatConfiguration.md)</td>
		<td>Size of bubble text.</td>
		<td>`16`</td>
	</tr>
</tbody>
</table>

The following example adds special appearance to VIP users' chat bubbles by checking if a chat message sender has the `IsVIP` attribute:

```lua title="VIP Bubbles"
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

-- Event handler for when a new chat bubble is added to the game
TextChatService.OnBubbleAdded = function(message: TextChatMessage, adornee: Instance)
	-- Check if the chat message has a TextSource (sender) associated with it
	if message.TextSource then
		-- Create a new BubbleChatMessageProperties instance to customize the chat bubble
		local bubbleProperties = Instance.new("BubbleChatMessageProperties")

		-- Get the user who sent the chat message based on their UserId
		local player = Players:GetPlayerByUserId(message.TextSource.UserId)

		if player:GetAttribute("IsVIP") then
			-- If the player is a VIP, customize the chat bubble properties
			bubbleProperties.TextColor3 = Color3.fromHex("#F5CD30")
			bubbleProperties.BackgroundColor3 = Color3.fromRGB(25, 27, 29)
			bubbleProperties.FontFace = Font.fromEnum(Enum.Font.PermanentMarker)
		end
		return bubbleProperties
	end
end
```

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/VIP-Bubble.mp4)


All advanced customization options are available for per-bubble customization. Similar to advanced customization for general bubbles, add instances that you want to customize as children of [BubbleChatMessageProperties](../reference/engine/classes/BubbleChatMessageProperties.md). The following example adds a special gradient effect along with other properties to chat bubbles of users with low health status by checking the [Humanoid.Health](../reference/engine/classes/Humanoid.md) property of chat message senders' characters:

```lua title="Low Health Bubbles"
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

-- Event handler for when a new chat bubble is added to the game
TextChatService.OnBubbleAdded = function(message: TextChatMessage, adornee: Instance)
	-- Check if the chat message has a TextSource (sender) associated with it
	if message.TextSource then
		-- Get the user who sent the chat message by using their UserId
		local player = Players:GetPlayerByUserId(message.TextSource.UserId)

		-- Find the humanoid in the user's character
		local humanoid = player.Character:FindFirstChildWhichIsA("Humanoid")

		if humanoid and humanoid.Health < 25 then
			-- Create a new BubbleChatMessageProperties instance to customize the chat bubble
			local bubbleProperties :BubbleChatMessageProperties = Instance.new("BubbleChatMessageProperties")

			-- Customize the chat bubble properties for low health condition
			bubbleProperties.BackgroundColor3 = Color3.fromRGB(245, 245, 245)
			bubbleProperties.TextColor3 = Color3.fromRGB(234, 51, 96)
			bubbleProperties.TextSize = 20
			bubbleProperties.FontFace = Font.fromEnum(Enum.Font.DenkOne)

			-- Add a UIGradient as a child to customize the gradient
			local uiGradient : UIGradient = Instance.new("UIGradient")
			uiGradient.Color = ColorSequence.new(Color3.fromRGB(110, 4, 0), Color3.fromRGB(0, 0, 0))
			uiGradient.Rotation = 90
			uiGradient.Parent = bubbleProperties

			return bubbleProperties
		end
	end
end
```

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Low-Health-Bubble.mp4)


## Manually display bubbles

You might want to display a chat bubble when players haven't sent a message, such as with NPCs. Use the [TextChatService:DisplayBubble](../reference/engine/classes/TextChatService.md) method to manually display a chat bubble.

Customization of these bubbles is the same as the customization of the bubbles that are automatically displayed when Players send messages through TextChannels using the [[TextChatService.OnBubbleAdded](../reference/engine/classes/TextChatService.md) callback](#per-bubble-customization).



To generate speech or other text using an LLM, see the [TextGenerator](../reference/engine/classes/TextGenerator.md) class.



### NPC bubbles

Display chat bubbles for non-player characters (NPCs) by calling [TextChatService:DisplayBubble(character, message)](../reference/engine/classes/TextChatService.md), with the NPC character and the message as parameters. These bubbles are customizable using the [TextChatService.OnBubbleAdded](../reference/engine/classes/TextChatService.md) callback just like any other chat bubble.

[TextChatService:DisplayBubble()](../reference/engine/classes/TextChatService.md) only works on client-side scripts, so be sure to use a [Script](../reference/engine/classes/Script.md) with [RunContext](../reference/engine/classes/BaseScript.md) set to [RunContext.Client](../reference/engine/enums/RunContext.md), or a [LocalScript](../reference/engine/classes/LocalScript.md) in an [appropriate container](../projects/data-model.md#client), such as [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md). If you attach a [ProximityPrompt](../reference/engine/classes/ProximityPrompt.md) to an NPC, a script for displaying a chat bubble might look like this:

```lua
local TextChatService = game:GetService("TextChatService")
local Workspace = game:GetService("Workspace")

local prompt = Workspace.SomeNPC.ProximityPrompt
local head = prompt.Parent:WaitForChild("Head")

prompt.Triggered:Connect(function()
	TextChatService:DisplayBubble(head, "Hello world!")
end)
```

Related: [Subject index](../../Indexes/chat.md) · [Reference home](../../INDEX.md)
