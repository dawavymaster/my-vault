---
title: Cross-server messaging — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud-services/cross-server-messaging.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/cross-server-messaging.md
license: CC-BY-4.0 prose; MIT code samples
---

# Cross-server messaging

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud-services/cross-server-messaging.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Normally, the code within a game can only affect the server or clients that it's running on, but there may be situations where you want different servers to communicate with each other, including:

- **Global Announcements** &mdash; Send announcements such as "A user found a special item!" to all the game's servers.
- **Real-Time Server Browser** &mdash; Compile a list of all the game's servers and who is in them (updated every minute) and display the list on a maximum of 20 servers.

You can support cross-server messaging in your game using [MessagingService](../reference/engine/classes/MessagingService.md). You can also use the [Teleportation Playground](https://www.roblox.com/games/3112653247/Teleportation-Playground) sample game to see how cross‑server messaging works before you implement it. Lastly, see [here](../cloud/guides/usage-messaging.md) to explore cross‑server communication using external tools.

## Cross-server messaging setup

To enable cross-server messaging, you must set up a **topic** which is a customized message channel that's accessible from multiple servers. After you create a topic, you can [subscribe users](#subscribe-users-to-receive-messages) to the topic to receive messages and enable [publishing messages](#publish-messages) to the topic.

### Subscribe users to receive messages

Use [MessagingService:SubscribeAsync()](../reference/engine/classes/MessagingService.md) to subscribe users to a topic and specify a callback function that detects messages publishing to that topic. For example, the following code sample subscribes all users to a **FriendServerEvent** topic that receives messages when any user is teleported to a different server.

```lua
local MessagingService = game:GetService("MessagingService")
local Players = game:GetService("Players")

local MESSAGING_TOPIC = "FriendServerEvent"

Players.PlayerAdded:Connect(function(player)
	-- Subscribe to the topic
	local subscribeSuccess, subscribeConnection = pcall(function()
		return MessagingService:SubscribeAsync(MESSAGING_TOPIC, function(message)
			print(message.Data)
		end)
	end)
	if subscribeSuccess then
		-- Unsubscribe from topic upon player ancestry change
		player.AncestryChanged:Connect(function()
			subscribeConnection:Disconnect()
		end)
	end
end)
```

### Publish messages

Use [MessagingService:PublishAsync()](../reference/engine/classes/MessagingService.md) to match a specific topic and publish a message to it. For example, the following code sample uses [PublishAsync()](../reference/engine/classes/MessagingService.md) to notify all users when a user joins a new server, including the [Player.Name](../reference/engine/classes/Player.md) representing the user's display name and the [JobId](../reference/engine/classes/DataModel.md), a unique identifier for the running game server instance.

```lua
local MessagingService = game:GetService("MessagingService")
local Players = game:GetService("Players")

local MESSAGING_TOPIC = "FriendServerEvent"

Players.PlayerAdded:Connect(function(player)
	-- Publish to topic
	local publishSuccess, publishResult = pcall(function()
		local message = player.Name .. " joined server with 'JobId' of " .. game.JobId
		MessagingService:PublishAsync(MESSAGING_TOPIC, message)
	end)
	if not publishSuccess then
		print(publishResult)
	end
end)
```

Related: [Subject index](../../Indexes/cloud-services.md) · [Reference home](../../INDEX.md)
