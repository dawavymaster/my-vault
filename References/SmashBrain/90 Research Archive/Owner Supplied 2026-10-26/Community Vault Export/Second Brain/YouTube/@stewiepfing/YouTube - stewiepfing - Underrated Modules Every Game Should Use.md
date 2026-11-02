> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Underrated Modules Every Game Should Use"
tags: [source/youtube, lesson/video, reference]
original_title: "Underrated Modules Every Roblox Game Should Use | Roblox Studio"
channel: "@stewiepfing"
platform: youtube
source: https://www.youtube.com/watch?v=DKsPBYvBbyY
date: 2026-04-12
duration: "21:40"
duration_seconds: 1300
video_id: "DKsPBYvBbyY"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "shows setup and usage for several community modules (ezVisualz gradients, extended Observers, scrolling-bar sizing, Hologram prompts, RbxUtil)"
---

# Underrated Modules Every Game Should Use

From [[@stewiepfing Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=DKsPBYvBbyY) · 2026-04-12 · 21:40

![[stewiepfing-DKsPBYvBbyY-01.jpg|320]]

## Summary

A module roundup with setup and code for each. ezVisualz animates UIGradients with a few lines of setup (he covers its newer update). The extended Observers package adds typed observe helpers on top of Sleitnick's observers (observe a tag, attribute, character or player and get automatic cleanup). An auto ScrollingFrame bar-size adjuster keeps the scrollbar thickness consistent on phones and PC. Hologram by Lightning Game 27 restyles ProximityPrompts as 3D holograms. Sleitnick's RbxUtil bundles Signal, Trove, Promise, Quaternion and more. Honourable mentions include Spring, Octree, Sera, Packet and TopbarPlus, plus a plug for his own modules.

## Key steps

1. Drop modules in ReplicatedStorage (shared) or ServerScriptService (server-only) and require them from one place.
2. Use observer helpers so tagged objects and characters get set up and cleaned up automatically, instead of hand-written ChildAdded/Removed pairs.
3. Normalize `ScrollingFrame.ScrollBarThickness` per device so mobile bars aren't oversized.
4. Replace the default ProximityPrompt UI with a custom style (`ProximityPrompt.Style = Custom` plus your own BillboardGui), as Hologram does.
5. Use RbxUtil's Trove/Signal for connection cleanup and custom events.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `UIGradient.Offset / Rotation`
- `CollectionService:GetInstanceAddedSignal`
- `ScrollingFrame.ScrollBarThickness`
- `ProximityPrompt.Style`
- `ProximityPromptService.PromptShown`
- `ModuleScript`

## Gotchas

- Community modules are third-party code. Read them, pin a version, and avoid requiring by asset ID at runtime.
- Observer callbacks must return a cleanup function or you'll leak connections.
- Custom prompt styles must still handle gamepad and touch input. Test all three.

## Example (original Luau, not the creator's code)

```lua
-- Minimal tag observer with cleanup (the pattern the Observers modules wrap)
local CollectionService = game:GetService("CollectionService")

local function observeTag(tag: string, setup: (Instance) -> (() -> ())?)
	local cleanups: { [Instance]: () -> () } = {}
	local function added(inst: Instance)
		local c = setup(inst)
		if c then cleanups[inst] = c end
	end
	for _, inst in CollectionService:GetTagged(tag) do task.spawn(added, inst) end
	CollectionService:GetInstanceAddedSignal(tag):Connect(added)
	CollectionService:GetInstanceRemovedSignal(tag):Connect(function(inst)
		local c = cleanups[inst]
		cleanups[inst] = nil
		if c then c() end
	end)
end

observeTag("Spinner", function(part)
	local conn = game:GetService("RunService").Heartbeat:Connect(function(dt)
		(part :: BasePart).CFrame *= CFrame.Angles(0, dt * 2, 0)
	end)
	return function() conn:Disconnect() end
end)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=0s) Intro
- [0:14](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=14s) ezVisualz (Gradient Animations)
- [5:56](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=356s) Observers (Extended)
- [10:13](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=613s) Auto ScrollingFrame Bar Size
- [13:43](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=823s) Hologram (3D ProximityPrompt)
- [19:01](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1141s) RbxUtil
- [20:06](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1206s) Stewiepfing Modules :)
- [20:46](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1246s) Extra (Octree, Packet, Topbar Plus)
- [21:24](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1284s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:22](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=22s)**

![[stewiepfing-DKsPBYvBbyY-01.jpg]]

**[10:21](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=621s)**

![[stewiepfing-DKsPBYvBbyY-02.jpg]]

**[13:51](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=831s)**

![[stewiepfing-DKsPBYvBbyY-03.jpg]]

**[19:09](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1149s)**

![[stewiepfing-DKsPBYvBbyY-04.jpg]]

**[20:54](https://www.youtube.com/watch?v=DKsPBYvBbyY&t=1254s)**

![[stewiepfing-DKsPBYvBbyY-05.jpg]]

## Related

- Profile: [[@stewiepfing Profile]]
- [[YouTube - stewiepfing - Underrated Studio Plugins]]
- [[YouTube - stewiepfing - Underrated Effects Pt 10 - ViewportFrame Cubes, Coin Collect and Mesh Gradient]]
- [[YouTube - stewiepfing - Learning Quaternions with a Turret Example]]

**Skill hubs:**

- Skill - Frameworks
- Skill - UI and GUI
- Skill - Scripting (Luau)

**In the vault:**

- ModuleScripts
- UIGradient
- Guide - ProximityPrompts
- Guide - CollectionService Tags

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` In this video, we're going to go over some of the most useful modules in Roblox Studio that can save you hours of work and instantly improve your game. A lot of these are either overlooked or barely used, but they can seriously upgrade your workflow and overall game quality. And if you've ever seen these
>
> **[0:14] ezVisualz (Gradient Animations)**
>
> `[0:15]` gradient animations in Roblox [music] games and wondered how they are made, then this module is for you. An easy way you can create gradient animations is with the Easy Visuals module, which I have already made a video on a while back, but there has been some updates and I will give you guys the basic rundown [music] of how this works. All right, so let's say we wanted to apply one of Easy Visuals' many presets to our existing text label. [music] Well, all we have to do is insert a local script, get our Easy Visuals module, and all we have to do is get our text, which will [music] be in the player's GUI, so let me go ahead and get that. And now that we have our text label, we can just say Easy Visuals.new, send in our text label, and then we [music] can send in our effect type. So, let's say we wanted a rainbow effect on our text label and as well as the stroke, then we can say [music] rainbow stroke, and then we can adjust it. So, [music]
>
> `[1:16]` we can set the speed, which I will set to 0.5, the size of the stroke I will set to six, and then I will make it so it will save instance objects, so true. Now, we have this effect and this returns us the text effect, so we can wrap this in a variable and call it text effect, and [music] we can then say text effect destroy, pause, and resume, which allows us to easily just pause it, resume it, then destroy if we really wanted to. >> [music] >> All right, so now let's say we wanted to create our own gradient and stroke animations. Well, we can use the gradient and stroke classes [music] in Easy Visuals to do this. So, I'm going to say local gradient is equal to Easy Visuals.gradient.new, and we're going to send in the object this is going to be applied to, which is the text label. We're then going to send in a color sequence, so color sequence .new, and this takes a table of color
>
> `[2:18]` sequence key points, so color sequence key point .new. At a time of zero, we're going to have a color of black, let's say, and then other side of the gradient will [music] be white. So, then we're going to have another key point at one, so it's the end of [music] the gradient, we're going to set this to white. Now, this, if we were to just run this right now, this would give us a basic gradient and doesn't do much. So, we need to say gradient set offset speed. So, this basically just makes the gradient move. So, we're going to set this to 0.5 and we're going to have the acceleration at one. Now, another thing I'm going to do is set the rotation. So, [music] gradient set rotation and we're going to set it to -90 [music] and leave the acceleration at one. So, as you can tell, when I look at all these, there are a lot of options. Set offset speed, rotation, offset, pause,
>
> `[3:18]` resume, [music] and you can set the color sequence, rotation speed, transparency, and all of that through here. Now, >> [music] >> if I were to play test what I have here, then this would give us And so, you might be like me and not know what you're doing. You might forget to add the last thing in here, which is the transparency sequence if you want that, [music] which I just want the full thing to be non-transparent, so I will set it to zero. So, after doing that, we will then see that our gradient will work, [music] and it doesn't look the best just because we have two color sequence points, but as you can see, we have a moving gradient using [music] the gradient class. And before the stroke class, we can do something similar. [music] So, we can say local stroke is equal to Easy Visuals.stroke.new, once again, on our text label, our size, which I'm just going to set to maybe three, and then we're going to leave this nil transparency, we're going to leave that
>
> `[4:19]` uh nil, because what we're going to do is apply the gradient onto the stroke, so leave that nil. Transparency, we're going to leave that nil as well, and then uh leave this as false. So, then we have [music] our stroke, then we're going to get a stroke gradient, so the gradient [music] for this stroke, and that will be the Easy Visuals.gradient.new, send in our stroke .string or instance, I meant to say, instance, and then we can send in gradient, and then we're going to leave transparency sequence at zero, and then finally, I'm going to say stroke gradient set offset speed, set it to maybe -0.5 and then one. Oh, and another thing I almost forgot to mention to you guys, this will error because we're just sending [music] in the gradient. So, what we need to say is gradient.color sequence, and another thing I'm also going to do is set the rotation so it looks decent. So, once again, same >> [music] >> uh -90 for the rotation. So, if we go
>
> `[5:22]` ahead and see what this looks like, you will see that we have a moving [music] gradient on our actual text label text, and then also one for our UI stroke, which, >> [music] >> as you can see, we've made our custom UI gradient animation, and so that is what you can do with [music] the Easy Visuals module. I will leave a link in the description to the devforum post for this [music] module, where you can pick it up and also take a look at the most updated module in >> [music] >> the uncopylocked Roblox place and look at all of the presets and examples.
>
> **[5:56] Observers (Extended)**
>
> `[5:57]` So, now, another module or set of modules that might be beneficial to you guys are the observer modules. So, there are Sleight Nick's observe modules, which are a couple, maybe like four, but here we have a package of a lot more observe modules that adds onto the other ones and also have types in them. So, for example, here is the observers module, and in it we have all attributes, [music] ancestry, of course, attribute, character, children, there's class, descendants, local character, player property, and tag. So, everything you could ever need and observe, we have it here under this observers module. So, let's do a couple examples. So, first one, let's observe the [music] player. So, we're going to say observers.observe player, and so this gives us a callback, so function, and then this will give us the player that we are observing. So, as soon as this runs, we can say player.name
>
> `[6:57]` joined, and then to basically observe when the player leaves, we have another function, so return function, and then we can say player.name left. Now, in here is you can do whatever to the player that you want to, any functionality and anything like that you can have in here. But, basically, this is how you can replace player.added or removing. So, if we were to play test this, go to our script output, you can see Stewie Thing joined, Stewie Thing and then Stewie Thing left. So, one example of an observer. And so, another cool observer is observe class. So, observers.observe class, we can then observe all the objects of a certain class name. So, let's say we wanted to observe all the parts in our game. So, then we're going to have a function here, and this is going to contain every part. Now, let's say
>
> `[8:00]` >> [music] >> uh we will print part found, and then part.name. We will also set the part's color to black to signify that we >> [music] >> have found it or uh are observing it, and we ran the code for that part. [music] And then let's have a function down here to clean up the part. So, this will detect if the part was removed or destroyed. So, then we can say part destroyed, part.name. So, then we can play test our game again, and as you can see, all the parts with the class of [music] part have been made black, and then as you can see here, it found all of the parts and did that as well. And so, now, if we were to spawn in new parts, then as you can see, those parts are black [music] as well. And so, then it will detect if a part is destroyed, then it prints that [music] in the output as well, because then we are still observing that part. So, very simple to use, but also very powerful.
>
> `[9:03]` And so, another example of observe class are click [music] detectors. So, as you can see here, we are observing every click detector in our game, and so what we're doing is setting up a mouse click event for every click detector. So, if we were to play test this game right now, then every part with a click detector in it, or anything that has a click detector in it, will automatically have this mouse click event set up, so then it will detect when a player clicks it, [music] so it will say player.name clicked, and then whatever the click detector's under, it will print that parent's [music] name. Then, if the parent is cleaned up, then we automatically disconnect the connection and set it to nil. So, once again, if we were to play test this, click the part a couple times, look in the output, and as you can see, Stewie Thing clicked the part, cuz [music] all of our click detectors are automatically set up to have the mouse click event. Okay, guys. So, the next module I'm
>
> `[10:05]` going to go over can be a module, but you would most likely just use it as a script. So, what it is is an auto scrolling frame
>
> **[10:13] Auto ScrollingFrame Bar Size**
>
> `[10:15]` bar size adjuster. Now, that's a mouthful, but that's basically what it is. It automatically adjusts the size of our scrolling frames bar here on the side for all devices because if you haven't noticed already, on mobile devices, it looks bigger and it just generally looks different on [music] multiple devices. So, this script, which, you know, not much of a module, fixes that. So, as you can see here, I have a mock pet inventory frame here with a scroll [music] bar, which looks fine on our desktop regular studio. But, on a phone, like I said, it looks bigger. So, what we can do is insert a script in replicated first or you could do it in starter GUI, wherever you want to. But, just for this, I'm going to do it in the starter GUI. And so, to do this, we're going to be using user input service, but first, I will just go ahead and type this script and explain it when I'm done.
>
> `[11:16]` >> [music] >> Okay, guys. So, here is our script done with our auto [music] scroll bar thickness. Pretty much, we have this bar size variable here, which means that the scroll bar will be 2% of the parent's width, which you [music] will see here in a second. So, first, we're checking if in the user input service, if the keyboard is enabled and the mouse is enabled and not [music] touch enabled, which means that we are checking if the player has a keyboard, mouse, and they are not touch enabled, like on mobile, then we are just going to stop the script and return it because we're not going to scale the scroll bar. We only want to do it for [music] mobile or tablet devices. So, if we can run the script, then we come down here and loop through every scrolling frame in the player GUI. So, player GUI, get descendants. And so,
>
> `[12:17]` just checking if that descendant is a scrolling frame, >> [music] >> and if it is, then we set the scrolling frame's scroll bar thickness. And so, how we are determining that is we are [music] getting the parent of the scrolling frame. >> [music] >> We're getting the scrolling frame parent's width, which is absolute size.x, so the width of the scrolling frame's parent. [music] And we're multiplying it by the bar size.scale, which is 0.02. So, we're multiplying the width of it by 0.02 up here, which is what the bar size scale [music] is. So, for example, 500 pixels would then become a 10-pixel scroll bar, and 1,000 pixels would become a 20-pixel scroll bar. [music] Now, here we are adding the offset, but this isn't doing anything because our offset here is zero. So, let's go ahead. I already have this pulled up. Let's go to iPhone 14 Pro. So, see the size here. If we were to play test this, now,
>
> `[13:19]` [music] as you can see, it looks very, very clean and consistent. We can try it out on multiple devices. And it looks fine and good on every device. So, there we [music] go. There is our auto scrolling frame bar thickness, and something [music] that can definitely help you guys in your game. So, there we go.
>
> **[13:43] Hologram (3D ProximityPrompt)**
>
> `[13:44]` Okay, guys. So, the next module I will be showing you guys is hologram by Lightning Game 27. Now, this is a cool proximity prompt customizer >> [music] >> that basically allows you to just upgrade your proximity prompts and to a whole 'nother level, and basically make it look like something from Detroit: Become Human. So, >> [music] >> here I have the hologram module, which all of these things that I'm showing you guys, I will have something in the description [music] for. So, here's the hologram module, and here is the prompt template we have here, which is the basic one it comes with. >> [music] >> So, to set this up, I have a part here, and I have a proximity prompt in it, and I have a tag of proximity prompt, which you can have, but you don't necessarily have to have, and I will go over that in the script. But, the main thing you do need is the custom prompt. So, here in the style, you want to set the style from default to custom, and then you're pretty much good to go. So, then
>
> `[14:44]` in our local script, I got the hologram module here, which is just in the workspace right now, and I got the prompt here that I have in this part. So, what you're probably going to do in every game >> [music] >> is initialize all of them. So, in this one local script, I'm going to say hologram, >> [music] >> and you can make a new one just by saying new, but I'm going to initialize all of them globally. So, I'm not going to check for a tag, which you can, and then I'm going to have a show beam set to true. So, now, this will initialize all the proximity prompts in my game, and I don't have to add any additional tags if I don't want to. And show beam is just another cool effect to add on to it. So, if I were to play test this right now, then [music] this one will have a cool prompt, like you can see here, and we have a beam effect onto that. [music] But, there is a whole bunch of things we can customize in this module. So, what I have here is everything we can customize with our prompt. So, let's go ahead and
>
> `[15:44]` change some of these things. So, first of all, let's change the primary color. So, we can say prompt or we can say hologram . holograms, and then our prompt. We are then going to say set primary color. Well, first, I actually am going to wrap this in a variable just to make it easier on myself. So, some hologram, and so, then we have it, and then we can say some hologram, and we're just going to set the primary color or color like that, and then we are just going to set a color. So, let's set it to a red. So, now, if we were to play test this game again, then as you can see, that outside one is red. Now, some things I have changed already is the hold duration, which you can automatically just set in the proximity prompt, and I did set the line of sight, um just so it makes it easier to interact with. But, as you can see, as we update
>
> `[16:45]` it, it changes the size for us. So, [music] there we can update some of the colors. That's one thing. Another thing we can do, if we look here, is set the offset. We can show the beam. Another cool thing we can do is set it so it's always on top if we really wanted to, so that it just appears on top, so we can see it clearly. Another cool thing we can do is use set billboard active, which basically makes it behave like a regular proximity prompt. So, let's say some hologram, set billboard active, and we're going to set it to true. So, then this should behave like an actual prompt, and there we go, it follows with our camera. Now, as you can see, I should set always on top, so then we can see it clearly, which I will do. We can play test again. Then, as we can see, now it is on top of the part, and we don't have to worry about that. So, another cool thing we can do with that. And then there's set dynamic update, dynamically updates the UI, and then we can set certain sides to be disabled if we don't want them to appear. So, very
>
> `[17:47]` customizable, very cool. We even have [music] a custom game for this, as we can see here. So, if we go ahead and play test this, this shows off all the features in the game. So, a door that opens using the prompts, like the billboard GUI, always on top, and then even when the hold duration set to zero, there's an animation. And if we come over here, it works with tilted parts, the custom designs, offsets, and then we can even have multiple prompts like this. And then we have the dynamic UI, which moves with our camera. And if you guys want to know how this multiple one works, if you just don't want to look at the uncopylocked place that's in the description on the dev forum, then here we have these two prompts that are customized with the different >> [music] >> uh key binds, and then in the script, we just set the studs offset to be different. So, that is how that one is
>
> `[18:48]` done. But, once again, here is hologram, [music] the custom proximity prompts, very cool. Everything to get this module, and the place is in the description. So, go ahead and check it out.
>
> **[19:01] RbxUtil**
>
> `[19:01]` Now, another cool set of modules I think you guys could find really useful is Slightnick's Roblox Util set of modules. >> [music] >> Now, some of these things here I might cover in a future video, like quaternions. But, if you take a look at some of the things here, these could be really useful. For example, there is this module loader with different functionality, input classes, which I've looked into, that could be useful. There's this enum list where you can create custom enums that not make your own enums very useful. There is serialization, deserialization, shake module, spring, [music] there is table utilities, timer, tree, trove, type remote, and overall, I think this is very cool, and I think you guys should go check out some of these modules cuz I just had to include some of these in here or this whole thing in here just because I think it was really cool and I really like some of these modules. So, go ahead and check this out
>
> `[20:03]` as well.
>
> **[20:06] Stewiepfing Modules :)**
>
> `[20:06]` Now guys, the last thing I want to say for this video and want to cover is my own modules. I know it might sound weird, but I do think you guys could find a lot of value. If you don't know my YouTube channel, looking at some of my videos of already covering these modules and modules that I have made in my effects series. So, you can find them all over my channel and some examples are the pet hatching system grid display, the splines. Oh, I have one for a spline. I have [music] a void module and everything else on my module on my channel that includes my effects series. So, a little plug, but I you know, I would heavily recommend go check those out.
>
> **[20:46] Extra (Octree, Packet, Topbar Plus)**
>
> `[20:46]` And some other modules that you might find useful that I didn't go over in this video, but they were heavily considered because I tried to lean more on the underrated side. That is spring, octree, Sierra, packet, made and a few others. Now, there's already some full videos on these topics. Again, spring was in the slight neck uh one of the spring modules was in the Roblox util, but some of these [music] already have whole videos on them, so that's why I didn't cover all of these and I lean more towards the underrated side, but those are some other module ideas that are also very useful as well.
>
> **[21:24] Outro**
>
> `[21:25]` But yeah guys, this was today's video. If you guys did learn something from this video or you guys enjoyed this video, please hit the like button and subscribe button. I will see you guys in the next video and peace.
