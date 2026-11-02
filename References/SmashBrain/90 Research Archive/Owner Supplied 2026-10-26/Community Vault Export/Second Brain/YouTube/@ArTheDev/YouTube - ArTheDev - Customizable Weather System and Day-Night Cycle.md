> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Customizable Weather System and Day-Night Cycle"
tags: [source/youtube, lesson/video]
original_title: "How To Make A Customizable Weather System + Day Night Cycle Tutorial | Roblox Studio"
channel: "@ArTheDev"
platform: youtube
source: https://www.youtube.com/watch?v=CnZEnFVAFSw
date: 2026-04-03
duration: "17:18"
duration_seconds: 1038
video_id: "CnZEnFVAFSw"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "data-driven weather: a WeatherData module per type (cloud cover and density, atmosphere, lighting, effects), weighted random weather rolls with durations, a ClockTime day-night loop, and client effects synced on join"
---

# Customizable Weather System and Day-Night Cycle

From [[@ArTheDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=CnZEnFVAFSw) · 2026-04-03 · 17:18

![[ArTheDev-CnZEnFVAFSw-01.jpg|320]]

## Summary

A modular weather and day-night system where each weather type is a table of values, so adding a sandstorm means copying an entry. WeatherData holds per-type terrain Clouds settings (Cover, Density), Atmosphere and Lighting values, durations and which effects to show. The server WeatherHandler keeps the current weather and time left, advances Lighting.ClockTime by 24 divided by the day length each interval, and when a weather ends rolls the next one from a chance table (for example sunny 40, rain 20, others 10) by checking a random roll against cumulative thresholds. It tweens Lighting, Atmosphere and Clouds, and fires clients to start local effects like rain or snow from a workspace effects folder. An OnJoin remote gives late joiners the current weather. Terrain needs a Clouds object for the cover values to do anything.

## Key steps

1. WeatherData module: `Sunny = { Cover = 0.3, Density = 0.2, Haze = 0, Brightness = 3, Duration = 120, Effect = nil }`, `Rain = {...}` and so on.
2. Add a Clouds object to Terrain and an Atmosphere to Lighting.
3. Server loop: every interval, `Lighting.ClockTime = (ClockTime + 24 / dayLength * interval) % 24`.
4. When the current weather's time runs out, roll the next type from weighted chances, tween Clouds, Atmosphere and Lighting to its values, and FireAllClients the type.
5. Client: enable the matching effect (rain or snow emitters following the camera) and add sound per weather if wanted.
6. OnJoin: a newly joined client asks for, or is sent, the current weather and time left.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Lighting.ClockTime`
- `Atmosphere.Density / Haze / Color`
- `Clouds.Cover / Density`
- `Terrain`
- `TweenService:Create`
- `RemoteEvent:FireAllClients / FireClient`
- `Players.PlayerAdded`
- `math.random`

## Gotchas

- Clouds settings do nothing without a Clouds instance under Terrain.
- Iterate chances in a fixed array order. `pairs` over a dictionary has no guaranteed order, so cumulative thresholds become inconsistent.
- Run particle weather on the client around the camera, not as huge server emitters.
- Late joiners miss the last FireAllClients, so always sync state on join.

## Example (original Luau, not the creator's code)

```lua
-- Server: weighted weather picker + day/night clock
local Lighting = game:GetService("Lighting")
local CHANCES = { { "Sunny", 40 }, { "Cloudy", 20 }, { "Rain", 20 }, { "Fog", 10 }, { "Snow", 10 } }
local DAY_LENGTH, STEP = 600, 1 -- seconds per in-game day, update interval

local function pickWeather(): string
	local total = 0
	for _, entry in CHANCES do total += entry[2] end
	local roll = math.random() * total
	for _, entry in CHANCES do
		roll -= entry[2]
		if roll <= 0 then return entry[1] end
	end
	return CHANCES[1][1]
end

task.spawn(function()
	while true do
		Lighting.ClockTime = (Lighting.ClockTime + 24 / DAY_LENGTH * STEP) % 24
		task.wait(STEP)
	end
end)

local current, timeLeft = pickWeather(), 120
task.spawn(function()
	while true do
		task.wait(1)
		timeLeft -= 1
		if timeLeft <= 0 then
			current, timeLeft = pickWeather(), 120
			-- apply WeatherData[current] with tweens, then notify clients
		end
	end
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=0s) Intro
- [0:25](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=25s) Showcase
- [0:38](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=38s) Like,Sub,Membership
- [0:51](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=51s) Explorer
- [2:29](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=149s) Scripting
- [5:14](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=314s) Membership
- [5:38](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=338s) Scripting
- [17:14](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=1034s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:28](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=28s)**

![[ArTheDev-CnZEnFVAFSw-01.jpg]]

**[0:41](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=41s)**

![[ArTheDev-CnZEnFVAFSw-02.jpg]]

**[0:59](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=59s)**

![[ArTheDev-CnZEnFVAFSw-03.jpg]]

**[5:21](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=321s)**

![[ArTheDev-CnZEnFVAFSw-04.jpg]]

**[5:46](https://www.youtube.com/watch?v=CnZEnFVAFSw&t=346s)**

![[ArTheDev-CnZEnFVAFSw-05.jpg]]

## Related

- Profile: [[@ArTheDev Profile]]
- [[YouTube - ArTheDev - Handling VFX - Organization, Emitting, Client-Side and Lag]]
- [[YouTube - ArTheDev - Modular Inventory System with DataStore and GUI]]
- [[YouTube - ArTheDev - Global Chat Announcements with TextChatService and MessagingService]]

**Skill hubs:**

- Skill - Procedural Generation and Terrain
- Skill - Scripting (Luau)
- Skill - VFX and Particles

**In the vault:**

- Lighting Clock
- Atmosphere Object
- Dynamic Clouds
- Art - Lighting and Post-Processing
- Extras - Lighting Atmosphere

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you want a weather system in your game that actually looks good and is easy to control, this is probably the simplest way to build one in Roblox Studio. I'll show you how to set up a modular system where each weather type can have its own lighting, atmosphere, and effects. So, instead of rebuilding everything every time, you can just tweak values and add new weather easily. And also one setup choice later on that makes adding and modifying new weather types way easier.
>
> **[0:25] Showcase**
>
> `[0:26]` Here is what the end product looks like. And of course, you can change how often the weather changes. It's only this fast so you can see the effects and the functionality.
>
> **[0:38] Like,Sub,Membership**
>
> `[0:38]` If you enjoyed the video, leave a like and subscribe. And also leave a comment for things you'd like to see me make in the future. I'll also explain the benefits of channel membership later in the video if you're interested in getting extra help with scripting. So,
>
> **[0:51] Explorer**
>
> `[0:52]` yeah. Let me begin now. First things first, we want to go through everything that you'll need inside of the explorer. Inside of the start player start the player scripts, you want a local script called client effects. Inside of server script service, you want a server script called initializer. And you want a module script called weather handler. In replicated storage, you want another module script called weather data. And then two folders for assets and remotes. Inside of these, you want two remotes in the remote folder called on join and weather. And inside of assets, you can add a folder for audio. I will show you how to add audio later on. I haven't actually added it into the script, but I'll have a section to show you how to add it. Inside of the workspace, you want to say folder called weather effects. And this is how you're going to do the environmental effects for like rain and for snow or whatever else you decide to add, maybe like sand. So, these are just two parts with a bunch of particle emitters inside of them. I took these from the toolbox. Well, the particles at least. And here, you just want to have a part
>
> `[1:53]` above your map and then put the effects in it. There are multiple methods to actually make particle effects and uh environmental effects follow you. For example, it can follow you and that's mainly used if you've got like a really big map. For example, in Deepwoken, you would probably use something like that, but this is fine. It's not too bad on performance because you're going to do the effects client side anyway. So, you can just find these in the toolbox and whoa, we can make them yourself if you want to. I'm not going to go through that exactly. It's just particle emitters with an effect and then you make them go down. So, yeah. Now, let's actually get to the scripting.
>
> **[2:29] Scripting**
>
> `[2:30]` The first thing is this module script which inside of here, you're going to have all the different weather types you can have. And you're going to make each one have different values or different things. So, you can change all of these to whatever you want. And with this, we're going to be able to easily change how the environment looks without any extra code really. So, if you want partially cloudy, you change the cover to one. And this is for the durations of the things to the left. And also for the cover and stuff, that's for the terrain. So, make sure you also add cloud inside of your terrain. So, you can add as many as you want here and as I said before, if you want something like sand, then you just copy this. We saw it actually fill up thunderstorm. Roblox decided to, yeah. So, yeah. If you want like sand storm or something, then you'd fill this in. And you would just change the durations and the density and the cover and stuff. And then you'd also have a a new effect in here that you'd want to add if it's a sandstorm, for example. Now, one thing I want to add here, if you're going to make audio as well,
>
> `[3:31]` you want to add a new one. So, you want to add has sound false. And then you also want to add uh say where the sound is. So, for example, that's for rain. So, I'll go down to rain. I'll make the rain one. I'd add has sound. You want to add has sound to all of these if you're going to do audio. So, add has sound to all of them. And only the ones that actually have sound, you obviously want to add that to. I mean, you want to change this to to only ones that have sound. So, for rain, we'll change this to true because now it has sound. And then you do another one which is exactly like that. Sound is equal to replicated storage dot sounds dot rain. That's not right. Sounds dot audio dot rain. There we go. Now, you just want to add new audios for all the other ones that you want to actually have audio. And yeah, that's basically all that you want inside of here. And now we can move on to the next script which is the server script.
>
> `[4:32]` This one was mainly just for testing. So, you don't actually need to have this game dot players dot player added thing. However, if you want to have something happen if the player is added or you want something else to happen, you'd usually have inside of here. The main important thing in the script is just we're going to initialize the module script. Because if you don't initialize a module script, then it will never run. And also, do this once just at the top here because this is going to to randomize a seed every single time a new server starts up. So, it's not always going to be the same type of weather on start. And that's important because I'll show you how the weather is actually done.
>
> **[5:14] Membership**
>
> `[5:14]` If you're trying to learn scripting faster and want a bit more guidance, the channel membership might be perfect for you. There are three tiers depending on how much support you want. The first tier is a cheaper option for people who just want some casual support. You can ask scripting questions and get help if you're stuck. Second tier is focused on tutorials on [music] this channel. You get extra code and additional help with the systems that I show in my videos. And the third tier gives you the full scripts from my tutorials along with extra tips and explanations that don't always make it into the videos.
>
> **[5:38] Scripting**
>
> `[5:39]` Now, for the main bulk of the server side, it will be this one, the weather handler module script. I'll go through all of these. At the top, we've got replicated storage as usual. Lighting, yeah, makes sense. Then we've got the two remotes which we added inside of replicated storage remotes for on join and for the weather. And you'll see why this on join remote is important when I get to the effects side of things. Now, weather data is the module that we made here. So, we want to require this. And we're going to store it inside of this variable. So, now whenever I call weather data, it's going to be equal to this entire table. So, I'll know all of the information for all the different different weather effects and I can just change them very easily by referencing them like the cover and stuff like that. A variable for the current weather. The variable for the current weather time left. This is also important. And here is for the day-night cycle. So, the day length is I believe this is in
>
> `[6:39]` seconds. And the time interval is in seconds as well. The day increment is 24 divided by the day length. So, 24 24 hours divided by this. And here we have the table for the chances of different weather effects. So, each different type of weather has a chance to happen after the previous one has ended. So, for example, sunny has a 40% chance of happening. Cloudy has a 10% chance. Uh the partially cloudy and cloudy, they both have a 10% chance. Rain has a 20% chance. Foggy has 10. Snow has 10. So, this means it will be somewhat randomized for which effect is going to happen whenever the previous one has finished. This module was just to test as I mentioned before, when a player joins. So, you can ignore this one. And you may notice that this one's functional module dot test. And these other ones are not module functions. The reason we put this in a module is because it will be helpful if you decide
>
> `[7:42]` in the future to add something that you'd need to use outside of the script. But for this scenario, we don't really have to since it's only the weather system. Then we've got this function here to generate the actual random weather. So, we're going to do local roll is equal to math dot random. And this is how we get the random uh uh weather type that will happen. So, then we do a loop. Uh we loop inside of the ordered weather and we do uh the weather type comma threshold is equal to data one, data two. So, that means weather type is going to be equal to sunny or partially cloudy or whichever one we are on. And data two is going to be equal to the chance of it or the number of it. And it's important because then we're going to do the check to see if what we rolled here in the math dot random is less than or equal to the threshold. If the threshold is bigger, so threshold is higher up, then that's the weather type that we rolled. And we're returning the weather type and
>
> `[8:42]` the roll. Now, I do have a second function here which is just the same as this one pretty much. Uh I did have something else in here, but I decided to remove it because it wasn't needed. So, if you decide to add anything else inside of here, that's up to you. Or you can just kind of completely remove this and just use this one. But then you'd have to edit out inside of this next function. I'll explain. So, this is to actually change the type, the function to change the type of weather that will happen. And we just store the new weather inside of a variable and it's going to be equal to the get new weather which is the result of this. So, whatever math dot random decided to pick. Then we loop inside of the weather data which is our module. And we do if the index is equal to equal to the new weather which means if the this one here, the index would be this. If this one is equal to Let me go back. If the index is equal to the new weather
>
> `[9:43]` that we rolled, then that's just a print. You can ignore that. The current weather time left will be equal to the V, the weather duration. What that means is let's say I rolled on cloudy, it would be cloudy and the V, the weather duration, would be this. So, it would be equal to three, meaning current weather time left would be equal to three. The current weather then becomes the new weather. We can We have printed That's just a check. And then we're going to fire to all the clients. This is for the effects. And I will show you that in just a moment. Now, this is a constant loop. And we do task.wait, so if you decide to add anything else after it, it won't interfere with it because it is a loop, so it would stop everything that happens after it. Now, we're going to constantly loop every second, which is the time interval up here. Every second, and make sure you keep the time interval at 1 second because otherwise the current weather
>
> `[10:43]` time left will be going down by one, but the time isn't going down by one, so it's not going to match. But yeah, basically when the weather time reaches zero, then it will change the type. It will just fire this function, and then the new weather type will have happened. And also we do some lighting stuff here to change the clock time. Which is how the day and night cycle actually works. Yeah, this is just the math to handle the the day and night cycle. But yeah, now back to this. So, basically what we are going to do for the effects is when the weather type changes, we're going to fire to the clients, and it's fire all clients, so it fires to everyone. And we send through the weather that was chosen. I'll use rain as as an example. So, we're going to fire through rain, and then the current weather time left, which for rain is three. But that's the same for all of them right now. You can change it yourself, of course. And then we go inside of here, the client script uh the local script inside of
>
> `[11:43]` StarterPlayerScripts. I'll go through this. So, of course at the top we want to have the services, so ReplicatedStorage, TweenService, and Lighting. Then we have weather effects and clouds. Clouds, as I mentioned before, we added inside of the terrain. And weather effects are well, the folder with the weather effects, the rain and the snow. Then the two remotes. And then the weather data again. Of course we need this. And then we've got the main function, which is local function weather effect. Uh and this is going to handle bas- basically everything for the effects side of things. In here we send the we want the new weather and the remaining time, which we're going to receive from the server. That's why we send that through. What we do is we loop through the weather data, as we did in the server script. And we do if the index is equal to the new weather, that's the exact same thing as before. So, if the index, cloudy, rain, foggy, so on, is equal to the new
>
> `[12:43]` weather, then first thing we check if it has sound. If V.do has sound, then so basically it means if it's rain because this one has has sound true. If it has sound, then it'll play the V.do sound block, which is this. Uh block. There we go. Play. So, this is the location of the sound. It will play that. So, that's it's very simple for the sound. Then we've got the twins. Now for the twins, they're also relatively simple. They're just copy pastes for each other. Uh how tween works is you TweenService colon create, then brackets, and you do the thing that you want to tween, so for this one it's the clouds. Uh the other one is the lighting, and and so on. Uh then we do comma TweenInfo.new, then the duration of the tween. If it stop moving me. Then you do another comma. Then you do curly brackets, and this is
>
> `[13:44]` the thing that you actually want to tween, so the cover itself. Which means inside of the terrain, I go to clouds, and then down in the properties we've got the cover. So, that's the thing That's the thing that we're going to be tweening. And we're tweening the current value that it's on to the value inside of V.do cover. So, rain as an as an example again, it'll be tweening the current cover value inside of the properties there to one because that's what rain has it set to. And then play. And you can see the rest are all the same, but we're just tweening different things. So, you can just read through this and see what we're actually changing. Now, we get to the effects part. So, if it's snow or rain, then uh or you can add whichever other ones you have for effects. Uh we're going to do another loop. So, we're going to loop through the workspace weather effect I. And this basically means we're going to be looping through either rain or snow depending on whichever one we currently have. Uh GetChildren, which basically just means get all of the particles inside of it. And make sure you don't
>
> `[14:46]` have any attachments uh and the particles are inside the attachments because this is only GetChildren, it's not GetDescendants. We check if it's a particle emitter, or if it's not a particle emitter, and if it's not, then we return end. But if it is a particle emitter, then we turn it on. V.V.do enabled, which just means particle emitter enabled. Then we do a task.delay, remaining time. And it's important you do remaining time. I'll get to that. And then same thing as before, you do a loop and you set it to false. So, it turns off. Now, to get to the point where we have remaining time and this other stuff, the reason why we have remaining time is because if someone joins late, so say there's already rain happening, and someone joins after, because the rain's not happening on the server, you need to fire to the client to tell the player that the rain is actually happening because all of the rain is only happening on the player's clients. None of it is happening on the server. So, you can save on, you know, performance and stuff.
>
> `[15:47]` So, when the player joins, you want to fire to the client from the join remote, as you can see here. Which is why I had that test before inside of here to fire this when the player joins. So, you do want to have something like this where you don't want the while true do at all. You just want when the player joins, you want to fire this, okay? So, remove all of this and only keep the weather handler. do test. That's what mine's called, but you don't have to You don't have to call it that. So, you just what we're basically firing is uh Let me find it. There we go. It's this one. So, what we're doing is fire client, player, current weather, current weather time. When the player joins, you want to just do this once because you only need to do it once uh to find out what the current weather type is. But yeah. To the final two things that we've got inside of the client script, it's just
>
> `[16:48]` the remotes receiving. So, for the weather remote, for the normal one, and then for the join remote in case you joined after the there's already a weather effect happening. So, it's just weather remote on client event connect function, the new weather and the remaining time, same as the other one, and we just fire this function with the information that we received from the server. Same thing for the other one. Complete same thing.
>
> **[17:14] Outro**
>
> `[17:15]` And yeah, that is pretty much everything.
