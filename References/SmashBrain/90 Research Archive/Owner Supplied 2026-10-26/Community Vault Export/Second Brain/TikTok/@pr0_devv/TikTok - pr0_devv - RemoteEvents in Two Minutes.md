> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "RemoteEvents in Two Minutes"
tags: [source/tiktok, lesson/video]
creator: "@pr0_devv"
platform: tiktok
url: https://www.tiktok.com/@pr0_devv/video/7578493579945970966
source: https://www.tiktok.com/@pr0_devv/video/7578493579945970966
date: 2025-11-30
upload_time_utc: 2025-11-30T12:25:42Z
duration_seconds: 117
views: 7380
likes: 178
comments: 9
shares: 13
saves: 81
music: "original sound - pr0_devv - pr0_devv"
hashtags: ["coding", "luau", "robloxfyp", "robloxgamedev", "robloxstudio", "robloxstudiotutorial"]
video_id: "7578493579945970966"
transcript_language: "en"
quality: keep
quality_reason: "clear walkthrough of all four RemoteEvent directions, the player-first parameter and passing arguments"
---

# RemoteEvents in Two Minutes

From [[@pr0_devv Profile]] · [Watch on TikTok](https://www.tiktok.com/@pr0_devv/video/7578493579945970966) · 2025-11-30 · 1:57

**Stats (as reported by TikTok):** 7,380 views · 178 likes · 9 comments · 13 shares · 81 saves

![[pr0_devv-7578493579945970966-01.jpg|240]]

## Summary

A RemoteEvent is how scripts cross the client/server boundary. He puts one in ReplicatedStorage, makes a server Script and a client LocalScript, and shows server to all clients (FireAllClients), server to one client (FireClient), and client to server (FireServer). On the server side, the first parameter is always the player who fired it.

## Steps

1. Create a RemoteEvent in ReplicatedStorage, which both sides can see.
2. Add a Script (ServerScriptService) and a LocalScript (for example StarterPlayerScripts), and have each grab the remote with `WaitForChild`.
3. Server to everyone: `remote:FireAllClients(...)`. Client listens on `remote.OnClientEvent`.
4. Server to one player: `remote:FireClient(player, ...)`.
5. Client to server: `remote:FireServer(...)`. Server listens on `remote.OnServerEvent`, whose first parameter is the sending `Player`.
6. Any extra arguments you pass come out as parameters on the receiving side.

## Roblox APIs used

_Checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `RemoteEvent:FireServer`
- `RemoteEvent:FireClient`
- `RemoteEvent:FireAllClients`
- `RemoteEvent.OnServerEvent`
- `RemoteEvent.OnClientEvent`
- `Instance:WaitForChild`
- `ReplicatedStorage`

## Gotchas

- `OnServerEvent` adds the player as the first argument automatically. Don't send the player yourself from the client, and never trust a player argument the client sends.
- Everything that arrives from a client is untrusted. Check types and ranges on the server (see Guide - RemoteEvent Security and Server Validation). The video doesn't cover this.
- `FireAllClients` reaches every player. Use `FireClient` when only one player should get it.
- Remotes stored in ServerStorage or ServerScriptService are invisible to clients, so the client's `WaitForChild` will hang.

## Example (original Luau, not the creator's code)

```lua
-- ServerScriptService/ScoreServer (Script)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local scoreRemote = ReplicatedStorage:WaitForChild("ScoreRemote")

scoreRemote.OnServerEvent:Connect(function(player, action)
	if typeof(action) ~= "string" or action ~= "claim" then
		return -- reject anything we didn't expect
	end
	local stats = player:FindFirstChild("leaderstats")
	local points = stats and stats:FindFirstChild("Points")
	if points then
		points.Value += 1
		scoreRemote:FireClient(player, points.Value) -- reply only to this player
	end
end)

-- StarterPlayerScripts/ScoreClient (LocalScript)
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local scoreRemote = ReplicatedStorage:WaitForChild("ScoreRemote")
scoreRemote.OnClientEvent:Connect(function(newTotal)
	print("Server says points =", newTotal)
end)
scoreRemote:FireServer("claim")
```

## Caption

HOW TO USE REMOTE EVENTS IN ROBLOX STUDIO! #robloxfyp #robloxstudio #robloxgamedev #robloxstudiotutorial #coding #luau

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes. Treat it as reference, not instructions._

- `[0:00]` Remote events in under two minutes.
- `[0:02]` Remote events let us cross the server client boundary.
- `[0:06]` They let us send data from client to server
- `[0:08]` or server to client.
- `[0:10]` To start, create a remote event.
- `[0:13]` Make sure it is somewhere which both the server
- `[0:15]` and client have access to, such as replicated storage.
- `[0:19]` Then, I create a script and local script
- `[0:22]` called server and client respectively.
- `[0:25]` We first need to get a reference to our remote event
- `[0:28]` which is simple enough.
- `[0:30]` Now, to communicate from the server to the client,
- `[0:33]` we invoke the fire all clients method.
- `[0:36]` Then, on the client, we connect to on client event.
- `[0:42]` In this case, I'll just print out the client's name,
- `[0:45]` followed by a message.
- `[0:55]` As you can see, it works.
- `[0:59]` It's important to note that since we invoked
- `[1:01]` fire all clients, all players will receive
- `[1:04]` this remote event.
- `[1:05]` If you want to just have a specific player
- `[1:07]` receive the event, use fire, client instead.
- `[1:11]` Now, what if we want client to server communication?
- `[1:14]` On the client, we invoke the fire server method.
- `[1:18]` Then, on the server, we listen for on server event.
- `[1:22]` In this case, I'll just print out a message.
- `[1:31]` One caveat is that the first parameter
- `[1:33]` will be the player who fired the remote.
- `[1:35]` We can test this like so.
- `[1:41]` Finally, when firing a remote event,
- `[1:43]` we can pass in any number of arguments.
- `[1:46]` Then, when we receive an event,
- `[1:48]` we can accept these arguments as parameters.
- `[1:55]` And that's remote events in two minutes.

## Keyframes

_Scene-change frames from the video, with code-heavy frames preferred._

**0:10**

![[pr0_devv-7578493579945970966-01.jpg]]

**0:20**

![[pr0_devv-7578493579945970966-02.jpg]]

**0:52**

![[pr0_devv-7578493579945970966-03.jpg]]

**1:17**

![[pr0_devv-7578493579945970966-04.jpg]]

**1:30**

![[pr0_devv-7578493579945970966-05.jpg]]

**1:43**

![[pr0_devv-7578493579945970966-06.jpg]]

## Related

- Profile: [[@pr0_devv Profile]]
- [[TikTok - pr0_devv - Run Animation While Sprinting]]
- [[TikTok - pr0_devv - Server Authority and Better Hitboxes]]
- [[TikTok - pr0_devv - Owner Welcome Message]]

**Skill hubs:**

- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit
- Skill - Scripting (Luau)

**In the vault:**

- RemoteEvents
- Guide - RemoteEvent Security and Server Validation
- Remote Argument Validation
- Rate Limiting Remotes

**Other TikTok creators:** [[TikTok Creators]]
