> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Slash VFX with Beams, Meshes and Debris"
tags: [source/youtube, lesson/video, art-assets, deep-dive]
original_title: "How to Make Slash VFX | Roblox Studio"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=zlKdwujvP2A
date: 2026-04-04
duration: "58:09"
duration_seconds: 3489
video_id: "zlKdwujvP2A"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "nearly hour-long build of a wind-breathing sword slash: particle slash, curved beam layers, animation-synced script, ground effects, neon wind meshes, impact highlight, rock debris and the final sword trail"
---

# Slash VFX with Beams, Meshes and Debris

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=zlKdwujvP2A) · 2026-04-04 · 58:09

![[Twist_VFX-zlKdwujvP2A-01.jpg|320]]

## Summary

A complete stylized slash. It starts with a particle crescent and ZOffset layering (offsets only need to differ by 0.001), then contrast layers in darker greens. Beams follow, with one Attachment pair per beam for organisation, jagged textures and CurveSize for the arc. VFX Forge helps scale widths (Shift+R to toggle). He syncs the effect to a scythe animation in a separate script: on the swing frame, loop the part's descendants, `Emit` each ParticleEmitter by its EmitCount attribute, and tween beam widths from an InitialSize attribute to 0. Then come flat ground effects and shockwaves, ground wind meshes (Neon material, tweened with Circular easing), a Highlight impact on hit, rock debris emitted with negative acceleration and drag, and a final beam-based sword trail tweened up to width 25.

## Key steps

1. Make the slash crescent with flat particles at short lifetimes (0.4 to 0.6). Layer copies with slightly different ZOffsets (0.001 apart is enough) and darker tints for contrast.
2. Add beams: one Attachment pair per beam, jagged textures, and CurveSize0 and CurveSize1 to bend them along the swing. Make the tail wider than the head.
3. Give every emitter an EmitCount attribute and every beam an InitialSize attribute so one script can play any effect.
4. Find the frame where the animation actually swings (an animation event or marker) and fire the effect there. Tween beams from InitialSize to 0 with a Linear TweenInfo over the beam duration.
5. Ground: flat shockwave particles with Linear size and wind meshes on Neon, tweened outward with `Enum.EasingStyle.Circular`.
6. Impact and debris: a short Highlight flash on the target, plus small rock particles with high speed, Drag around 7 and negative acceleration so they burst and settle.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter:Emit`
- `ParticleEmitter.ZOffset / Drag / Acceleration`
- `Beam.CurveSize0 / CurveSize1`
- `Beam.Width0 / Width1`
- `Attachment`
- `AnimationTrack:GetMarkerReachedSignal`
- `TweenInfo.new`
- `Enum.EasingStyle.Circular / Linear`
- `Highlight`
- `Enum.Material.Neon`
- `Instance:GetAttribute`

## Gotchas

- Mirroring an effect by rotating 180° doesn't flip every emitter. Some must be flipped by hand.
- Too many big overlapping layers clip through each other. It hides at full speed, but check it slowed down.
- Highlight has a per-scene limit and its outline can't get thicker. Use it briefly for impact frames.
- Time the effect off an animation marker, not a hard-coded `task.wait`, so it stays in sync if the animation speed changes.

## Example (original Luau, not the creator's code)

```lua
-- Fire a slash effect on an animation marker named "Slash"
local TweenService = game:GetService("TweenService")

local function playSlash(fx: Instance)
	for _, obj in fx:GetDescendants() do
		if obj:IsA("ParticleEmitter") then
			obj:Emit(obj:GetAttribute("EmitCount") or 8)
		elseif obj:IsA("Beam") then
			local size = obj:GetAttribute("InitialSize") or 4
			obj.Width0, obj.Width1 = size, size * 1.5
			TweenService:Create(obj, TweenInfo.new(0.25, Enum.EasingStyle.Linear),
				{ Width0 = 0, Width1 = 0 }):Play()
		end
	end
end

local function hookTrack(track: AnimationTrack, fx: Instance)
	track:GetMarkerReachedSignal("Slash"):Connect(function()
		playSlash(fx)
	end)
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=zlKdwujvP2A&t=0s) Intro
- [0:13](https://www.youtube.com/watch?v=zlKdwujvP2A&t=13s) Basic Slash
- [9:48](https://www.youtube.com/watch?v=zlKdwujvP2A&t=588s) Beams
- [26:02](https://www.youtube.com/watch?v=zlKdwujvP2A&t=1562s) Scripting Animation Events
- [35:36](https://www.youtube.com/watch?v=zlKdwujvP2A&t=2136s) Ground Effects
- [39:55](https://www.youtube.com/watch?v=zlKdwujvP2A&t=2395s) Ground Meshes
- [41:42](https://www.youtube.com/watch?v=zlKdwujvP2A&t=2502s) Highlight/Impact
- [46:16](https://www.youtube.com/watch?v=zlKdwujvP2A&t=2776s) Debris
- [52:12](https://www.youtube.com/watch?v=zlKdwujvP2A&t=3132s) Final Sword Effect

## Keyframes

_Frames from the video (metadata stripped)._

**[0:21](https://www.youtube.com/watch?v=zlKdwujvP2A&t=21s)**

![[Twist_VFX-zlKdwujvP2A-01.jpg]]

**[9:56](https://www.youtube.com/watch?v=zlKdwujvP2A&t=596s)**

![[Twist_VFX-zlKdwujvP2A-02.jpg]]

**[21:48](https://www.youtube.com/watch?v=zlKdwujvP2A&t=1308s)**

![[Twist_VFX-zlKdwujvP2A-03.jpg]]

**[40:03](https://www.youtube.com/watch?v=zlKdwujvP2A&t=2403s)**

![[Twist_VFX-zlKdwujvP2A-04.jpg]]

**[52:20](https://www.youtube.com/watch?v=zlKdwujvP2A&t=3140s)**

![[Twist_VFX-zlKdwujvP2A-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - Simple Beam Effect]]
- [[YouTube - Twist_VFX - Lightning Strike Effect]]
- [[YouTube - Twist_VFX - Stylized Explosion VFX]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Animation

**In the vault:**

- Beams
- ParticleEmitters
- Particle ZOffset
- Guide - Beam and Trail VFX
- TikTok - lihfolk - Slash VFX in One Minute
- Art - VFX and Particle Recipes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Welcome back everybody. Today I'm going to be showing you how to make this wind breathing slash in Roblox Studio. Today I thought I'd step it up a bit. We're going to use some beams, we're going to do some meshes. I have a bit of coding, so I hope we are able to learn something. And let's get into it. All
>
> **[0:13] Basic Slash**
>
> `[0:13]` right, so I get my part in, put my attachment in it, and then we'll just throw particle in it. For slashes I do a lifetime of like 0.2 0.3. It's probably not a huge deal. We're going to do 0.3. Uh set your speed to 0.001. We need this to face perpendicular and if your speed is zero, it'll just disappear. So, set that to 0.01. If you have a plugin like me, just change that to one, your uh emit count. Cuz then when we actually code it, it'll make this a lot easier. If you don't have a plugin, just add an attribute right here. You can go up. That's wrong. Just set it to number name it whatever. If you're trying to follow along with me, just name it the same thing. This will set So, we just when we run the code, it'll tell it how many of this particle to emit once. Light influence to zero, I don't want that up. Size we'll probably have to mess with. I'll put it like five for now. And then I'm just going to try and find a slash texture. I'm kind of going to go for
>
> `[1:14]` something like sharp and broken up cuz that kind of fits the theme of what I'm doing. If you're doing something different, you're going to want to change it, but if you have a plugin like me, like Sonido Visuals, which I'd get by the way if you don't have it already, there are a bunch of slashes here. So, you shouldn't have a problem finding what you need. Um this one might work to start out. I'm going to Actually, I'm just going to turn this off. Uh I'm going to loop emit this. If you have this plugin, it's pretty easy to follow along. If you have VFX Suite, I think it's the same thing. I'm going to set my color to like a dark green. I'm going to do my base color first. And then we'll build on top of it. Rotation speed, we'll just up this a bit. This will make it rotate further over the lifetime. I think that's backwards. Um -190 -180 Good enough. There we go. Slash. I'm actually just going to up this now cuz I can already see it's too small. And then I might find a second one.
>
> `[2:15]` This might be good. This one's got a nice little line in the middle of it. Yeah, it's just too small. And I might make it black since it's pretty tiny. And we're going to layer this under Z offset doesn't have to be that high cuz we're only layering textures below and above each other. So they just have to differ by 1/1000. So I could even do something like this. If you're not trying to layer an effect over a character or the ground or something, you really don't need this turned that high at all. And this is sticking out a bit at the end. Something I like to do sometimes, if you have a plugin like this, you can just retime it. So I'll cut it in half for now and then later we can just double it again to speed it back up. But this actually lets me see what's going on cuz my lifetime's so small. So this is my black one. Going to rotate it. I don't actually know how far. That's the wrong direction. I don't actually know if I like the black. We'll probably make it a darker green but not like pitch black. And I'm realizing this texture kind of just disappears at the end. It doesn't fade as well as I'd like it to. It might not
>
> `[3:16]` matter actually once we speed this up again, but I might do transparency fade just on this one. So even something slight like this is better. And make sure you actually add another point. Cuz if you were to just slide the end up, it's going to start disappearing immediately, which we don't want. So we're going to try and leave it at zero transparency and delay it a bit. Now I'm going to try and find a smaller one that I can make glow with a brighter green and then we can duplicate it and rotate it a bit to just give it some texture, which this one's actually perfect, I think. Uh we're going to have to up that a lot. Shade of green It not actually be that great. I think I want more yellow. So, this is backwards. So, instead of a mid from the top, we're going to go bottom. And now you can see the texture is facing that direction. So, rotation speed, we want that to be way up cuz I don't think this texture spins at all. Nope, it doesn't. So, that's probably too small still. And I think this is how many degrees it
>
> `[4:17]` turns per second. So, if you have a low lifetime like me, you're going to want to turn this way above 360. And I'm going to flip that. And we'll size it up a bit and we'll layer it over. Maybe if I size it Yeah, it doesn't look that bad on the outside. It is not going far enough though. So, we're going to tone this down a bit, maybe 130. 120, my rotation speed's too high now. Kind of just have to play with the rotation values until it works. Sometimes the getting directions correct is a little bit annoying. My up that again. And now I'm going to add a second one in here and I'm just going to make it a bit smaller and rotate slightly further back towards the tail end of it. So, let's see, like that maybe. There we go. Uh we'll probably make it darker. We don't want this one to be as noticeable. But, I want to try and give this some
>
> `[5:17]` contrast. We could also do some more yellow. Like a lime green, that's probably too much. Something like this maybe. Let's do a negative point one on this one. In Demon Slayer, you can see the green kind of just has like super bright yellowish spots in them. So, I think I'm going to try and layer these together, but I don't want it to be super noticeable. Like this and then I'll probably have to turn the brightness down just slightly. That looks dumb. We're not going to do that. I think I'm going to find another texture here. Don't be afraid to just like spam {slash} textures cuz you're only emitting one and it does introduce some lag to have to loop through a bunch of these, but it's to my knowledge not horrible. I mean, don't go crazy, but it's fine if you use multiple textures. Slashes are very hard to get right when you only use a couple. I mean, if you make your own
>
> `[6:19]` textures, you could probably do it really easily cuz do you have a lot more, you know, flexibility with that. But we're going to use pre-made textures for this. Um this one might work. I don't know. This one's kind of weird. Okay. Um that's not actually horrible. It's kind of nice. Gives it a little bit of a noisy texture. We'll leave it for now. See, this one's kind of got a sharp edge to it. It might look dumb, but we can try it. Uh we're going to have to flip that cuz it's going backwards. Wherever bottom is. Uh I think it rotates on its own, so we probably don't need 180. That's too far actually, but oh that's rotation speed, too. This might not look too horrible if we just put it out and then do this. Just make it transparent. Sometimes it's nice to have like pretty transparent textures under there. It kind of adds a little glowish look to it. It's not really glow, but you get what I mean. I might also add this
>
> `[7:19]` texture in here. See if we can get another small little super bright area. Um I don't know where it is. It's way on the outside. We'll do like 30. I want to crank this way up for a second. We'll lower that. That's actually a really nice texture. I don't think I've ever used that. I might actually want multiple of these, So, I'm going to go here. I'm going to up my mid count. And again, you can just come down here and change the number if you don't have a plug-in. And then I'm going to randomize the size. Let's just try like 1.5. It might be a bit much. It's not horrible. Five might have been too many for this though. And I'm going to randomize my rotation. Let's say like 30-ish. Should be 210. 30's too much. Maybe just 10. Let's try that.
>
> `[8:19]` Not too bad. I might make it bigger though. See, that's kind of nice. I might add another one to make it go a lot slower so it lags behind a bit. For now, I'm just trying to get it to rotate. Just slightly but not too much. Okay, that's fine actually. Then I'm going to keep it on this tail end here. I might do -40 to like -120. Maybe that might be Eh, no, that's kind of nice. Let's see what it looks like actually at speed now. Something about it looks off. And I'm not sure what. Could just transparency fade everything? Like this. We'll just try it. It's easy enough to undo it if it looks dumb. Okay, well, it's kind of hard to see when this super bright one's just not transparent at all. Okay, we're going to mess with all the other ones.
>
> `[9:23]` Go up, pulse at .6. I might move back to .5. Uh with the dot there. So, now they'll start disappearing slightly sooner. We'll up this. And that doesn't look that bad. Okay, so I'll put this back now. We kind of got a main slash. We don't need to fine-tune it as much.
>
> **[9:48] Beams**
>
> `[9:49]` So I'm thinking now I might actually just add some beams. So I'm going to I'm going to stop looping that and then I'm just going to emit this just so we can see the actual shape of it. And then I had a texture somewhere. This was all I recorded this before we ended up really bad and the slash just looked like garbage. So I'm redoing it. I will add another attachment just for organization purposes. We're adding an attachment. >> [snorts] >> And then what I'm going to do, I'm going to move this out to one end. We'll just call it nine. It might not be a bad idea for it to stick a bit out actually. Say 9.5. And we'll go I'm bad at math. What is it? -19 the opposite direction? So it matches. And now we're going to add a beam in. I'll put the texture I had. And this texture will be open sourced. I'm going to give this whole file away for free in my server. So if you want it, just go get it.
>
> `[10:50]` It's a texture I made. It's not amazing, but it works. So I'm going to use it. And now attachment one or attachment zero, just put it in one of them. Do this to the other one. We want our speed to be zero. We're going to re-enable that so it re-centers it. And then curve size. You want your curve size to make a perfect circle. It's going to be your diameter divided by 1 and 1/2 or just times 2/3. Doesn't matter. It's 12.6 repeating. Okay, that's not what I said at all. 12.6 repeating. And now we're going to have to rotate this so it actually goes out. We're going 90 degrees. And now it'll be a perfect semicircle. And we could just duplicate this and go the other side if you're trying to make something with a circle. We're going to go I'm going to go zero on the tail end and just make the end really big. That's all right. Face camera, we want
>
> `[11:50]` that on. Just so I can view it from any angle cuz if you look at it from the top, it'll just go flat and that's weird. Segments, I'll probably turn that up a bit. 50s might be a bit high but it will work. Oh yeah, this is another issue our blocks has. The rendering for beams is really horrible. Did you You can see the tail end through one end of it. It only works on one side. I don't think there's a way around this but with quick things like slashes, it's not a huge deal. So now I'm going to copy this whole thing and I'm just going to add a bunch of these to make it broken up. I know we have some textures I don't know why I said we. I know they have some textures in this plugin that have like more jagged edges like this one that probably work real well with a beam. I'll probably go like five. I think I'll turn the end up so you can actually see that. Maybe zero on the front end. Then we'll just make the tail end a bit bigger. I'm going to do light
>
> `[12:50]` emission cuz this has some black in it and I don't like that. I'll probably just make this That That just looks dumb now. What if you just put this whole thing black and put it behind it? It kind of works. I don't like this black at the end. So I'm going to Well, I'm going to lower this first cuz that's real high. >> [snorts] >> And then I'm kind of just going to drag this transparency up and that kind of fixes it. It's not a huge deal. And I don't want this to stick out at the end. So, I'm going to we'll just move this up. Move this down to random point. Then I'm going to take this and add another one. So, that will completely cut off this area from showing at all. And now it looks fine. Keep in mind you can sit here and fine-tune this forever, but it's going to move so fast you're not really going to see. So, it's not a huge deal. Then I might duplicate this again.
>
> `[13:53]` I'll see if I can find a different texture like this one. I actually use for a lot of beam slashes. It works well if you just cut the ends off with transparency. I might turn that up. 10 was real overkill actually. I think I'm going to make this a darker green. .1 maybe. That's all right. Again, we'll just cut off this front part. Cut off the end. And I don't really want any of this. So, I'm just going to drag that till like here. Now, it's kind of hard to see where the dots are. And I'll put it over the black, but behind our main one. So, .05. And I probably want this up cuz now it's just getting cut off and that just looks stupid. Can add some brightness to this. Three doesn't really ruin it. So, now I'm going to duplicate this. We're going to cut these out. I don't really want these. I'll put them on the main slash.
>
> `[14:55]` Speaking of it, I should probably just make this whole thing bigger. Uh that didn't work. >> [snorts] >> We'll go If you have VFX Forge, this is really easy. You can just multiply the width values of all of it. And now my life is going to be a lot easier if I add an attachment for every beam. So, I don't have to duplicate and try and find which two are what. Just keep it under one. Duplicate that. Move it up. Get rid of these two. >> [snorts] >> And now I'm going to lower this again. I'm just going to add a bunch more just trailing around it. If you've played the Hinokami Chronicles games, you've probably seen they do this with a lot of their slashes. They'll layer a bunch of beams. I'm not sure if they call it beams and I assume they use Unreal Engine. That's what it's called in a Roblox and and it looks the same, so that's what I'm going to call it. I'm just going to make a random shape here.
>
> `[15:56]` And that's not horrible, actually. So, that's fine. I'll probably add a shorter one on the front. This one I'm not going to make a perfect circle, so I'm going to have to mess with the width values a bit. I'm going to move this up to like here. And we're going to want to rotate it towards just the curve. Oh, do the same for this. Probably not a huge deal. And then yeah, you can see our width is way too high. Or our curve size. Well, let's try 55, maybe. Uh Yeah, that worked pretty well. I didn't think it worked first try. Sometimes you just got to play around with those values until it doesn't look stupid. But, that's fine. And then I'll just duplicate it and add another one down here. And I'll probably change this. We don't want our sizes to all be
>
> `[16:57]` exactly the same. I mean, like I said, that it's going to go really quick, so it probably doesn't actually matter. I'm just picky about some stuff like this. Just do whatever you want, man. Uh maybe we'll move this down. I might move these two outward just slightly. There we go. That's fine. Now, I'll probably duplicate them. Okay, where'd they go? And I'll move these inside, too. Cuz that kind of works. And you'll see they clip through each other a lot. Uh it's not going to be that huge of a deal once we actually play it, just cuz you know, it's going to move so fast you're not even going to see. I'm going to turn this off now that I actually have my size correct. That was if you have VFX Forge, just shift R by the way to enable. And I think pressing R just emits once. It's really not that horrible, actually. I might add some tiny ones trailing behind and like to the top. You kind of want it to like break away and get
>
> `[17:58]` thinner as you get away from this main slash. Again, we'll just take this, duplicate it, move it back. We're going to move this way out. Like here. Then I'll make this one tiny tiny. Go like that. Again, I kind of just rotate it until it's tangent to the curve. It's probably not a huge deal. And that kind of works. I might want to move it more in. There we go. And I might make these glow a bit more, just cuz they're off to the side. And I'll make it a lot smaller. Like that. I'll probably make it slightly bigger. And we're just going to throw these around. So, we'll put one like way out here, I guess. Well, I don't know if I want to rotate it.
>
> `[18:58]` Move it down. Maybe a tiny bit. There we go. Back there. Um Actually, that's This one is not facing correct way. My texture's also just weird. It like kind of I mean, you can kind of see it on this big one. It kind of bends. I just messed up when I made it. Uh curve size will probably go down a lot. Uh two's way too extreme. Five here, maybe. Good enough. And then I'll put a couple up here at the front. Um We'll move these way up.
>
> `[20:04]` I'm kind of just focusing on this front one cuz if you try and duplicate two at the same time, it's going to be real hard to get them to line up. >> [snorts] >> And then I'll just move this slightly. Whatever, good enough. It's not perfect, but it works. I might actually move this one in. That's not even the right one. Move it to the inside. Here we go. That's probably more beams than you're actually going to want to use, but this is just for a tutorial, so I'm just messing around with it. I assume in actual game this would introduce a decent amount of lag. I know I said I'd throw them all under an attachment just for organization, but if we code this, we're actually going to want them all under one because we're going to want to rotate this attachment, and then I'll just turn the whole thing. It's a lot more complicated to try and rotate all of these separately around your you know, pivot point. So, just put them under one. Then we can very easily just change
>
> `[21:04]` this. Don't actually like this one in the front. We're just going to get that out of here. Some of them emit this back again. Cuz now I'm going to try and just add some random like miscellaneous particles to it. And I think I'm going to size this up actually cuz now our beams are way too big. Good enough. And I might end up making some of these smaller ones a bit bigger start slash is thinner. So now I'm going to group this. Let's call this Okay, why is caps on? Call this slash group it. Doesn't matter what you name it. Now I'm going to add another part in here. Just duplicate it cuz that's easy. >> [snorts] >> I'll just name this slight VFX or something. Just whatever. And now we're going to just add parts along the slash and then we're going to emit particles out of it to add little specs. Keep in mind our slash is
>
> `[22:05]` going to start more back here. For now the beams are just sitting up front. So probably do something like this. Move this in to match this a bit more. We'll duplicate that again. Um rotate it slightly. I do like three to five of these. Uh we're going to make these transparent cuz we don't want that in our face. And we're just going to add a particle in here. Our lifetime we probably don't want too high compared to the actual slash. I do like 0.4 0.6. And then I'll put my size. Actually I'm not going to put that down. I'm going to if you have a plugin for this show paths. If not you'll just have to mess with it. We're going to change That's front so we want back. We're going to make it go in the direction of the slash. And then I like to block it to the part and then change our acceleration. Which I think that's the wrong axis.
>
> `[23:07]` 10's probably too much. I'm just trying to play with the numbers so we see the direction. Like that. And that'll occur a little bit. Doesn't really fit the theme, but I'll probably add some little specs just around. Actually, I think a star would work better. Where's a star? Something like this maybe. That's all right, I guess. And I'm going to I did this in the explosion video if you watched it. I'm just going to make these sparkle a little bit by just adding some random bumps in here. And the lifetime's actually super short, so I think you only need two bumps. Going to move this up a bit. I always make this last one just a bit longer. That's kind of just personal preference, I guess, but it gives it a nice little fade out. And this is too big. So I'm just going to There we go, like that. Randomize rotation a bit.
>
> `[24:08]` And I'm not liking this texture at all. Something like this is a bit better. It has a bit of a shape to it, but you can still see it looks like a dot. Um emit count, we can stick with like five for now. And now I'm actually going to loop emit the entire model. And actually, since these are flashing, I'm going to put the lifetime in a much wider range. Could also just add some specs cuz that's always easy. Uh size for these, I just keep them constant. Five's probably too high. Two, maybe three. Good enough. We'll do transparency fade out. And normally, I'm real religious about like fading in. If you're doing a slash, it kind of just helps it to give impact if it just appears out of nowhere. I lied. I think I do want these to fade in.
>
> `[25:10]` Just a little bit. Uh three. We'll probably move this up just slightly, so we have a wider window where it's actually glowing. And five is probably too many cuz they're so big. I think I'm going to move these out, actually, cuz now our beams are getting covered up. And my shape is real weird, actually. I'm now realizing. So, I'm going to move this out. So, it fits the curve a bit better. Probably move these two slightly over. There we go. It's a bit better of a curve now. And now that one's way off, though. They are pretty short, though. So, I don't know if I'm going to raise that. Raise that up a bit. Cuz our beams are real big now. So, now
>
> **[26:02] Scripting Animation Events**
>
> `[26:03]` I'm actually sync this up with the animation. Uh we're first of all going to find where the actual slash is. There's the first one. This is a scythe animation, by the way. So, the sword doesn't really line up perfectly. But, it'll look fine when we actually play it. So, I find like the first frame or two they actually start swinging. And that's when I try to play it. I kind of just write my stuff in a separate script. You can write in Moon Animator, but it doesn't have like the auto fill or it's I don't even know what to say. It's just horrible. So, first, uh I'm going to probably define my part just as whatever. That's the wrong one. 1 / 1 And then we're going to want to rotate our beam slider, remember? So, we're going to take local beam slash equals part dot What was it? slash beam slash
>
> `[27:08]` There we go. So, now we got a variable for our model and this beam slash attachment. So, we're going to do four IVN Nope, that's the wrong one. And for get descendants do I'm not really going to explain the code too much cuz I'm not a scripter and I do not know to teach this stuff. Try and follow along, I guess. So, this is going to loop through you know for that's just like that's the index. That'll just count by one. So, for V is our variable for everything in this part, it's going to loop through. If it's a particle it'll emit it. And then the actual amount it's emitting is our emit count attribute that we set earlier. So, that'll play our slash particles in the like the effects around it. Now, we're going to need something to actually play the beam slash. So, first of all, I messed up.
>
> `[28:10]` Yep, define our tween service. I'm actually going to go through and I'm going to add an attribute for all these. We're going to want an initial size attribute. That'll make it a lot easier to play at the start and it'll let us loop it. So, that's all of them. We'll add another tag and attribute for a number. We'll do width zero and width one. Width one number, yep. And then we're just going to go through these and change our values. These are all the same. We can set our zero to three. Zero's five here. Okay, I'm not going to explain all of them cuz you get it, but to set these two these values 0 4 again. We're going to loop through. If it's a beam, then we're going to set We initially want the size to be our attributes. So, we're going to say v.width 0 = v.getattribute width 0.
>
> `[29:14]` And because we're going to tween it to go down, we're going to want our beam to start bigger than this value because it's immediately going to start shrinking. So, it's going to look a lot smaller when you actually play it. So, I don't even know what to call this. I'm just adding variables in case you guys don't know the script very well. It'll make it very easy to just change one number. So, this will just multiply it by our multiplier. We'll set this to like 0.25-ish, I guess. The AI knows, bro. So, now we're going to set up tween info = tween info.new beam duration linear good. And then we're going to tween it. Set the width to zero. I don't know why it's trying to make two separate ones. Only comes to zero. I'm just going to
>
> `[30:15]` play it. So, this little function here It's not really function, but this loop is going to go through. It's going to put all the beam sizes at the initial value it should be, and then it'll tween it down to zero, so it'll fade out. So, now we're going to go and actually rotate this thing. So, our initial CFrame is zero. I think. Yeah, it doesn't change. So, we're going to set beam slash.cframe. We're going to start this back. Cuz our slash doesn't start here, it starts back here. So, we're just going to rotate this. I guess about 90. Just copy that. Equals Oh, brother. CFrame.new that. So, that'll set it back. And then once again, we're going to tween it. I don't really want to use the AI for this one cuz it's going off on a tangent now. Actually,
>
> `[31:16]` that's not too far off. Uh let's see. It was the Y value that changed. So, we're going to do like 175. I don't do 180 cuz sometimes it'll just rotate backwards and then it looks stupid. So, I try to leave it a bit under. Missing something. I just don't know what. Oh, cuz there's no V, idiot. Beam slash is what we're tweening. Okay. Yeah, it's so I'm stupid. I'm going to do that. We don't need that in there. We want to use this for everything. If it's inside the loop, then things outside the loop won't be able to access it. So, put that up here. So, that should tween it. So, now it's going to rotate. Think that's everything. It's a very simple script. We're going to first of all actually line this up. We could code it if we were going to actually use this for something. To like go to the player's position, rotate itself. Uh we're just showcasing it, so there's no point. It's a bit flatter than that. We'll set it like that, maybe. Okay,
>
> `[32:18]` yeah. So, this is a fun problem with Roblox Studio. If you flip it like uh particles that are facing perpendicular, if you flip them, I don't even know what axis, but if you flip them 180° in some direction, it'll break sometimes. So, we'll just go rotation 180, flip it back over and We're not going to select the beams. We're just going to select the particles in here. Flip it and It doesn't work. Okay, it flipped some of them but not all of them. Which is interesting. So, we're going to get to go through and manually flip all the ones that flipped. There we go. Now it works. So, we're going to I think I already copied this. I don't even know though. We'll paste this in. And now bang. We'll do our slash and my beams are not working. There's no error, which means I've just messed something up. Feed that with zero. Oh, I never set the Okay.
>
> `[33:18]` See all the people who know how to code are laughing at me right now. I never set my width one. It only changed one side of it. Cool. I really don't like these actually. Now that I think about it. I might just set this to zero and see how it looks without it. It's a lot better. I just wanted to show you how to do it at least. The texture or the particles don't really work for this type of slash. We're going to duplicate this. We'll just call it two. Again, this would be a horrible way to do if this is for a real game, but it's just for us. Now we'll move this down. Okay. Try and match it here. And our orientation's flipped, so we're going to just keep moving it until it flips over. Keep it mostly flat. And that should
>
> `[34:20]` probably work actually. Okay, I will stop emitting this. We'll just paste the same thing in here, but change the one to two. Cuz the way we coded it, it'll you know, move everything relative to itself. And that's good enough, brothers. Except it's not lined up. >> [laughter and gasps] >> Bah. Our slash should be way back here. And I think this one's also off. Yeah, maybe I should change it so it's more relative to this pose than the other one. Cuz he jumps there pretty quick. I don't like this and I don't know why. I think my beams just aren't rotating far enough, so it feels weird. So, I think I'm going to do this a second time once it's done. Test away. Uh
>
> `[35:24]` I'll just put that in a function. I'll just rotate it a second time. Probably not the full rotation. We'll do like a quarter of it. Maybe.
>
> **[35:36] Ground Effects**
>
> `[35:36]` Actually, it's not playing again because I put the size to zero. Our duration for this matches the duration for the size tween, which means this has to go faster than our size. I don't know if you can tell, but I'm not a scripter, so I'm kind of just BSing my way through this. There we go. I like that a lot better than whatever was going on before. Uh we got a main slash done now. So, I think I will add some little ground effects. All right, so an easy thing we could do with the ground, we could very easily add under here. Part, not particle. Uh we're going to move this. Now, we're just going to put our ground effect uh on the ground. Probably want to size that. Okay, this thing's just in the way. I don't know what I'm doing, man. Size it just slightly Doesn't matter that much. Uh add an attachment and then we'll put some wind particles under it. So, I'm going to do transparency way up.
>
> `[36:39]` I always put my light emission on just cuz some wind textures have like black lines in them and I don't want them there. If you're going for like super stylized look, you could do it. I just prefer not to. Lifetime, um probably match it what our specs are going to be. Set that down. We'll put our spread angle up to like uh 25 is going to be a lot. But, we will stick with that. All right, size it up like 10 is going to be real strong. We'll do 15 with a size Yeah. I kind of like to slightly rotate wind just in opposite directions when it's like an like an impact or something. We'll put our Z offset up so it's not sticking through the ground. Set this to like seven maybe. I don't even know. And then I've said this a million times, but I always like putting multiple textures.
>
> `[37:40]` We'll put a shockwave that's flat and we'll emit one and we'll make this linear because shockwaves well, not really doing here. I kind of like shockwaves to be more linear. They probably don't need to be a perfect line, but I always like this more. So, we're going to do this so we can actually see how it's going to look. Yeah. It's not that bad. We're not going to rotate it. And now I'm going to add some just smoke and stuff. Uh we'll slightly Yeah, we'll extend it a a longer. Uh again, zero size for this one. I said 0.01 {point} 01. Doesn't really matter though cuz it's going to stay facing the camera, so zero should work. Then I'm going to try and find a more stylized texture. Which I know I had a good one that I found for another thing I made. This isn't the
>
> `[38:41]` one I'm thinking of, but I might have used this. Up that. I don't know if we need a transparency fade on this one. And I'm going to emit this as a disc, I think. Yep. Just so it stays confined in this space. Um that was supposed to be {point} 4. I knew something felt off. It's still too bright. I want this one to be like barely noticeable. Like that. And then I saw this one, we'll use this as well. Probably size this up. And not rotate it like that. It's way too small. We're going to scale this whole thing up. The nice thing about models is you can just scale the whole thing and everything will go up. Sometimes I do slightly realistic textures. You kind of just have to play around it cuz it's really easy to make it look stupid.
>
> `[39:41]` And this isn't a super realistic texture, but it's it'll give us a good bridge between the two, I suppose. And then we'll find something like this, which is actually realistic. We'll make this last a bit longer. Size this down probably. We don't need that many. All
>
> **[39:55] Ground Meshes**
>
> `[39:56]` right, so I don't feel like recoding the entire thing. I'm just going to add in this mesh script that I already made a while ago. Yeah, so this is for like ground wind meshes. I just made it very attribute based so I could just copy and paste this wherever I needed it. Uh if you're doing wind meshes, I put on neon just cuz it glows and it works with transparency very well. You can do it with other stuff. It's probably not that huge of a deal, but I like to do it. Uh I'm going to copy this so I actually have the mesh script in both of these. All right, so if you are going to download this from my server the way I have this set up, you can just So we'll throw that up. I set my size beforehand. And then I will copy that. I have an initial size somewhere. Size zero or no. Size zero is my initial. I want that at zero. Size one is my end size.
>
> `[40:56]` My end transparency will be one cuz we want to fade out. Probably point nine seven for neon parts you're going to have to put it real high. Duration um Let's do like five. The way I coded it, it's going to cut these down. It's going to be a tenth of this so this is actually point five and point five. It's I just ran into some errors while I was making it and I didn't feel like working around them. So now we got our mission here. Uh ground and then we'll throw that in this one. And we'll have to move it back down to the ground. So now we got some ground wind. It's not that good, but I just wanted to show you the process of making wind. I could also throw a highlight on them money.
>
> **[41:42] Highlight/Impact**
>
> `[41:42]` Does a slash. Yeah, let's do that. So we're going to add a highlight. Okay. Fill color we're just going to do like a green. Outline is not even going to be enabled so I don't care. We'll darken that up a bit. Fill transparency let's just see what we want it at. Point six probably. Let's set variable for our highlight. Uh TS create highlight info. Um, tween info. That's our longer one. Equals and what was it? .6? Yes. Actually, we're going to need I'll go go equals. We're going to do a circular easing style. This will make it I mean, you can find them on the dev forum. They have little
>
> `[42:44]` pictures. I'll throw them on screen, actually. Linear is obviously just a line. Circular is more like a sine graph, I think. It'll just round it out and look better. Uh, easing direction. Easing direction. Uh, probably doesn't actually matter. Uh, this will repeat it zero times and then it's going to flip it backwards. So, now I can set this to one and when I play this, it'll tween it to .6 and then go back. I'm not actually too sure. Yep. It didn't go backwards. Come on, man. Am I stupid? Oh. I am. It's the wrong info. Okay, it's way too quick, though. Um, beam duration will do divide by two. Two is a bit overkill. Okay, the highlight looks a bit weird. So, I'm going to add some like more flashes and impact to pair with it. So, we're going
>
> `[43:44]` to go back to our slash. We're going to mess with this a bit. Going to add an attachment. Uh, name doesn't matter that much, actually. We're going to move this way out here. That's probably fine. We're going to add a particle. And we're just going to add a little impact particle. So, I set my lifetime super low, like 0.05 is probably Oh, that's not lifetime. I'm stupid. 0.05 Change this to one, so it actually emits with our thing here. Uh light emission, up. It's going to grow and go transparent. Find us a decent star texture. That's not good. Actually, I think the brightness is just screwing it over. Yep. Never mind, that does work pretty well. Then sometimes I like to do impacts like add another one, but backwards. So, we'll size it down over the lifetime instead. It's not too noticeable, but
>
> `[44:45]` I always like it. And this is lasting too long. I feel like if you can make out the shape super well, it's generally lasting too long in my opinion. It should just be a flash of light, which I think that'll work. It doesn't have to be anything crazy. Impacts are super simple. Uh add this back in, and it was CFrame, so it should go to the correct spot automatically. What if I just throw it on the character instead? This might look stupid, it might work really well. My texture is also not helping. I could have picked a better one. Realizing now. Impacts, we'll get rid of that one just for now. And then we'll probably add another one with some squash. And randomize these rotations. I'm now realizing. Oh, brother. Oh, and I copied the entire slash. On my own, bro. That is what I'm trying to copy. There we go. That impact makes the highlight slightly
>
> `[45:47]` better. It's still not amazing, but it's better. Uh we could probably add I could try and just make a glow out of it. That might look dumb, though. I don't really do glows on slashes. And I don't know anybody that does. Um this one maybe. Your glow should start at the right size and we'll kind of just do this with it. It's way too bright.
>
> **[46:16] Debris**
>
> `[46:17]` Could be bigger. So, I think I'm going to add some like rocks or grass or something for some little debris effect here. Uh it is the next day. I added a tiny bit. As you can see, I just turned the effects back on for our slash and I duplicated one of the beams and moved it out slightly, but it's pretty much the same thing I had. Okay, so I'm going to duplicate just one of these randomly. It probably doesn't matter cuz none of them are close to what we're actually going to make. And we'll try rocks first. I personally kind of suck at debris, so we're going to see how this goes. I haven't done a lot of this. I think people actually do it from an attachment. Add one in there. Oh, where'd my other one go? Cool. So, now we're going to make this our rock. Speeds not good actually. We're going to set that to 90. Transparency back down. We're going to make these somewhat dark, so I wouldn't
>
> `[47:17]` do light emission. Might be too bright, but we'll mess with it in a second. Our size, we're going to want it to shrink over the lifetime. Oh. That's not what I meant to do. Like that. It emits on our angle. Um I'm going to do like -30 acceleration maybe. We might have to change that. And our lifetime's also not amazing. We'll like 0.5 to 1. Rocks should last a bit longer. We're also going to make them uh tiny. I might up the speed and do drag instead cuz I feel like it's going out really slowly. Do like five maybe? That might be a lot. Do like three. Yeah, this is kind of weird. I can't lie. I think I'm going to emit it from the side
>
> `[48:19]` and do like what? 4180 maybe? So now it doesn't emit on the top. It's just like a ring. So should go more out than up. I'm going to up the side or the speed again. Let's try and add some grass now. Or leaf maybe? I don't know. We'll have to just find some. So we're going to want this to be green again. Uh it doesn't really matter. I'll just pick a green color. It's already kind of dark, so that's fine. I'm size it up with my polygon instead so I don't have to drag the graph. I might make this go a bit further out like less envelope. Maybe one more size up. That might be too much. That's too much. Oh, this one. Oh, cuz the leaves plural so names. Okay. Do like point two maybe. This is a case where I'm not too confident in what I'm doing cuz I don't do like slash debris much.
>
> `[49:20]` So I'm going to go and find a reference video which I haven't done yet for all these tutorials. I know exactly who I'm going to go look for, too. Here he is. I love this man. All right, so we're going to look at some of this guy's stuff for reference. Uh this isn't I can't see his actual name on stream road. I'll find it. But he does a lot of slashes and they are very good. >> [snorts] >> See the kid doesn't even spam it, but it works. So maybe we'll do something more like that. Don't be afraid to use references, especially if you're just like practicing like I am. So I did notice his stuff went a lot quicker. So we'll up it to 100, put the drag at like seven maybe. There we go. That actually looks better already. And I'm probably going to emit less cuz I'm realizing I have a lot flying out. We might do a slightly brighter green. So
>
> `[50:22]` we're going to like point six maybe. Oh, no, point four. That's all right. I don't even like this texture actually. I might just swap it out for a single leaf. Yeah, that's a lot better. So yeah, like I said, don't be afraid to use references. That was a pretty good way to use them if you're just trying to like figure out how to do one specific thing. And it definitely helps if you know somebody who's already good at that that you can just look up. Like I know Roan is very good at slashes, so I always go to his stuff if I'm stuck. This is going pretty well. I'm noticing our like circular wind starting to get covered up. So I'm going to go here, grab it. Yeah, we'll grab both of them actually. We're just going to scale them up. Cool. And I'm going to make them both rotate a bit more along the actual slash now. Like yeah, there so it spins in the direction slash a bit.
>
> `[51:22]` And I'll probably lower that a little bit. We'll do it a bit random. Yeah, like that is a real nice. Um that's not what I was trying to grab. They are a bit bright though. So I'm going to lower the brightness. Because we have light emission, we can just use brightness to control our transparency. Uh I don't know why my highlight's not Sometimes if your game lags, it'll just freeze. So, if I set that back to one, okay, yeah, it works now. Yeah, like if you're loop emitting in Moon Animator, you like if you have a second monitor like I do, if you click off or if your game lags, sometimes, and you've probably seen it, the mesh tools will get stuck, your highlight will cancel the tween. Just reset it, it'll work just fine. I really don't know if we need much else.
>
> **[52:12] Final Sword Effect**
>
> `[52:12]` I might add like a little wind effect on the sword while he's charging, but it's pretty fast, so it might look dumb. But, we could try it. I have this from something super old I did, but we should be able to use it. Um we're going to copy these. I don't really need that part. I'm just going to throw them in the sword if I can find it. Uh flip that, so it's the right way up. Put it over the handle. This is super sharp at the end. Some of change that. I might just stretch the end. Like move this back, so the transparency starts earlier. And then we'll do a little like exponential. We'll do a little curve there. And then we'll just drag this up a bit more. There we go. I think that works better. We'll have to emit these to see. Yeah, I like that a lot better than what
>
> `[53:12]` I had. I'm also going to speed these up, cuz I think it's going to look weird. Maybe not that, like 1.5. So, now we're going to need another key frame for this, and we are going to just disable it right in this script. We are going to add a variable for our sword now. Oh, nope. local sword equals dot Oh, what was it called? cylinder there. Okay, now we're going to go all the way down. Love you and sword do Then uh we're going to The slash is going to cover it up actually. I think. So, we're just going to turn it off. We're not even going to fade it out. We're just going to get rid of it. Add this back in both of them. Actually, I didn't even need to change this one cuz it'll be off by the time that's there. We're just going to add a
>
> `[54:13]` new script in the slash. Um what will we even call it? Sword effect, I guess. Same thing we did before. equals true We might Hmm. with one Do that. Set them to zero. See, this thing already knows what I'm trying to do. full Again, we're going to define our tween service. tween new We're probably going to want it to appear pretty quick. So, I'm going to do like 25.
>
> `[55:14]` And then we're going to tween our beams up to 25. And it I don't think I deleted this one. I don't want that. We info Oh. with one equals with one >> Okay, so this should work. So it's going to start it. It's going to set two variables to what the size is. It's going to set it to zero and then it's going to put it back up to the size. Hopefully that works. We'll see. I wouldn't trust myself. There we go. Bah. Now it didn't disable them. Oh, it's because I added the script in. Okay, hold up.
>
> `[56:14]` Okay. It's I'm just stupid. Okay, there we go. >> [laughter] >> I was like, what? Okay, so now it shows up and I think I want it to be bigger than this probably. I don't know why my segments is 100. It doesn't curve. You don't need to up your segments unless it curves. We will up our size. That's probably good. We'll move this even more out now. Like that. Bah. Like that is not too bad. I don't The animation like twitches, which is weird. It's an actual effect this works fine, but the animation's all See like why does it bounce? Bop. Arm bounces back. I don't know if I accidentally dragged a keyframe where it shouldn't be. Cuz I do that a lot. I think I also want these slashes to be bigger. So I'm going to like I said it before,
>
> `[57:14]` since this is a model we can just change our scale here. And we're going to have to scale down the ground cuz I don't want that to be any bigger. But that might be fine. >> [sighs] >> Make sure everything is where it should be. Doesn't look too stupid. Ground could probably be a little bit bigger than that. 1.3 Yeah, like that's fine. I think I'm happy with this. I can't lie. It's better than the stuff I normally make. >> [laughter] >> All right. Well, thank you for watching. I hope I could teach you something good. I'm pretty happy with how this turned out. I definitely notice I work a lot better when I'm being watched if I'm like recording or something. So, that's nice. But, anyways, thank you for watching and I hope you have a good day.
