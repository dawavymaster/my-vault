---
title: Custom text chat UI — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/examples/simple-custom-frontend-ui.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/simple-custom-frontend-ui.md
license: CC-BY-4.0 prose; MIT code samples
---

# Custom text chat UI

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/simple-custom-frontend-ui.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

This example shows how to use the [TextChatService](../../reference/engine/classes/TextChatService.md) class to design your own frontend. It reuses the default text channels from [CreateDefaultTextChannels](../../reference/engine/classes/TextChatService.md) and is very simple compared to the default UI.

1. Disable the default UI that comes with the [TextChatService](../../reference/engine/classes/TextChatService.md) by setting the [ChatWindowConfiguration.Enabled](../../reference/engine/classes/ChatWindowConfiguration.md) and [ChatInputBarConfiguration.Enabled](../../reference/engine/classes/ChatInputBarConfiguration.md) properties to `false` in Studio's **Properties** window.
2. Create a replacement for the chat input bar. This is the text box that emits messages when the user presses <kbd>Enter</kbd>.

   1. Create a [ScreenGui](../../reference/engine/classes/ScreenGui.md) and parent it to [StarterGui](../../reference/engine/classes/StarterGui.md).
   2. Create a [TextBox](../../reference/engine/classes/TextBox.md) and parent it to the new [ScreenGui](../../reference/engine/classes/ScreenGui.md), then [reposition](../../ui/position-and-size.md#position) and [resize](../../ui/position-and-size.md#size) it as desired.
   3. Create a [LocalScript](../../reference/engine/classes/LocalScript.md) and parent it to the new [TextBox](../../reference/engine/classes/TextBox.md).
   4. Add the following code to the [LocalScript](../../reference/engine/classes/LocalScript.md):

			```lua title="Client"
			local TextChatService = game:GetService("TextChatService")

			-- RBXGeneral is the default public channel
			local RBXGeneral = TextChatService:FindFirstChild("TextChannels"):WaitForChild("RBXGeneral")

			local textBox = script.Parent
			textBox.FocusLost:Connect(function(enterPressed)
				local text = textBox.Text
				if enterPressed and #text > 0 then
					local success, response = pcall(function()
						return RBXGeneral:SendAsync(textBox.Text)
					end)

					if not success then
						RBXGeneral:DisplaySystemMessage("Failed to send message")
					end

					-- Users expect the input box to be cleared after sending a message
					textBox.Text = ""
				end
			end)
			```

3. Create a replacement for the chat window. This is the [ScrollingFrame](../../reference/engine/classes/ScrollingFrame.md) that displays messages as they are received from [TextChatService.MessageReceived](../../reference/engine/classes/TextChatService.md). This step also creates a [UIListLayout](../../reference/engine/classes/UIListLayout.md) to automatically layout the messages.

   1. Create another new [ScreenGui](../../reference/engine/classes/ScreenGui.md) and parent it to [StarterGui](../../reference/engine/classes/StarterGui.md).
   2. Create a [ScrollingFrame](../../reference/engine/classes/ScrollingFrame.md) and parent it to the `ScreenGui`, then [reposition](../../ui/position-and-size.md#position) and [resize](../../ui/position-and-size.md#size) it as desired.
   3. Create a [UIListLayout](../../reference/engine/classes/UIListLayout.md) and parent it to the [ScrollingFrame](../../reference/engine/classes/ScrollingFrame.md).
   4. Create a [LocalScript](../../reference/engine/classes/LocalScript.md) and parent it to the [ScrollingFrame](../../reference/engine/classes/ScrollingFrame.md).
   5. Add the following code to the [LocalScript](../../reference/engine/classes/LocalScript.md):

		```lua title="Client"
		local TextChatService = game:GetService("TextChatService")

		-- Function to create a new text label for each message received
		local function addMessageGui(textChatMessage: TextChatMessage)
			local isOutgoingMessage = textChatMessage.Status == Enum.TextChatMessageStatus.Sending

			local parent = script.Parent

			local originalLabel = parent:FindFirstChild(textChatMessage.MessageId)
			if originalLabel then
				originalLabel.Text = textChatMessage.Text
				originalLabel.BackgroundTransparency = if isOutgoingMessage then 0.5 else 0
			else
				local textLabel = Instance.new("TextLabel")
				textLabel.BorderSizePixel = 0
				textLabel.Font = Enum.Font.BuilderSans
				textLabel.TextSize = 18
				textLabel.TextXAlignment = Enum.TextXAlignment.Left
				textLabel.BackgroundTransparency = if isOutgoingMessage then 0.5 else 0
				textLabel.BackgroundColor3 = Color3.fromRGB(0, 0, 0)
				textLabel.TextColor3 = Color3.fromRGB(255, 255, 255)
				textLabel.Name = textChatMessage.MessageId
				textLabel.AutomaticSize = Enum.AutomaticSize.XY
				textLabel.Text = textChatMessage.Text
				textLabel.Parent = parent
			end
		end

		-- Start listening for incoming messages
		TextChatService.MessageReceived:Connect(addMessageGui)
		```

		

		When using the [TextChatService.MessageReceived](../../reference/engine/classes/TextChatService.md) event, it's important to check if the message already exists in the chat window. This event is called once when sending and once when the message is received from the server.
		

4. Test your game by sending messages in the chat input bar. You should see the messages appear in the chat window. You can then expand on this example by adding features such as focusing the [TextBox](../../reference/engine/classes/TextBox.md) when a key is pressed or adding [chat tags](group-chat-tags.md).

Related: [Subject index](../../../Indexes/chat.md) · [Reference home](../../../INDEX.md)
