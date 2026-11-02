> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Handling VFX - Organization, Emitting, Client-Side and Lag"
tags: [source/youtube, lesson/video, art-assets]
original_title: "The RIGHT Way to Handle VFX in Roblox"
channel: "@ArTheDev"
platform: youtube
source: https://www.youtube.com/watch?v=HjDD_0cDfPg
date: 2026-09-30
duration: "32:11"
duration_seconds: 1931
video_id: "HjDD_0cDfPg"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "concrete VFX pipeline: one attachment per effect part, EmitCount, EmitDelay and EmitDuration attributes, a reusable emit-all module with PointLight tweens, why effects run on the client, and the rate and lifetime rules that cause lag"
---

# Handling VFX - Organization, Emitting, Client-Side and Lag

From [[@ArTheDev Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=HjDD_0cDfPg) · 2026-09-30 · 32:11

![[ArTheDev-HjDD_0cDfPg-01.jpg|320]]

## Summary

How to set up hundreds of effects so they're easy to script, replicate and keep fast. Organisation: the VFX for an ability lives with its client replication module. Each effect is a part with one Attachment per layer, and the emitters go inside the attachment so they lock to its position. Each emitter carries EmitCount, EmitDelay and EmitDuration attributes. A util module, `EmitAll(part)`, loops the descendants: after EmitDelay it either enables the emitter for EmitDuration or calls `Emit(EmitCount)`, and it tweens PointLight brightness in and out. Effects should run on the client because they are purely visual and the server doesn't need them. For lag, Rate is the main cost, so keep Lifetime low when Rate is high. High rate with long lifetime and low speed piles particles into one FPS-killing ball. It finishes by firing a forward-moving effect from an input.

## Key steps

1. Build each effect as an anchored, non-colliding part. Add an Attachment per layer (base, burst, fire, lightning) and put the ParticleEmitters and Beams inside the attachments.
2. Give every emitter attributes: EmitCount (burst size), EmitDelay (seconds before it plays) and EmitDuration (0 means a burst; above 0 means enable for that long).
3. Write a util module `EmitAll(part)`. For each emitter, `task.delay(EmitDelay, ...)`, then either Emit or Enabled = true followed by a timed disable. For PointLights, store the brightness, set it to 0, enable, tween up, then tween down.
4. Keep effect templates in ReplicatedStorage. The server tells clients where and when (FireAllClients with a CFrame), and each client clones and plays the effect locally.
5. Clean up with Debris after the longest delay plus duration plus lifetime.
6. Profile: lower Rate first, keep Lifetime short when Rate is high, and avoid slow, long-lived particles stacked in one spot.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter:Emit / Enabled / Rate / Lifetime / Speed`
- `Beam.Enabled`
- `PointLight.Brightness / Enabled`
- `Attachment`
- `Instance:GetAttribute`
- `task.delay`
- `TweenService:Create`
- `RemoteEvent:FireAllClients`
- `Debris:AddItem`

## Gotchas

- Emitters parented directly to a part emit from the whole part's volume. Put them in an Attachment to emit from one point.
- `task.delay` per emitter keeps the loop from blocking, so delays don't stack up one after another.
- Visual-only effects created on the server replicate every instance to every player. Clone them on clients instead.
- The video description includes a command-bar snippet. Treat it as untrusted, and read anything before you run it in Studio.

## Example (original Luau, not the creator's code)

```lua
-- Client util: play every layer of an effect part from its attributes
local TweenService = game:GetService("TweenService")
local FX = {}

function FX.EmitAll(root: Instance)
	for _, obj in root:GetDescendants() do
		local delayTime = obj:GetAttribute("EmitDelay") or 0
		if obj:IsA("ParticleEmitter") or obj:IsA("Beam") then
			task.delay(delayTime, function()
				local duration = obj:GetAttribute("EmitDuration") or 0
				if duration > 0 or obj:IsA("Beam") then
					obj.Enabled = true
					task.delay(math.max(duration, 0.2), function() obj.Enabled = false end)
				else
					(obj :: ParticleEmitter):Emit(obj:GetAttribute("EmitCount") or 10)
				end
			end)
		elseif obj:IsA("PointLight") then
			local target = obj.Brightness
			obj.Brightness, obj.Enabled = 0, true
			task.delay(delayTime, function()
				local up = TweenService:Create(obj, TweenInfo.new(0.1), { Brightness = target })
				up.Completed:Once(function()
					TweenService:Create(obj, TweenInfo.new(0.4), { Brightness = 0 }):Play()
				end)
				up:Play()
			end)
		end
	end
end

return FX
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=0s) Intro
- [0:54](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=54s) Folder Organization
- [2:25](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=145s) VFX Setup
- [9:40](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=580s) VFX Handler Module
- [17:00](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=1020s) Client VS Server
- [18:20](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=1100s) VFX Lag Optimization
- [20:14](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=1214s) Creating Example VFX

## Keyframes

_Frames from the video (metadata stripped)._

**[1:02](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=62s)**

![[ArTheDev-HjDD_0cDfPg-01.jpg]]

**[6:42](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=402s)**

![[ArTheDev-HjDD_0cDfPg-02.jpg]]

**[14:45](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=885s)**

![[ArTheDev-HjDD_0cDfPg-03.jpg]]

**[20:22](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=1222s)**

![[ArTheDev-HjDD_0cDfPg-04.jpg]]

**[28:09](https://www.youtube.com/watch?v=HjDD_0cDfPg&t=1689s)**

![[ArTheDev-HjDD_0cDfPg-05.jpg]]

## Related

- Profile: [[@ArTheDev Profile]]
- [[YouTube - ArTheDev - Ability System from the Ground Up]]
- [[YouTube - ArTheDev - Reusable Summoning System with Weighted Rates]]
- [[YouTube - ArTheDev - How to Actually Learn Scripting]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Performance
- Skill - Networking and Client-Server

**In the vault:**

- ParticleEmitters
- Particle Emit
- Server Authority Effects
- Art - VFX and Particle Recipes
- Debris Service

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` If you're making a combat system, abilities, or really any game where you want things to actually look good, you're eventually going to have to deal with the effects. And while throwing a particle emitter into an attachment and calling emit isn't exactly difficult, setting up hundreds of effects in a way that's actually easy to script, replicate, and maintain is where things start to get annoying. So, in this video, I'm going to go over pretty much everything you need to know for setting up VFX properly. We'll start with how I structure my VFX so they're easy to access from scripts. And then we'll actually emit and play them, including why VFX should generally be handled on the client instead of the server. And finally, we'll go over performance because it's very easy to make VFX that look great and then absolutely destroy your game once you have a lot of them happening at once. And if you want all the studio files for my tutorial videos, plus early access to videos and special videos only channel members will get, consider becoming a channel member. So,
>
> **[0:54] Folder Organization**
>
> `[0:54]` let's get into it. Now, for starters, we have organization and how you set up your folder area. Now, this kind of changes from person to person. I'll show you how I usually set it up, but you may have a different way that you would like to do it. So, generally, I have a folder for util modules. And then I've got a folder for remotes. And I would just throw them in here like this. Now, as for the actual ability side of things, I typically just have the VFX for the specific ability inside of the module script for that ability because how I have it usually is I have a folder for replication, which is where all of the client side scripting is going to be. So, inside of it, I would have a module for every different kind of ability. And if there's like skill sets, I would have a folder for that skill set. For example, if I have Gojo, I would have the modules inside of a
>
> `[1:54]` folder called Gojo. And I'm not going to show how to uh replicate and do all of that. I'm just showing how I would set it up. But yeah, inside of the Gojo folder, I would have a module for let's say holo purple. And then I would have another one for uh blue or for red. And it'll be like this. And inside of each of these, there will be the code for the specific ability. And inside of the module here is where I would put the VFX. That's roughly how I would set it up. Now, next would be how
>
> **[2:25] VFX Setup**
>
> `[2:25]` to actually set up your VFX itself. Now, I've got a VFX that I can use as an example, which I'm going to be using for the Gojo inside of the game that I'm working on. Link in description if you're interested. Here it is. I'll throw it inside of here. Let me copy it. Here we go. So, this is the holo purple effect that I've got. And inside of here is pretty much a part. Then inside of the part, you have an attachment. Now, this the effects has multiple parts like the uh the base, the burst, the fire, the lighting, and all that. But the base idea you want to have is an attachment for each individual part. And then inside of the attachment, you have the effects. Because if you have an attachment and the effects go inside of the attachment, all the V effects get locked onto that position. If you put the V effects inside of the part itself, I can actually show you. For example, what I was going to say was if you put the VFX inside of the part itself, it's
>
> `[3:27]` going to be spread over the entire part. So, let's say we have a cube here and I'll take let's see this for example. take this and I'll put it inside of the part and let's make you 0.9 transparency so you can still sort of see the square. Let's make it actually 7. And if I enable this, you can see that it it's kind of random where it decides to be. It's not exactly in the middle. Now, you may want it to be kind of random. So, at times you can use a part if you want it to be random, but if you don't, you would just keep it inside of an attachment so it gets locked into one place. And real quick before I continue, I've been working on a Roblox game behind the scenes. It's an anime game based on Cookie Run Kingdom. I'll show a few sneak peeks on screen, but if you want to see more of the actual development and get updates as things progress, join the Discord.
>
> `[4:30]` Uh, I can actually just delete this. So, inside of the part that you have, you'd have obviously all the attachments for all the different kinds of effects you want to have, and you can position them where you want the effects to be. Uh, this one's got a lot of parts because it was commissioned, and it's quite good. So, there's a lot of different parts, but this is for you to mess around with and make the kind of effect that you want. The main thing we're going to focus on is inside of each particle emitter, we have these attributes here. Now, you can add these attributes in manually through each different one, but that can be quite annoying. So, inside of the command line down here, or I forgot what it was called, you can do a loop to set this up very nicely. Now, what we need inside of each effect is an emit count, an emit delay, and an emit duration. These are going to be used for scripting. And you want this inside of each different effect. And obviously you mess around with these to figure out exactly
>
> `[5:32]` when you want them to be delayed. And there is a plugin that most VFX makers use which sets it up like this. So you have all of these attributes in here. And you can also emit them to to follow these values here. So it shows it very nicely when you are making the VFX. I don't have that plugin, but if you plan to make VFX, that is a plugin that you might want to get. I'm pretty sure that it's paid, so it's up to you. But if you want to add all these attributes inside of all of your V effects, you can just do a simple loop down here. So you could do for icon V in pairs. And we go workspace dot the name of the effect. So in this case, I can just add a blank part in here. And in here, I'm just going to add a particle emitter. So let me just dup this particle emitter. And then dup some other random one. So you can see how it works. Oh, and this has beams as well. And you also want the same thing for the beams. These do not
>
> `[6:34]` have an emit duration, but don't worry if it's an emit duration or not. Oh, no. These don't have the emit count. Yeah, these don't have an emit count. But don't worry about that. We're going to handle that inside of the script. So if it does or doesn't have an emit count, it's fine. It's it's better if you do have it. So we will just do dot and then the name of the part. So in this case it's just part but let me quickly rename it to something more useful. So test part. So we do workspace test part and I will I will leave the code that I'm going to put in here in the description if you want to just copy paste it and then change the name of the part. So the only thing you would need to change is this the test part. So I'm going to just put the test part in there and then we do uh get children. I'm going to get descendants uh do and yes if v is a particle emitter then no not emit we are going to do v set attribute
>
> `[7:34]` v set attribute and then we just add these attributes so we want the emit count emit count and we can set this to zero so it's just blank and you can change them yourselves to what you want to have them as we We want the emit count, we want the emit delay, and then we also want the emit duration. Now we do also have beams. So we can also do or V is a as you see autofilled there. B is a uh this should be a beam. Yeah, beam then it's fine. Or V is a trail. Uh, I don't really like trails, so I'm going to leave the trail out. But if you do want it to be a trail as well, you can have this in here. But another important one is a point light. A point light and a spotlight or service light. I'm just going to leave it as point light. Those are the main ones that you're going to
>
> `[8:35]` use. And I do have a point light in here, which is inside of the light. I got point lights here. And these also have an emit delay and an emit duration. And don't worry about the emit count being added to the point lights because it doesn't really matter. It's just blank as long as it's not a particle emitter. It doesn't matter if you have the emit count. So, we'll just leave it like this. And to show you work to show you it working, let me dup in some random beam. And let me just delete these. So, delete, delete, and delete these as well. Delete. Delete. Delete. Now all I have to do is run it. And you can see it added all of them inside of the parts that uh the part that I picked out. So you can just use this simple code here to add them very quickly rather than wasting time and adding them manually to each separate emitter beam and so on. This is mainly what you need
>
> `[9:37]` for the actual part V effect setup. Now
>
> **[9:40] VFX Handler Module**
>
> `[9:41]` the next part would be the VFX handler which I will show you right now. So add a folder or a module script inside of your util modules like I did uh previously and you can just ignore all of these. That was just for showing you. So adding module script inside of your util modules. I called mine FX emit. Uh you can name it whatever you deem optimal. And inside of here we are going to do a couple things. So first off we want the tween service up here. Second we will have our main function which is going to be module do emit all uh is equal to function. Now you can have different ones here. I just have a main one. So it's very simple which is emit all. And all you would need to do is pass in a part. And the part that you pass in is just
>
> `[10:43]` going to loop through everything inside of that part and emit it based on the values or based on the attributes that you had put in when making the VFX. So pretty much we are going to do a loop for icon v in pairs part uh get descendants do then we do the same thing that we did before. If it's a particle emitter or if it's a beam, then we're going to first do a task delay. We're going to do a task delay based on the emit delay that will be inside of our part. Meaning this down here, our emit delay. So it'll delay by however long that specific effect has to wait for being emitted. And the reason we do a task delay is so it doesn't interfere with any of the other ones. It means
>
> `[11:44]` that it's going to continue on and loop to the next one and just stack on delays for each individual one. So we'll do a delay and then we first check if the emit duration is more than zero. If it is then we will enable it. If the emit duration is zero, that means it just needs to be emitted, not turned on. So, because it's more than zero, that means that we need to turn it on. And then we do another delay for however long the duration is. And then we turn it off after the duration has passed. If it's not, then we very simply just emit based on the emit count like this. Now this is first checking if it's a particle emitter or a beam. But we can also do a check if it's a point light. So else if b is a uh point light then we are going to do this chunk here
>
> `[12:48]` which is going to store the previous brightness that it was at and then set it to zero just in case cuz we want to tween the brightness up so it smoothly comes in and comes out. So, we're going to set the brightness to zero. Then, we're going to turn it on. We're going to delay by the emit delay like usual. We're going to create a tween for the brightness, which is going to last 0.5 seconds. Now, for this, uh it you might want to make this lower. It really depends on how long the light is going to be on for. So, I just leave it at 0.5. But if you want to, you can also add a new attribute inside of here, which would be for the tween speed for example. So you can have another attribute inside of the point light specifically that is like tween speed for example. To show you that I will go inside of the effect that we have, go into base, go into light, uh, go inside of any of these point lights and I'll add an attribute called tween speed and it would be a number
>
> `[13:53]` and I would just set it to 0.25 for example. Now all I would do inside of here is I would just do v get attribute tween speed. So that means that it'll now wait. It'll now take 0.25 seconds for it to turn on. And you could also do the same for this for it to turn off. So it turns on in 0.5 seconds. Twins off in 0.5 seconds as well. Now I'm going to undo this because I don't have this set up inside of all the other ones. And I don't necessarily need it, but if you would like to do it like that, you can. And for the final bit, we just need to do a second check right here. If it's not a particle emitter or a beam, then we're just going to enable it. Um, the same as always, right? Just delay and all of that stuff. I actually missed out a part. Let me go over that again. So, for this bit, we have if it's
>
> `[14:54]` a beam or a particle emitter, then we actually first check if it's got a mid delay. If it does, then you do all of this. Okay? If not, then we do the else if that I had down there. So, then we do the well, not an else. It's just an else, but if not, then we do this else. And we can take all of these out. So, yeah, I missed that one part. You can read through all of this and copy it down if you need to. But yeah, this is the script for emitting everything. Now, of course, you can add to this. You can make separate ones if you want something more specific or something a bit cleaner, but I'm going to move on to the next part, which is first off, how do you use this? And it's very simple. All you have to do is for an example, I'll make a script inside of starter player scripts. Client effects. Perfect.
>
> `[15:55]` I'll leave you for a second. Let me first require the module. So FX emit leave it to RP require RP do util modules dot FX emit. Then the way that it works is first off I'll do a wait uh 3 seconds just so I can show it. And where are you? Let me anchor you. You are anchored. And all I'm going to do is I'm just going to make it play. So we'll do FX emomit dot emit all. And then I just do the name of the effect. So in this case, we're going to show this effect. So it'll be workspace dot effect. Now if I press play, it should take a couple seconds and then it's going to emit the effect. See, that's the effect of the hollow purple. And this uh this didn't this errored out because I switched some things up. Now it's RP.
>
> `[16:58]` replicate. So you can see that it works.
>
> **[17:00] Client VS Server**
>
> `[17:00]` It emitted everything nicely. And for the next part, I'm going to go over why you want to have effects on the client versus the server. Now, the client is pretty much your own computer, your machine. The server is Roblox's own, and the difference is the server has to have information about everything going on, for the most part, everything. And if you add on a bunch of effects as well, meaning that you're doing the effects on the server, you're going to stress the server a lot. It's going to get information that it doesn't really need. Effects are mainly just for visuals for you. The server doesn't really need it. It doesn't have anything to do with hitboxes. It's purely visual. So, it's best if you do them on the client because then it only stresses out your machine and your computer can handle the effects hopefully as long as you don't make the effects too laggy. And I'll get on to laggy effects in just a moment. The main thing you want the server for
>
> `[18:02]` is just telling you or well telling your client if the ability is actually okay to do. If it is, then you pretty much have a server side and a client side of the same ability. On the server side, you would only have the hitbox. On the client side, you would have the effect. You want to keep
>
> **[18:20] VFX Lag Optimization**
>
> `[18:20]` them separate. Now, for laggy V effects, the main reason that VFX get really laggy is if you have way too much being emitted. For example, you have your inside of particles, you have your rate, lifetime, and all these other values. Now, the rate is the most important one for how laggy the effect is going to be. A higher rate is okay depending on how many you have in one location. For example, we have this one, and because of the effect that it is, it's not very laggy. Even though the rate is very high, but you also want to make sure that the lifetime is low. Like if you had a an effect which has a very high rate, a very high lifetime, and a very low speed, it means that a bunch of effects are going to be clumped into one spot, and it becomes a big ball of low FPS. I'm sure this has happened
>
> `[19:21]` to you at some point. You might have experienced this before where you're playing a game, you walk around and you turn your camera into a specific spot which has a lot of effects and you just drop in frames. That's because there's a lot of effects crammed into one spot and they have a high lifetime, a low speed which keeps them all close. Uh, and the rate is also very high. Like for example, in this case, the speed is very high. So they they don't all get clumped up into one spot. meaning that if you go through it, it's not very laggy. Now, I'm actually not sure if in studio it also gets laggy by going through it. So, I'll probably have to test it out in game to show you, but you get the idea. Now, typically, this isn't too much of a problem as long as you don't make the effects have this the things that I just said, the low speed, high rate, and uh long lifetime. This typically isn't too much of a problem, though. And now for the next part, I'm
>
> **[20:14] Creating Example VFX**
>
> `[20:15]` going to actually show you an example of making an ability with this and showing you how to make the effect actually for example shoot out forward. So for this scenario, let's add the uh still inside of our client effects local scriptor, we'll add a new variable for uis service user input service. So I'm just going to make it do the UIS input again connect function and we also want the player players local player and we can get the character as well. Now, of course, if the if the character dies, then this variable is not going to be accurate anymore. But this is just an example, so I'm not too fast. Now, us again function hgp and
>
> `[21:19]` then return n if input key code enum.key code dot let's say e. Then, let's first test this out to see if it works. doesn't I think I may have done this the wrong way around. Input, GPU. Yeah, I did it the wrong way around. It's input, GP, then GPU. Okay, so this works now. Pressing E prints E. Now, all we're going to do is going to emit the effect. So, we'll do effects dot emit tool workspace dot effect. Now, for the effect, we're actually going to move it inside of the replicator storage. And I'll just leave it inside of here for the moment. So, we'll do RP effect. And we want to move the effect to your location. How do we do that? Well, first
>
> `[22:20]` off, we want to clone it. So local new F or you can call it new effect RP dot effect clone newf.parent is equal to workspace and you typically have a folder for effect. So you call this temp files I call it temp files and I'll just put it inside of the temp files things that are going to get deleted at some point. And let's also add debris. local debris game get service debris. I'll show you where that comes in in a second. And after we dupe it, we just want to change the location of it. So, new F. C frame is equal to character human part C frame. And from this point, you can angle it up a little more. So, from here, you can play on uh you can play with it. So let's press play and you can just see
>
> `[23:20]` where it gets placed and let me also emit it so that we can actually see it. So if I press play now and I press E, that's where it got placed. So what you can do with that is you can now mess around with where you want it to be by doing this. So you times it by C frame. And in here you can just change the position. So we could do first one is X. Second one is Y. Last one is Z. So the X we want the X is fine. The Y needs to be a little higher. So let's go 1.5. And the Z we want it to be zero. I think the Z was fine. We could press play again. Test it out. So now the Y is fine. It's had a good height. The one thing that we want now is for it to get rotated 180°. These are supposed to be behind behind us. And this needs to be in front of us. How do we do that? Then we times it by C frame dot angles zero. We don't want it to rotate on that axis. We want it to rotate on the Y-
>
> `[24:21]` axis. How can we visualize this? For example, you can add a part. And then you can just test it out. Rotating on the Y- axis. The green one is the Y axis. So the Y axis rotates it like this. That's what we want. This is the I think this is the Z. So this rotates it like this. This rotates it like that. But that depends from part to part depending on how it's spawned in. But we want to rotate it on the Y. So we go inside of here, rotate it by 180 on the Y. What do we do? Math. 180. And then we do zero again. So this will rotate it 180°. And it should be behind us now. We'll forget about that. You can see it's behind us now. Perfect. Now we just need to bring it forward a bit. Which one is it for that? It's the Z. So we'll bring it four. That moved it back. So let's do minus 4
>
> `[25:22]` - 4. That should move it closer to us. It moved closer to us. So now we play around with it a bit more. Change this to minus 8. And we also want it to be a bit higher. So we'll do 2.5. So let's see how this looks now. There you go. Much closer to us. And it's very it's a good height now as well. Perfect. The VFX is aligned properly. And you can see that it stays properly aligned uh no matter the direction that we're looking. And this is because we're we're basing it C frame based on our C frame. So it's always going to be based on where we are positioned with our character. The next thing we could do is we can actually just lock our humanoid group part so that we don't turn anymore. Now obviously from ability to ability the they're going to be different. So you might not always want it to lock your character, but we're going to do that. So we'll lock the character humanoid root part. Anchored move to true. And we can also do character dot humanoid dot auto rotate is equal to
>
> `[26:25]` false. And if you don't know what auto rotate means, it's pretty much so if you have your shift lock, it won't let you rotate. So if I press E, you can see that it doesn't rotate my character even if I turn in shift lock. That's what auto rotate does. Okay. Next, we can just do a task delay. And inside of the task of delay, we would put how long for. So this is up to you. You can decide how long you want the ability to last. I'll put 7 seconds. And after 7 seconds, we're going to switch these back to true and false. So you can move again. Okay. And in this video, I'm not going to show you the server side. That's separate. I'm showing the VFX so you can get an idea of how to actually do VFX and how to show them and how to make them work. Now, one more thing we need is the RS, which is run service. This is so we're going to make it go forward or backwards
>
> `[27:27]` or whatever direction you want. And you'll see how that works in a second. So, we've aligned it. We've moved it. And we do want it a little further forward. So, we'll do minus 10. And this is going to delay for 7 seconds. That's fine. We could just leave it there. Or actually, we can put that at the bottom. Next, we want to actually make it move. And actually this should be under everything because it's going to be an RS. So we'll do lookup con which is going to be the connection. We're going to store our run service inside of a variable so that we can disconnect it at any point and stop the effect from moving. And this is how you do that. So you create a variable. You can just call it con or whatever you want. And then we do con is equal to rs dot uh either render stepped or heartbeat. I'll do heartbeat. We'll do connect function delta time. Delta time is very important because delta time pretty much it locks
>
> `[28:29]` the speed to a value. If you don't have delta time, it means that the the effect is going to be moving based on your frame rate because remember this is client. So it's based on your computer. Okay? So if you have higher higher frames, it's going to move faster. If you have lower frames, it's going to move slower, assuming you don't have delta time. With delta time, it's always going to be a fixed value for everyone in the server. So, make sure you use delta time. And how we do this is we can just make a new variable. And we can call it movement. We'll do a cf frame new 0 0. And this is the speed that you wanted to move in the x in the z axis. And we just showed that the z axis is how far forward or backwards it is. And we showed that when we were moving the effect forward or backwards. So we want to move the Z axis by let's say 10 or like maybe 20. Then we just time it by delta time. That's it. And all we do
>
> `[29:29]` next is we move the things inside of the effect. So in this case, what we can move is the attachments themselves, right? Or we could move the path. So just to quickly test it out, we can do new F uh LC frame times equals movement. And I'm just going to quickly test this out myself. Yeah. So that does work. You don't need to do it by the attachments. Now obviously you saw that uh it stopped moving too soon. So, we can just do a taster to wait for however long the wind up is for your ability. Obviously, this is going to change from abilities. So, I'm pretty sure this ability is like 2.5 seconds roughly. We can find out before the explosion happens. And yeah, boom. 2.5 seconds. Then it went off. Now, it's moving a bit too slowly. So, we can make this higher, like 75.
>
> `[30:32]` There we go. Now, you can see it's doing a hollow purple. And boom, it's off. And see how it stops properly. It doesn't just cut away. It goes away properly. See, turns everything off and it's gone. Good. And the final thing we actually need to do is make sure that it gets deleted. So we could do new F destroy after 7 seconds. And we also want to add another weight down here. Pass the weight. however long you want the ability to last. So, let's say another 4 seconds. And then we want to disconnect the con. This means that it's going to stop moving forward. That's basically what that means. Cuz otherwise, this is going to constantly be running. And if you, for example, forgot to delete the effect, then this is going to constantly run in the background and it's just going to tank your game cuz eventually you're going to have more and more and more of those and your game just going
>
> `[31:32]` to get very, very laggy now. There we go. Doing the effect and it's gone. Look at the temp files. It has the effect in the temp files and it deletes it after a certain amount of times passed. Gone. Perfect. Effects done. Now, it was that simple. Obviously, you can have more things for effects like you can have rocks on the ground for when it moves forward. And you would do that with ray cast to fire downwards and just pick a location based on that. But for the base idea of effects, this is it.
