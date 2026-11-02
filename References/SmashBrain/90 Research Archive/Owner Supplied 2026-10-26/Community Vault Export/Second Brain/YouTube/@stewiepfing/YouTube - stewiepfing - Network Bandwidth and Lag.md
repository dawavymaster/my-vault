> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Network Bandwidth and Lag"
tags: [source/youtube, lesson/video]
original_title: "It’s Not Just YOU That’s Lagging… | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=3L2a9mrOyFk
date: 2025-12-07
duration: "16:55"
duration_seconds: 1015
video_id: "3L2a9mrOyFk"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "shows how to read Sent and Recv bandwidth, then fixes four bad patterns: client remote spam, server-side rate limiting, oversized payloads and resending unchanged data, plus Packet Profiler and Suphi's Packet module"
---

# Network Bandwidth and Lag

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=3L2a9mrOyFk) · 2025-12-07 · 16:55

![[stewiepfing-3L2a9mrOyFk-01.jpg|320]]

## Summary

Network bandwidth is the data per second between server and clients, and too much of it makes everyone lag. He shows how to read Sent and Recv (KB/s) in the performance stats overlay, then four fixes. (1) Clients firing a remote every frame: throttle on the client and, more importantly, (2) enforce a cooldown per player on the server, because exploiters can spam anyway. (3) Don't send big tables or data the server already knows (position, owner). (4) Only send values when they change, not in a `while true` loop. He also shows the Packet Profiler plugin and Suphi Kaner's Packet module for typed, compact remotes.

## Key steps

1. Turn on performance stats (in game settings or Studio's View menu) and watch Sent and Recv while you play.
2. Server: keep a `lastFire[player]` timestamp and ignore events that arrive faster than your send rate.
3. Send minimal arguments, such as an id or enum instead of a full table, and let the server look up the rest.
4. Replicate state on change, for example with attributes or a changed-value check before `FireClient`.
5. Use UnreliableRemoteEvent for high-frequency cosmetic updates where dropping one is fine.
6. Profile packet sizes with Packet Profiler or try a packet library.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `RemoteEvent:FireServer / FireClient`
- `RemoteEvent.OnServerEvent`
- `UnreliableRemoteEvent`
- `Instance:SetAttribute`
- `os.clock`
- `Players.PlayerRemoving`
- `Stats (performance stats overlay)`

## Gotchas

- Client-side throttles are for honest clients only. The server cooldown is the real protection.
- Clear per-player tables on PlayerRemoving or they leak memory.
- Sending Instances over remotes sends a reference, but the receiver may not have that instance replicated yet.
- Values set by the server on replicated instances already replicate. Don't also fire a remote for them.

## Example (original Luau, not the creator's code)

```lua
-- Server: per-player rate limit + send currency only when it changes
local Players = game:GetService("Players")
local remotes = game.ReplicatedStorage:WaitForChild("Remotes")
local clickRemote = remotes:WaitForChild("Click") :: RemoteEvent
local coinsRemote = remotes:WaitForChild("Coins") :: RemoteEvent

local SEND_RATE = 0.15 -- seconds between accepted clicks
local lastFire: { [Player]: number } = {}
local lastSentCoins: { [Player]: number } = {}

local function pushCoins(player: Player, coins: number)
	if lastSentCoins[player] == coins then return end -- unchanged: send nothing
	lastSentCoins[player] = coins
	coinsRemote:FireClient(player, coins)
end

clickRemote.OnServerEvent:Connect(function(player)
	local now = os.clock()
	if now - (lastFire[player] or 0) < SEND_RATE then return end
	lastFire[player] = now
	local coins = (player:GetAttribute("Coins") or 0) + 1
	player:SetAttribute("Coins", coins)
	pushCoins(player, coins)
end)

Players.PlayerRemoving:Connect(function(p) lastFire[p] = nil; lastSentCoins[p] = nil end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=0s) Intro
- [0:17](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=17s) Network Bandwidth Explained
- [2:05](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=125s) Sent & Recv
- [3:53](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=233s) RemoteEvent Spamming (Client)
- [6:55](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=415s) RemoteEvent Spamming (Server ✅)
- [10:37](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=637s) Big Tables & Unnecessary Info
- [12:07](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=727s) Packet Profiler
- [12:52](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=772s) Sending Unchanged Data
- [15:48](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=948s) Suphi Kaner's Packet Module
- [16:39](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=999s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:25](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=25s)**

![[stewiepfing-3L2a9mrOyFk-01.jpg]]

**[4:01](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=241s)**

![[stewiepfing-3L2a9mrOyFk-02.jpg]]

**[10:45](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=645s)**

![[stewiepfing-3L2a9mrOyFk-03.jpg]]

**[12:15](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=735s)**

![[stewiepfing-3L2a9mrOyFk-04.jpg]]

**[15:56](https://www.youtube.com/watch?v=3L2a9mrOyFk&t=956s)**

![[stewiepfing-3L2a9mrOyFk-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Buffers and Serialization for Networking]]
- [[YouTube - stewiepfing - Code Smells to Avoid]]
- [[YouTube - stewiepfing - Underrated Studio Plugins]]

**Skill hubs:**

- Skill - Networking and Client-Server
- Skill - Performance
- Skill - Security and Anti-Exploit

**In the vault:**

- Network Bandwidth Budgets
- Rate Limiting Remotes
- RemoteEvents
- UnreliableRemoteEvent
- Remote Payload Rules
- Guide - RemoteEvent Security and Server Validation

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Network bandwidth is one of those things most devs don't think about until it's quietly destroying their game behind the scenes. Today, I'm going to show you why it matters, how it can get out of control, and how to keep your game from suffering because of high network bandwidth.
>
> **[0:17] Network Bandwidth Explained**
>
> `[0:18]` First things first, network bandwidth is the amount of data being sent between the server and clients per second. And you can think of it like a highway where the more data you send, the more cars are on that highway and traffic builds up. If too many cars pile up, then everything is slowed down. And so we measure network bandwidth in kilobytes per second as we can see in the performance stats tab, which I will get into in a little bit. But the key thing here is the lower the network bandwidth the better because you want to minimize the data being replicated. But why is high bandwidth bad? When bandwidth gets too high, several problems show up like lag spikes where packets take longer to reach players. There is also server stress. The Roblox servers have bandwidth limits, and if you hit them, packets start [music] being throttled or dropped, potentially leading to data loss. There's also
>
> `[1:18]` delayed actions, for [music] an example, a mining simulator. Mining abilities and animations are delayed and also bad internet. The people with the weaker connections are the ones suffering the most from this. So, we know what high bandwidth can lead to, but what causes high bandwidth? [music] Well, there are several things that can cause high bandwidth, and those include spamming remote events, sending large tables or unnecessary data, high frequency actions. Bad replication design can also have a huge effect on your bandwidth. And also, just having a lot of players in your game can lead to higher bandwidth because players equals more actions, which equals more packets.
>
> **[2:05] Sent & Recv**
>
> `[2:06]` Now, before I get into some bad code examples, let's see how we can actually look at the network bandwidth in our games. And so one of the ways we can do this is by going into our settings and [music] by turning on performance stats. Uh you can also do this in studio by going to [music] view and going over to network. But for now we are going to be looking at performance [music] stats. Now we have all these stats up here like ping and memory. But the thing we are looking for here is sent and received. sent is how much data your client is sending to the server each second and received is how much data your client is receiving [music] from the server each second. So these numbers tell us how heavy our networking code is. So if sent is high then that means our client is constantly firing events or sending data to the server. And if received is high then it
>
> `[3:07]` means the server or other players are pushing a lot of data back to us. Now what are some normal values? Well, if we look at scent, obviously right now we are getting very low numbers just because this is a blank base plate game and so we have no other networking code in this project. So it's very low. But Roblox for both of these has a target of 50 kilobytes, which I think is still kind of high. I think that your target should be at least 25 and under because I don't know, maybe 50. I just feel like it's a little bit high. So, I would try to aim for 25 and under. But that's just my opinion. Roblox says the target for both of these is 50 kilobytes.
>
> **[3:53] RemoteEvent Spamming (Client)**
>
> `[3:53]` So, now I'm going to show you guys some bad code examples and also how to fix them. And so these are just some vague examples that can fit into a lot of different examples and scenarios. [music] So here we go. The first one is as I said earlier remote event spamming. So say we had a remote event in replicated storage and [music] on the client here we were to have the run service and also get the remote. So game.replicated storage remote event. And so, as you can tell already, we can spam this. Exploiters can spam this by saying run service.preder connect function and then just saying remote fire server and then send in whatever amount of data. They could send in a huge table here to also make it a lot slower and maybe even crash the game. And so, this is remote event spamming because if you guys didn't know, run service events fire every frame. So
>
> `[4:54]` pre-render fires every frame and so that means that it fires a lot of times and so if you also add a lot of data in here then it would slow it down a lot. So how could you fix this? Well, one option is to add [music] throttling to this. So how we can do that is have a last send variable and then also have a send rate variable which will be 0.1. And so this will send 10 [music] every second instead of a lot more or 60 if you were on 60 fps. So then in [music] the event we are going to get delta time from this as well. So we get delta time and so we're going to add delta time to last send. So last send plus equals delta time. And then we're going to come down here and say if the last send is greater than or equal to the [music] send rate then
>
> `[5:55]` last send will be equal to zero and we would also fire the remote here. So basically what's going on here is as I said earlier pre-render fires every frame before rendering and then we get the delta time here which is the time since the last frame. It's a very small number and we add delta time to last send each frame. And so down here we are then checking when enough [music] time has passed which is 0.1 seconds. And once enough time has passed, then we reset last sent to zero and then fire the remote event. Now, this works for client, but it's a better idea to have it on the server because anything [music] on the client can be manipulated by exploiters. And more likely than not, you're probably going to be dealing with some type of exploiter in your game, and it's [music] best to have it on the server. So how we
>
> **[6:55] RemoteEvent Spamming (Server ✅)**
>
> `[6:56]` can do this is we're going to insert a script in server script service and so we are going to get the remote event again like we did before. So game.replicated storage remote [music] event. We are then going to get the cooldown time or as we said in here send rate. So we're just going to have a cool down time variable which will be 0.1. And then we also need a table for the player cooldowns. Just like that. And [music] then when the remote event is fired, we're going to pick it up on the server. And then get the player. And then we are going to get now, which will be OS. And then also get a last variable, which will be player cooldowns. And then get the player. And then the next thing we're going to do is if last and now
>
> `[7:56]` minus last is less than the cooldown time then we are going to we're going to say warn and say exceeded remote rate limit and then we're going to return to stop the script. [music] So then it won't run. And then down here as AI has here we are going to set the player's cooldown equal to now. And then down here you just have your server logic. And so for this case I am just going to print to demonstrate what we are doing. So I'm just going to print and say a. And it would also be a good idea for when the player leaves the game to also clean up their index [music] in the table. Just like that. So now let's actually talk more about what we are doing in the script. So now
>
> `[8:59]` is a timestamp representing the exact current time in seconds. And then last is the last recorded time [music] that this certain player has fired the remote event if any. And so we are using OS.c clock for this because it's high precision. It only moves forward and it isn't affected by any system clock changes and it's just very nice for rate limiting. So then when we come down here, we are checking if the player has fired the remote event before. So if last and then [music] so if there's last so the player has fired the remote event then we're going to check whether uh or not enough [music] time has passed and so meaning if the time since the last call is less than 0.1 then the player is firing it too fast or spamming [music] it. And then if we make it past that we come down here and update the player's last fire timestamp to the current time. And so this sets the cooldown starting now. [music] And so since we have our
>
> `[10:01]` cooldown time to 0.1, if we go back in our local script and change the send rate to uh 0.05, so it's going to be running faster than what we have in here, then we should have some warnings in our output when we play the game. So check our output. And as you can see, it prints A, but it also prints exceeded remote rate limit. So that's how we know [music] that it's not allowing it to be spammed like so. So if I reset [music] this again and as we can see it's working like we want it to.
>
> **[10:37] Big Tables & Unnecessary Info**
>
> `[10:37]` So the next tip I have for you guys is don't send too big of tables across the network and also don't send unnecessary information. So [music] for example, if we were firing a remote to the server like so and we had a table here and this table held a whole bunch of data about like a position which will be I don't know let's say characterhumoidar.position and then we had health is equal to humanoid.health health and then we had max health and then there was also an animation state is running. And so you just have all this information like giving me a whole bunch of examples here of all this information. And [music] we probably don't need to send all of this. And also if we were to send all of this, that would be a huge pain
>
> `[11:39]` and [music] constraint on the network. So only send the information that is absolutely necessary across the network. [music] So if we were to do this again, fire server have a table here, we would only send the position and let's say we needed the humanoid root parts health. So humanoid health.
>
> **[12:07] Packet Profiler**
>
> `[12:07]` And so another cool thing about this is there is actually a plugin that allows you to see the packets that you are sending and that are going across the network. So it is here packet profiler and so with this plugin you can actually see the amount of bytes it is taking up to send over the network and as you can see here there's a whole bunch of stuff to it but it allows you to look more into your data and look at how much data is being sent over the network. It is a very cool tool [music] and I highly recommend it. But yeah, go ahead and check it out. I'll have a link for it in the description if you guys do want to go check it out. But it's a very [music] cool tool that I do use very often for networking.
>
> **[12:52] Sending Unchanged Data**
>
> `[12:53]` So now let's talk about sending data over the network even though it hasn't changed. [music] So for example, if we have a server script in here and we had a while true d loop that constantly sent data to the client and this data is [music] the player's currency. So we're going to get the same remote game storage remote event. We were to fire to the client to a certain player and we would have a table of their data. So, uh, the player's coin [music] amount, for example, and we could also send in their level XP, uh, stuff like that. If we were to send this every.1 seconds, that is not very efficient because what if the player is just standing there doing nothing, then their data isn't changing and we don't need [music] to send it. Now, usually you would have a leader stats
>
> `[13:54]` script that makes the leader stats folder and also makes the integer values inside of that folder. So, for example, it would look a little something like this where when the player joins the game, it would make the leader stats folder and also add some integer values inside of that folder for coins, level, XP, or anything that you want to add in your game. And so down here we are constantly sending that data through the remote event. Now since these are integer values, integer values have an event called changed. So we can say coins.changed and connect that to a function. So this only runs when the coins amount [music] has changed. Same thing for level and XP. if we wanted to do that [music] as well. So you can kind of see where this is going where we are only going to send the data if it has changed. Now we are
>
> `[14:56]` going to have a function for this. So we're going to have a function and call it uh stat changed. And [music] so then we would have to fire the remote to [music] the client with that certain player and again with the data. And so we could send it like so. And down here whenever one of the values has changed. So coins.changed connect onstat changed or stat changed. I almost forgot what I called it. And we could do the same for level and XP just like that. So when one of these values have changed for any one of these then it will fire the function just like so.
>
> **[15:48] Suphi Kaner's Packet Module**
>
> `[15:48]` So guys, one more thing before I end the video I wanted to cover [music] is a module that can help you with your networking and how it is structured and that is Supaner's [music] packet module. And so this module allows you to use remote events, unreliable remote events and remote functions with features that include batching, serializing, DDoS protection and more. So, if you are very concerned about your network bandwidth, then you can go and check out his video on the module and all the documentation. This module is something that I use in my games because it has helped me keep some [music] network bandwidth lower than it needed to be. So, it's helped in that. And so, it just has a lot of features that you will find beneficial to your games.
>
> **[16:39] Outro**
>
> `[16:39]` And so, yeah, guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and the subscribe button. I will see you guys in the next video. Peace.
