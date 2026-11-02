> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Code Smells to Avoid"
tags: [source/youtube, lesson/video]
original_title: "Code Smells You WANT To Avoid.. | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=ud1ITriP5Rs
date: 2025-10-26
duration: "15:35"
duration_seconds: 935
video_id: "ud1ITriP5Rs"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "four concrete code smells with fixes: wait versus task.wait, misusing RunService events, leaking connections, and spamming remotes from a gun"
---

# Code Smells to Avoid

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=ud1ITriP5Rs) · 2025-10-26 · 15:35

![[stewiepfing-ud1ITriP5Rs-01.jpg|320]]

## Summary

Four habits that hurt clean, scalable code. (1) `wait()` is deprecated and throttled, so use `task.wait()`, which resumes on the next Heartbeat and is accurate. (2) RunService events (PreRender, PreSimulation, PostSimulation, Heartbeat) fire every frame, so keep heavy work out of them and don't poll per frame for something an event already tells you. (3) Disconnect connections you no longer need, such as per-character connections on death or leave, or they leak memory. (4) A gun that fires a remote per bullet with full data floods the network, so send the minimum and rate-limit on the server.

## Key steps

1. Replace `wait`, `spawn` and `delay` with `task.wait`, `task.spawn` and `task.delay`.
2. Use events (`Changed`, `GetPropertyChangedSignal`, `Touched`) instead of per-frame polling.
3. Store connections and `:Disconnect()` them in cleanup (Humanoid.Died, PlayerRemoving, or the object's Destroying). Use `:Once()` for one-shot listeners.
4. For weapons, send only the aim direction or target, validate fire rate on the server, and compute damage there.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `task.wait / task.spawn / task.delay`
- `RunService.PreRender / PreSimulation / PostSimulation / Heartbeat`
- `RBXScriptConnection:Disconnect`
- `RBXScriptSignal:Once`
- `Instance.Destroying`
- `Humanoid.Died`
- `RemoteEvent:FireServer`

## Gotchas

- Destroying an instance disconnects its own events, but connections from it to other long-lived objects (like a player's events) stay alive.
- `task.wait()` with no argument waits one frame. Calling it in a tight loop still runs every frame.
- Connections inside CharacterAdded add up on every respawn unless you clean them.

## Example (original Luau, not the creator's code)

```lua
-- Per-character connections that clean themselves up
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

Players.PlayerAdded:Connect(function(player)
	player.CharacterAdded:Connect(function(character)
		local humanoid = character:WaitForChild("Humanoid") :: Humanoid
		local connections: { RBXScriptConnection } = {}

		table.insert(connections, humanoid.HealthChanged:Connect(function(hp)
			character:SetAttribute("LowHealth", hp < 25)
		end))
		table.insert(connections, RunService.Heartbeat:Connect(function()
			-- keep per-frame work tiny
		end))

		local function cleanup()
			for _, c in connections do c:Disconnect() end
			table.clear(connections)
		end
		humanoid.Died:Once(cleanup)
		character.Destroying:Once(cleanup)
	end)
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=0s) Intro
- [0:32](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=32s) Which Wait Is Better?
- [3:24](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=204s) RunService Events
- [6:20](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=380s) Clean Up Events
- [11:08](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=668s) Simple Network Optimizing
- [15:19](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=919s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:40](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=40s)**

![[stewiepfing-ud1ITriP5Rs-01.jpg]]

**[3:32](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=212s)**

![[stewiepfing-ud1ITriP5Rs-02.jpg]]

**[6:28](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=388s)**

![[stewiepfing-ud1ITriP5Rs-03.jpg]]

**[11:16](https://www.youtube.com/watch?v=ud1ITriP5Rs&t=676s)**

![[stewiepfing-ud1ITriP5Rs-04.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Network Bandwidth and Lag]]
- [[YouTube - stewiepfing - Luau Patterns and Tricks - Variadics, Early Returns and Short Circuits]]
- [[YouTube - stewiepfing - More Luau Tricks - Directives, String Requires and Generalized Iteration]]

**Skill hubs:**

- Skill - Scripting (Luau)
- Skill - Performance
- Skill - Bug Fixing and Debugging

**In the vault:**

- Luau Deprecated wait spawn delay
- RunService Frame Events
- RBXScriptSignal Connections
- Script Memory Leaks
- Rate Limiting Remotes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Hello everyone and welcome back to another video. Today we are talking about something a little different but super important if you're trying to write clean and scalable code. Today we are talking about code smells and things to avoid when writing code. So if you are more of a beginner and you are doing some of these things, I'd recommend you do yourself a favor and fix it. But before we get into it, if you guys do enjoy or learn something from this video, please leave a like and subscribe. But let's get into the first thing. [Music]
>
> **[0:32] Which Wait Is Better?**
>
> `[0:32]` Okay, so the first thing I want to go over is using task.wait instead of wait. Now, why should we be using task.wait over wait in our script? So here we have the regular wait and then we have task.wait. Well, first of all, regular wait is deprecated, meaning that Roblox does not want us to use this anymore and it is deprecated because task.wait fits better with the Roblox task scheduler and also task.wait is more accurate. And we can test this by getting a new variable called total and that will be equal to zero. And then we're going to make a for loop for I equals 1,10 do. So this will run 10 times and we're going to get a T variable which will be equal to time and then we're going to use a regular wait for 1 second and say total is equal to total plus time minus T.
>
> `[1:33]` And then we can do the same exact thing down here. Well, first we should probably print our results. So print wait average. So we're going to get the average time for wait and this will be total divided by 10. And then down here we're going to set total back to zero and just replace this with task.wait and put the average print back down here. So task .wait just like that. So if we go ahead and play the game, look at our output and let this code run, you will see that we get the average for wait which is 0.96 and then eventually task.wait which will give us an average of 1.0037. And remember we put in 1 second for both of these. So which one is more accurate? Well, you guys can obviously task.wait is more accurate because wait
>
> `[2:35]` uh gave us over those 10 times over the loop gave us 0.96. And so if we were to find how much more precise task.wait is more than wait, we are going to find the error between both of these functions. So that would mean taking 1 minus 0.96, this whole number here, and also taking 1 minus this number. And so with those two numbers we divide them by each other and so that gives us the result that in this certain test, in this play test right now that I just got, that means task.wait is 8 and 1/2 times more precise than wait. So this shows why the modern task scheduler is so much more consistent for timing code and just overall better.
>
> **[3:24] RunService Events**
>
> `[3:24]` So another thing that could be a code smell in your guys' Roblox game is doing heavy work in RunService events or using RunService events even though you don't have to. So as we all know, RunService events run every frame. So RunService.Prerender, this event fires every frame before the frame is rendered. PreAnimation fi- fires every frame, but it's prior to the physics simulation. And so you guys get the point, all of these events run in certain points in the frame, but they do run every frame. So having expensive code running every frame is obviously going to bog down your performance and may lead to frame stutters. So some examples of code you shouldn't be running every frame is stuff like raycasting and also if you have a big folder in your workspace with a whole bunch of parts, hundreds of thousands of parts. And so if you were to get that every frame, so for example, workspace
>
> `[4:26]` uh find we're going to say find first child parts and you were to get all the children in that folder every frame, if you have a lot of parts in that folder, then that is very bad and leads to performance drops because of the amount of parts are being returned every frame. And I can also go on and on about creating and destroying parts every frame and running through tables to find information every frame, but you guys get the point, this is just a no-go. And also to branch off of that, running code that you don't have to run in RunService. So for example, when I was first starting out making a game, I always wanted to use a RunService to display stats on a screen. So for example, I have this text label here that would display the amount of money a player has. And so basically in here is I would have the label. So we're just going to get that. And so every frame I would
>
> `[5:27]` update the label's text to be the player's money amount. So for example, player.leaderstats.cash.value. First of all, this is already bad because we are getting the player's cash amount on the client which if you've watched any of my other videos, you do not want to trust the client with anything. You should have where you have your stats script on the server, whenever that value changes in an event, so you detect when the value changes, then you should fire an event to the client to then update the text label. And so that is my main point is updating the text label even though we do we don't want to or the value hasn't changed. So always use event-based logic when possible because it just makes more sense and is easier to maintain. [Music]
>
> **[6:20] Clean Up Events**
>
> `[6:21]` So the next thing I want to go over is cleaning up your event connections when you no longer need them. And if you don't clean up your event connections, then that can lead to memory leaks which I can make another video on if you guys want that. But for this example, let's say when the player's added to the game and then we are also going to check player.characteradded. So when the character is added to the game, we are going to say humanoid character wait for child humanoid and then say humanoid. died connect. Let me type check this real quick as humanoid. Just like this. And then print died. So if you guys can't tell what's going on here, when the player joins the game
>
> `[7:23]` and then we are checking when the character is added into the game, we are making a new died connection for the humanoid. And by the way, the old connection, if there was people in this game before you, that connection is never cleaned up either. So after responds, if your humanoid has died quite a few times and over and over again, then you have multiple of these connections per player. So when it does fire again, all of those connections fire that have been stacked up, not just the latest one. So eventually this leads to stacking memory usage if the player responds too many times. So how do we fix this? Well, we would have a variable called I'm just going to call it death connection that will be equal to nil. And then down here we are going to say if death connection, then death connection disconnect and then death connection is equal to
>
> `[8:25]` nil. And then we are also going to say death connection is equal to this event. So here is another example of a memory leak. And why it is a memory leak is because we are connecting a new function every time. So using the click detector when our mouse hovers over a certain part, then we make a this is still a memory leak as well, UserInputService.InputBegan, but it is much smaller. But we are listening for an input which is looks like it is the key code E. And so every time basically there's an input, then we are making a new connection like you can see here. And also holding, as I can see here, will never be set to false which turns this entire script into a while loop or it from a while loop to an infinite loop. So there's a couple ways you could go
>
> `[9:25]` about cleaning this up, but here I'm going to show you guys one of the ways we can do that. [Music] Okay guys, so here is the revised script. We have two new connection variables, a cleanup function here. And so, basically, when we have our mouse over the click detector, then we're going to check first if there's an input connection. If there is, we're going to disconnect it and then set the input connection down here. And also, one thing I forgot to do is put game processed event here for both of the connection. So, you would just say if game processed event, then return end.
>
> `[10:27]` But, moving on, we no longer have the while loop. We are checking if there's a render connection and discon- disconnecting it if there is. And then, also, we are setting it down here. And if holding is equal to false, then we're disconnecting the connection. And then, down here, I also added when the mouse leaves the click detector, we clean up everything in that function. And then, also, when we are no longer pressing the E key, once again, you would have game processed event here, then we are setting holding to false and then cleaning it up as well.
>
> **[11:08] Simple Network Optimizing**
>
> `[11:08]` So, the last thing I want to go over for this video is remote event spamming and using up the network bandwidth. So, for this example, I have a gun in my inventory in this game. And obviously, it works just like a normal gun. And every time we click, it shoots a bullet. And so, that means we are also firing the shoot remote event every time we click. Now, this script already isn't the most optimized because on the server, we are tweening the parts. So, you know, tweening on the server is never good. But, apart from that, we are firing a lot of remote events. So, for example, if I were to click really fast like this, that is a lot of remote events being fired for all of these bullets. And so, also with that, we are sending the mouse hit position. And so, that can also consume some
>
> `[12:08]` network bandwidth. So, what are some ways we can help this? There are more complex ways FPS games could solve this issue. But, one that you could easily do is replace your remote events with unreliable remote events. And so, as it says in the name, this remote event is unreliable, which means it always isn't going to make it across every time. So, it's just a type of communication that prioritizes the speed at which it sends over guaranteed delivery. So, using this makes them useful for sending high-frequency data that doesn't have to be received every single frame. So, if we are shooting a lot of bullets, then we can afford to not send one or two like that. And another thing I should add as well, unreliable remote events do not have the same amount of overhead as regular remote events do. So, basically, all you would have to do to replace it is by
>
> `[13:11]` making an unreliable remote event, calling it the same thing as your other remote event, and there you go. Head back into the game, everything works fine. It's just a little bit more optimized. And sometimes, the parts aren't going to make it, but that is okay if we are having a whole bunch of parts like this. [Music] And so, another way you could also fix this is just by having a fire rate variable. So, we can say, "Oh, my auto clicker is still going." So, we're going to say fire rate is equal to 0.3. And we're also going to have a table called last shot. So, this is a table. And then, in here, we're going to say local now is equal to time. And then, if last shot player and now minus last shot player is less than the fire rate, then we're going to return. And then, down here,
>
> `[14:12]` say last shot player is equal to now. Oh, whoops. Player is equal to now. So, basically, all this is saying is if we have a player in the last shot table, and also the time stamp for now minus the last time we took uh or fired the gun is smaller than the fire rate, then that means we are clicking too fast, and then we should stop the script. And we do that by saying return. And so, if we get past this if statement, then we say the player's last shot is equal to now or time. [Music] So, then, if you go into your game and start clicking, as you can see, I am spamming it, but it only sends every 0.3 seconds or the fire rate we had right
>
> `[15:13]` here. [Music]
>
> **[15:19] Outro**
>
> `[15:19]` And so, yeah, guys, this was today's video. If you guys did learn something from this video, or you guys enjoyed this video, please hit the like button and the subscribe button. I'll see you guys in the next video. Peace. [Music]
