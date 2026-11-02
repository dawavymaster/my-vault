> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to start using Server Authority on Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, topic-scripting-luau, topic-roblox-api, topic-physics]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=-DJy_CfK2Vk
video_id: "-DJy_CfK2Vk"
original_title: "How to start using Server Authority on Roblox"
date: 2026-08-11
duration: "7:34"
duration_seconds: 454
views: 37035
likes: 508
comments: 129
chapters: 4
quality: keep
quality_score: 30.2
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to start using Server Authority on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=-DJy_CfK2Vk) · 2026-08-11 · 7:34 · 37,035 views · 508 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators--DJy_CfK2Vk-02_00032s_enabling-server-authority.jpg|480]]

## Summary

Jason (Dustmage1337) builds a small jetpack-and-coins game to show the **server authority API** in practice. Flip one Workspace setting, then write the core game logic once in a ModuleScript that runs on **both** client and server inside `RunService:BindToSimulation()`. The client gets instant feedback and the server stays correct. Speed/fly hacks and fake coin pickups stop working because the server re-runs the same logic. Only **attributes and physics properties on predicted instances** roll back and resync. Plain Luau locals are not synced.

## Key steps

1. Select **Workspace → AuthorityMode = Server**. This auto-enables the prerequisites: streaming, next-gen replication, the Input Action System player scripts, deferred signals and fixed simulation.
2. Put the game in a shared ModuleScript with a `start()` function. Add two tiny loader scripts beside it: a server Script, and a copy with `RunContext = Client`. Each just requires the module and calls `start()`.
3. In `start()`, bind a simulate function with `RunService:BindToSimulation()`.
4. Inside it, loop over players and get each HumanoidRootPart. Use `RunService:GetPredictionStatus()` to skip characters you aren't predicting (other avatars aren't predicted by default; change that with `SetPredictionMode`).
5. Read each player's **InputAction** (the jump action under the Player). With server authority on, those replicate client→server so the server sees everyone's input.
6. Keep game state in **attributes on predicted instances**, e.g. `JetpackFuel` on the HumanoidRootPart. If jump is held, fuel > 0 and upward speed is under a cap, add upward velocity and drain fuel.
7. UI is client-only: a LocalScript on RenderStepped reads the fuel attribute into a TextLabel.
8. Coins: hook the character's touch callback in `start()` so it runs on both sides. On touching a part named `Coin` that isn't yet `IsPickedUp`, set the attribute and add fuel. A separate script plays the particle effect when `IsPickedUp` changes. `time()` is synchronized, so the logs show identical times on both sides.

## Code and settings

Original condensed version of the jetpack step (fuel lasts about 3 s at 100 units):

```lua
local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local Jetpack = {}

function Jetpack.start()
	RunService:BindToSimulation(function(dt)
		for _, player in Players:GetPlayers() do
			local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
			local jump = player:FindFirstChild("Jump", true) -- an InputAction under the Player
			if not (root and jump) then continue end
			local fuel = root:GetAttribute("JetpackFuel") or 100
			if jump:GetState() and fuel > 0 and root.AssemblyLinearVelocity.Y < 20 then
				root.AssemblyLinearVelocity += Vector3.new(0, 60 * dt, 0)
				root:SetAttribute("JetpackFuel", math.max(0, fuel - 33 * dt))
			end
		end
	end)
end

return Jetpack
```

## API check (Creator Docs, 2026-10-24)

- `Workspace.AuthorityMode` (`Enum.AuthorityMode.Server`) is current. Per the docs it auto-sets `NextGenerationReplication`, `PlayerScriptsUseInputActionSystem`, `SignalBehavior = Deferred`, `UseFixedSimulation` and `StreamingEnabled`.
- `RunService:BindToSimulation()`, `RunService:GetPredictionStatus()` (`Enum.PredictionStatus`) and `RunService:SetPredictionMode()` (`Enum.PredictionMode`) are current.
- `time()` is synchronized under server authority. The docs say to write attributes on predicted instances only from inside BindToSimulation functions.
- `InputAction:GetState()` is current.
- The exact "touch callback" API used for coins isn't named in the server-authority guide. Check the current docs before copying that part.

## Chapters

- [0:00](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=0s) Intro
- [0:24](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=24s) Enabling Server Authority
- [0:55](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=55s) Scripting the jetpack
- [4:34](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=274s) Scripting the coin

## Keyframes

![[robloxcreators--DJy_CfK2Vk-02_00032s_enabling-server-authority.jpg|360]]
[0:32](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=32s)

![[robloxcreators--DJy_CfK2Vk-03_00063s_scripting-the-jetpack.jpg|360]]
[1:03](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=63s)

![[robloxcreators--DJy_CfK2Vk-04_00282s_scripting-the-coin.jpg|360]]
[4:42](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=282s)

## Related

- Channel: [[@RobloxCreators Profile]]
- [[YouTube - RobloxCreators - How Server Authority works on Roblox]]
- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit
- Guide - RemoteEvent Security and Server Validation
- [[YouTube - RobloxCreators - How the Input Action System works on Roblox]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=0s) Intro**
>
> What's up, creators? I'm Jason, or Dustmage1337. And today, I'm going to show you how to get started making stuff using the new server authority API. To learn more about how it works under the hood, check out our how server authority works video, where we go deep into the technical details. Today, we're going to make something cool so you can learn how to use it. I'm going to make a little jetpack game in Studio. So, let's open up the city
>
> **[0:24](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=24s) Enabling Server Authority**
>
> templates. Step one, let's enable server authority. Click on workspace, scroll down until you find authority mode, and change it to server. When you enable server authority, we auto enable these other features like streaming and next gen replication, cuz we built the server authority tech on the latest and greatest features in the Roblox engine. With just that one toggle, everything in the game is now owned by the server. Character motion is fully secure, and speed and fly hacks are impossible, and physics interactions are much more fluid and responsive. All right, let's get
>
> **[0:55](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=55s) Scripting the jetpack**
>
> started scripting this jetpack. In server authority, your core game needs to run on both client and server. That's how you get the instant feedback on the client and the correctness from the server. Let's do this by making a module script that's loaded on both client and server. So, I make a module script, add the start function, and then I load it on the server with this little tiny loader script that just calls start on the parent module script. Then I just duplicate this and change it to run context client. So, now our start function is going to be called on both client and server. Now, with server authority, you have to use this new run service bind to simulation signal. This new signal is how the client is able to synchronize itself when it receives data from the server. So, we link this simulate method to run service bind to simulation. Now, inside bind to simulation, you can read from input actions that are under each player, interact with the physics world, and use attributes on predicted instances to read and write custom data.
>
> Attributes and physics properties are the only things that are rolled back when the client needs to correct the simulation to match the server. So, for the jetpack, I'm going to apply a force to the humanoid root part if the player's holding the jump input action and they have fuel stored in an attribute on their humanoid root part. So, I start by just getting the humanoid root part for all players. Now, you can use this get prediction status to see if you should not simulate this character. Now, by default in Roblox, the other player avatars are not predicted. So, you don't need to process their jetpack. You can change this by using run service set prediction mode. Okay, now we're just getting the input action that's under each player. Normally in Roblox, input actions are only the local player input. But with server authority on, input actions that are under a player node are replicated from the client to the server.
>
> This allows the server to process each player's inputs. Okay, now we have the humanoid root parts and the jump input action. So, we have everything we need to make our jetpack game. So, we're going to get the jetpack fuel out of an attribute on the humanoid root part. The humanoid root part is default predicted. So, it's a great place to store custom generic data. But you might want to store data on your own custom instances using attributes. So, if they're holding the jump button and they have fuel and they're not moving up too fast, I'm going to apply a velocity to the humanoid root part. Maybe about 6 7. Now, all I need to do is subtract the fuel. Uh maybe times 33 here. Oh, I don't need times one. All right, that should be good. Default to 100 fuel. You run out of jetpack fuel in about 3 seconds. Now, I just need to store the jetpack fuel on the humanoid. And I'm going to test it out.
>
> Oh, yep. I can float around holding space. I should run out of fuel. There we go. Cool. Feels great. All right, let's add a little gooey note so I can see my jetpack fuel. So, I set up a text box here with like rounded corners and a nice font. So, I'm just going to add a local script that uses render step to update the text label using that jetpack fuel that I stored on the local humanoid root parts. And perfect, the auto complete actually nailed it this time. Great. Cool. Fuel looks good. Takes down to zero, fall to the ground.
>
> **[4:34](https://www.youtube.com/watch?v=-DJy_CfK2Vk&t=274s) Scripting the coin**
>
> Sweet. Okay, let's add a coin that allows you to get more fuel. So, I'm going to copy paste the coin from the platformer template. All right, I need this script that plays a particle effect when the is picked up attribute changes. So, I just store what was picked up and check to see if that's different from the current is picked up attribute. And play a particle effect if it's been picked up. Cool. So, all I have to do is write is picked up to a coin and it'll play a particle effect and be marked that it's picked up. So, to do this, I'm going to use the touch callback on each player's humanoid root parts. And I'm going to reset this up in my module.start method, which will make sure that it's set up set up on both client and server. So, I'll link this module player added to the player added signal. Okay, now I just need the character and the humanoid root parts. Okay, now I can connect to the humanoid root part touch callback.
>
> And this will give me any part that the character has touched and it's going to run on both client and server. So, I'm just going to check to see if they're named coin and I'm going to consider that a coin. Okay, I'm going to print something out here with the time function so that we can see that everything's perfectly synced between client and server. Now, the time function is synchronized in server authority. And that's kind of the magic of the server authority API. So, we're going to see if this coin's already been picked up. And if it hasn't been picked up, we're going to write the is picked up attribute to true. And we'll give ourselves some jetpack fuel. And we can just use the jetpack fuel attribute on the humanoid root part to do that. Again, remember, only attributes on predicted instances are fully synchronized. Random, local Lua variables are not synced at all. Now, it's an exercise to the reader, but you can actually use meta tables in Lua to make this code look really clean.
>
> Okay, sweet. I collected the coin and I got my fuel. The touch callback has the exact same time in the logs. That's how we know everything's perfectly synced. Let's add a bunch more coins here and see what it's like. So, the client gets the instant feedback when you collect the coin, but the server actually processes it and gives you the real results. So, players can't hack the coins and give themselves more fuel. Sweet. Nice. Okay, I'm already imagining how cool I can make this game. All right, this game's coming together. I'm going to keep iterating on it. This is supposed to be just an overview of how you can use the server authority API to make stuff. If you guys like this tutorial and you want to see more, let us know what kind of tutorials you want to see in the comments. Keep building.
