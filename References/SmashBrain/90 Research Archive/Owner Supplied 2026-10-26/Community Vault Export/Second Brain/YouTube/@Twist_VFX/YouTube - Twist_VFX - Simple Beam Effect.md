> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Simple Beam Effect"
tags: [source/youtube, lesson/video, art-assets]
original_title: "How to Make a Simple Beam Effect | Roblox Studio"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=1swzmhdnylI
date: 2026-08-09
duration: "42:27"
duration_seconds: 2547
video_id: "1swzmhdnylI"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "builds a beam blast from scratch with real Beam and ParticleEmitter values (texture speed, widths, ZOffset, rates), impact layers and a tween script for widths and brightness"
---

# Simple Beam Effect

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=1swzmhdnylI) · 2026-08-09 · 42:27

![[Twist_VFX-1swzmhdnylI-01.jpg|320]]

## Summary

A 42-minute build of an energy-beam attack, with values called out as he goes. The main beam is a Beam between two Attachments with a scrolling energy texture (TextureSpeed around 1.3 to 1.5, TextureMode set to repeat), layered with a darker beam behind it for contrast, a faint wide glow beam, and halftone texture beams. Fast specks and smoke particles ride the beam. At the muzzle he adds flat crescent and wind particles, shockwave rings and an impact flash, and he locks some emitters to the part while leaving others free for trailing smoke. He checks the particle budget (about 63) and finishes with a script that reads start and end width attributes, tweens beam widths (and brightness for the wind beams) in and out, and enables the particles.

## Key steps

1. Make two Attachments about 40 studs apart on an anchored part and connect them with a Beam. Set Texture, TextureSpeed, TextureLength and TextureMode (repeat), and FaceCamera on.
2. Duplicate the beam for layers: a darker beam behind it for contrast, a wider low-transparency glow beam, and thin detail beams. Randomize speeds slightly so they don't move in sync.
3. Add ParticleEmitters for specks and smoke along the beam. Keep Lifetime short (about 0.3 to 0.6 s), use random size ranges, and use a ZOffset so they sit in front.
4. At the muzzle, make flat crescents and wind with Orientation VelocityPerpendicular, shockwave rings, and an impact texture with a short Lifetime and high LightEmission.
5. Store each beam's target widths as attributes (Width0 and Width1 start and end values). In a script, set widths to 0, tween them up, then tween them back to 0 with TweenService. Tween brightness instead for the wind beams.
6. Check the total particle count and cut rates (for example Rate 20 instead of high values) before you call it done.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `Beam.Attachment0 / Attachment1`
- `Beam.Width0 / Width1`
- `Beam.Texture / TextureSpeed / TextureLength / TextureMode`
- `Beam.FaceCamera / Segments / ZOffset / Brightness / LightEmission`
- `ParticleEmitter.Rate / Lifetime / Speed / Size / Transparency`
- `ParticleEmitter.ZOffset / Orientation / LockedToPart`
- `ParticleEmitter:Emit`
- `TweenService:Create`
- `Instance:GetAttribute`

## Gotchas

- Non-seamless textures show a visible seam when they scroll on a beam. Pick tileable textures for TextureMode repeat.
- If the emitter part moves, emitters with LockedToPart off leave particles behind (good for smoke, bad for the core), so decide per layer.
- Very bright layers wash each other out. Lower brightness or LightEmission on the glow before adding more layers.
- Test in a neutral lighting setup. A testing theme or skybox can make the effect look wrong.

## Example (original Luau, not the creator's code)

```lua
-- Play a VFX template: emit bursts, tween beams in and out, then clean up
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")

local function playEffect(template: BasePart, at: CFrame)
	local fx = template:Clone()
	fx.Anchored, fx.CanCollide, fx.CanQuery = true, false, false
	fx.CFrame = at
	fx.Parent = workspace

	for _, obj in fx:GetDescendants() do
		if obj:IsA("ParticleEmitter") then
			local delayTime = obj:GetAttribute("EmitDelay") or 0
			task.delay(delayTime, obj.Emit, obj, obj:GetAttribute("EmitCount") or 10)
		elseif obj:IsA("Beam") then
			local w0, w1 = obj.Width0, obj.Width1
			obj.Width0, obj.Width1 = 0, 0
			local grow = TweenService:Create(obj, TweenInfo.new(0.12, Enum.EasingStyle.Quad), { Width0 = w0, Width1 = w1 })
			grow.Completed:Once(function()
				TweenService:Create(obj, TweenInfo.new(0.35, Enum.EasingStyle.Linear), { Width0 = 0, Width1 = 0 }):Play()
			end)
			grow:Play()
		end
	end
	Debris:AddItem(fx, 3) -- longer than the longest particle lifetime
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=1swzmhdnylI&t=0s) Creating the beam effect
- [4:20](https://www.youtube.com/watch?v=1swzmhdnylI&t=260s) Adding particles
- [11:43](https://www.youtube.com/watch?v=1swzmhdnylI&t=703s) Designing impact effects
- [22:06](https://www.youtube.com/watch?v=1swzmhdnylI&t=1326s) Refining secondary details
- [30:56](https://www.youtube.com/watch?v=1swzmhdnylI&t=1856s) Scripting and animation
- [39:08](https://www.youtube.com/watch?v=1swzmhdnylI&t=2348s) Final testing and adjustments

## Keyframes

_Frames from the video (metadata stripped)._

**[0:08](https://www.youtube.com/watch?v=1swzmhdnylI&t=8s)**

![[Twist_VFX-1swzmhdnylI-01.jpg]]

**[5:18](https://www.youtube.com/watch?v=1swzmhdnylI&t=318s)**

![[Twist_VFX-1swzmhdnylI-02.jpg]]

**[15:55](https://www.youtube.com/watch?v=1swzmhdnylI&t=955s)**

![[Twist_VFX-1swzmhdnylI-03.jpg]]

**[26:31](https://www.youtube.com/watch?v=1swzmhdnylI&t=1591s)**

![[Twist_VFX-1swzmhdnylI-04.jpg]]

**[39:16](https://www.youtube.com/watch?v=1swzmhdnylI&t=2356s)**

![[Twist_VFX-1swzmhdnylI-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - Slash VFX with Beams, Meshes and Debris]]
- [[YouTube - Twist_VFX - Lightning Strike Effect]]
- [[YouTube - Twist_VFX - How to Start Learning VFX]]

**Skill hubs:**

- Skill - VFX and Particles

**In the vault:**

- Beams
- Beam Width
- Beam Texture Mode
- ParticleEmitters
- Particle ZOffset
- Guide - Beam and Trail VFX
- Art - VFX and Particle Recipes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Creating the beam effect**
>
> `[0:00]` I've never actually made one of these before, so we're going to see how this goes. I don't really know what I'm doing. I've just seen other people do it, so we're going to go off that. So, I do have an animation for this, but I think first I'm just going to actually make the beam, and then we'll put it all together later. Uh 25 is probably fine. I don't actually know how big this has to be. Maybe a bit longer, like 40. Good enough. Uh we're going to start with beams. I'm not sure if I want to make this like one flat beam or like a cylinder. Cuz you kind of have two options when you do this. Um that's interesting. I think since the length is going to be changing, I'm going to have to make this one flat beam actually. I'm not sure how you'd script that easily if it's not. So, I want my main like texture on the bottom to be something that's more opaque and big, just so we have like a base layer. And then we can build some little specs
>
> `[1:02]` and stuff around it. So, this might work. It's a little bit sharp. We don't want the black in there. We'll go 5 5 maybe. That could work. I want to make the ends transparent though. So, it looks weird. Yeah, that's probably good for a base texture. Speed, like two probably. It's a beam, so we want it kind of fast. We can always speed it up later if we have to as well. Probably add something a little wavy, like that one might be too big. See this. It's fine. I'm going to lay this under it actually. Then we'll make the end smaller, like that maybe, so it decreases in size over time. That shade of green is kind of weird, though.
>
> `[2:02]` Maybe do two, just brighten it up. Could also add a tiny bit of light emission. We just want some contrast in there, but not a lot. Maybe let's make it more transparent. That's fine. And I'll probably slow this down a bit. When you're doing beams, it's nice to have slightly different speeds. Well, that kind of goes with every effect, actually. It's just nice to have randomization. Let's go like 1.5, maybe. That might be a bit slow. This is probably fine. A little energy texture like this might look nice, too. That one's not seamless. One, we're going to make this real transparent and a lot smaller. I don't know why it's so big. And
>
> `[3:02]` put the size down at the end, too. And we're going to make this barely visible. Like .05, maybe. We just want it to slightly show. That might be all we need for our main beam, honestly. We don't need to be too complicated. And like I said, I'm kind of limited by the way this is going to work. When the like direction and length is changing, there's a lot less you can do. It's not actually a bad texture. Maybe we'll uh up the length or decrease it. That's crazy. .5 I kind of like that. I might make all the end zero, now that I think about it. Uh zero might be a bit bad. Oh, buddy.
>
> `[4:02]` There we go. Just make it smaller like that, maybe? Nope. Back up one. Uh, back up one. Okay, it's not working
>
> **[4:20] Adding particles**
>
> `[4:20]` anymore. Could add some particles along this whole thing. We are going to have to change these, though. So, I'm going to move this back. I don't even know. Do -38 and -2 here, I guess. Just so they're offset and I can scale this up reliably. Uh, maybe not reliably. Okay, whatever. We'll have to change that back to whatever after we mess with it. >> [snorts] >> We'll put this to 40 cuz that's what we had our length as. And we'll have to scale this up. Okay, let's >> [snorts] >> That went way off. Move this back -20. We'll move this to 40. Oops. Nope. I'll get there someday. Turn this off and we're good. We're going to have to make this bigger to match.
>
> `[5:20]` This, probably. What, 5 5? I guess for a size. Now, we're going to want this to like flash around and be super quick just to give it some impact. So, I'm going to set the lifetime like what, 0.2 might be a little high. I don't even know. What, top of right, front? That way. Actually, if we're doing particles, I'm going to have to scale them. Okay, yeah. I'm going to need the part to be slightly before the end of it because they're going to go past that. So, I'm going to set this to five and now they should end around the same spot. Yeah. Let's see. Here's an old texture. I'm not sure if it's mine or someone else's. I don't even remember. I just want some like spiky lines to throw on there. Size, we're going to
>
> `[6:21]` crank that up. Parallel velocity, set this to 90 so it faces the same way. And set this to one shot, maybe? No, that's weird. I'll just do loop random. Bam, bam, bam. Make it black. Layer it over this whole thing. And now we're going to want it to decrease over time. Maybe a little shape like this. It's just kind of weird on there. So easy to see. Probably speed it up, actually. All right, now that's too fast. 1.75, maybe? I don't even know.
>
> `[7:22]` We will randomize the size a bit. Just so it's not too weird. Might want to speed the beams up. Cuz I like how fast the specs are. Right on lines, but beams are lagging behind now. What? 1.3 maybe? I don't even know, man. Sure. I think I'm going to make these smaller. Just cuz it doesn't really fit with the grain we got going on here. We could just add another black beam though. Let's try and find one like this maybe. I'm going to have to Yeah. Could do this one too.
>
> `[8:22]` What? Like 310? Make this one a lot more opaque. Yeah. I forgot resize on this plugin does not work with beams. That's fine. I might want the start to actually match the end size mostly. Like that. Just slightly bigger, but it matches. So, I'm going to make this smaller now, too. Like three. Could add some like stars and stuff flashing as well. See face camera. Randomize rotation again. Probably turn the rate down. That's a bit much. Make it bright again. Pop pop pop pop pop. Damn, we might want to move it. Yeah.
>
> `[9:23]` It's definitely better. Could add some crystals or some glass textures. 8 by 8. Bam bam bam. Set that up. Cool. One, two. I have to set my lifetime way high. This looks a bit weird, but it's mostly fine. We're going to want to fade out. Oh, brother. I might turn the rate up as well. 90 might be a bit I kind of want it to go a bit out, but not like too much. 10's fine. 20 probably overdoing it. Eh. It's not that bad, actually. We're going to speed this up a bit, though. I don't really want the texture to be that fast. So, we're going to set this
>
> `[10:23]` to loop instead. 24, maybe? Nope, 64. We're going to speed this whole thing up. Just slightly. I don't want these to be that fast, but it's not really matching. Okay, 64 is also not high enough. 150 is too high. 120? Getting there. 100? I think I like that. Might add some larger stars in there. That flash a lot quicker. It's a good texture, this maybe. I don't even know. We're going to size zero, or no, size zero, speed zero that. Let's set the rate way down, like two. I'm going to make that real big. Give it some squash, so it stretches out a bit. Yeah, like that.
>
> `[11:25]` Then, we're going to actually layer this behind everything, maybe. I don't know if that'll work. Beams are a bit weird to layer with particles. I think this might be good for our main beam. We're just going to have to make some start and end effects so it doesn't just cut off abruptly like that. So, I'm going to actually open up
>
> **[11:43] Designing impact effects**
>
> `[11:45]` the animation. And add Well, I have to line this up again. Let's see. Para para para para para. I'm just going to kind of line this up with my axe here. Just so I can actually get a good idea of where I want everything and how big it needs to be. Let's do I should probably name these, huh? Test We're going to make a start attachment. effects We'll just start here. I just want to make a little impact effect for when it's actually shooting out. Particles here, so I'm going to make it like flat. I'm going to do some like wind or crescents
>
> `[12:46]` around this. So, we'll do that first just so we can get a main shape down. Uh 0.3.6 maybe? I don't even know. I'm just guessing. Perpendicular. I'm going to have to set that to front probably. Yep. Tony's going to be real high, like seven. We're going to make our size grow like this. Seven might be Yeah. It's pretty good. Randomize this. I'm going to have to add some wind. Which got some there. >> Transparency I also want to kind of match our size graph. We'll probably have to make it start a bit more transparent. Or actually, I could just mess with the brightness since it's got one light emission.
>
> `[13:47]` Do like that maybe. Speed that up a lot. Blah blah blah. We're going to start it with some size actually. And we'll add some spread angle so it's not so flat. Rotate it a bit maybe. 180 might be a bit much. Eh. It's fine. Make it bigger though. I don't like how abruptly this starts. So we might do a little like dip like this. Pop. Might just be too fast to even really see it too well. I might just start at zero again. I feel like it's weird now.
>
> `[14:50]` I'm going to size that back up. That's probably fine. It probably won't look so weird once we have other stuff done. It's also really bright. Which is probably part of the problem. Okay. we're going to do do do add some impact. So, I'm going to copy this. I'm just going to throw it here. Cuz that's most of the work done already. I'm just going to have to speed it up. We might actually keep this one just duplicate a bit. Could do a little squash graph like
>
> `[15:50]` that, so it's a bit more randomized as well. Maybe slow it down. Or I don't even know. Like that. Yeah. I'll probably make the front glow, too. Uh that's We're going to slow it down. Cuz this is a glow, not an impact. Bang, bang, do that. Transparency to one, make our little V. Cool. Let's set light emission point one, maybe. Yep. Bang. Good. Add a flare, too. We're going to have to not randomize that. Like that. And I might offset this, so it flickers a little bit. Yeah.
>
> `[16:54]` Just not sure how much I want it to flicker. We'll probably have to slow it this whole thing down. Like that. That's probably fine. I'm going to make it a lot less visible. Doesn't need to be overpowering. Add another one too, like this maybe. Have to make this one what? Actually, I want to see it. So, we're going to crank the brightness up first just so I can shape it. Okay. Yeah. Yeah, yeah, yeah. Point one maybe. Might be a bit much. Point 02. Good enough. Might duplicate the wind as well and make some flat like circular impacts. So, let's see. Like shock waves. Maybe one.
>
> `[17:55]` We're going to undo all the size stuff we did. We don't want it to spin. We don't want to randomize it. We'll probably set all that to one point. Okay, we're going to crank that end back up just so it doesn't look stupid. All right, it's a bit high. It's peaking through the ground. I could crank up the offset, but then it might show through the model, which would look even dumber. Yeah, it's probably fine just like this. That way it feels a little more 3D. Think I'm going to set the speed to set value to so it's not so random. And I don't like how fast it grows at the start. So, we're going to make it more linear. Might put a rate up like one or two. I don't even know. I don't even know. Make that less visible and we'll just keep adding.
>
> `[18:56]` This texture could work. Can't really see it though. Like this, maybe we'll make it black actually. Can't really see it at all. Okay. Hmm. That texture is going to work. Let's find some impact statics. We might be able to find a good one. I want it to be black, so it can't have a black background. This maybe? Yeah. I might randomize these, too. Turn that off. Make it a bit more transparent. We'll speed that up, maybe. Just slightly. I might also make this front part glow a lot more. Just because I'm not a huge fan of how easily you can see the start of this
>
> `[19:56]` beam. Like that might be a bit much. But something like that, maybe. Yeah, that's fine. And then we're going to find some my actual impact texture or actual impact. I'm going to find some foot book impacts just because these work a bit better sometimes. Like this, maybe. I like using this one a lot. 0.355 10. Just crank that up so I can actually see it. 0.6 lifetime, maybe. That is a bit slow. Bam, we'll crank the rate up. 10 might be a bit much. >> [snorts] >> There we go. Duplicate this and add another one that's black. Maybe this? That might look weird. Since it's so huge. It kind of works.
>
> `[20:58]` Set that to two so it's not spamming. Maybe three. Yeah, that's fine. Now I feel like our beam's really slow. So we're going to grab all these and we're going to speed these up. Well, our actual beam isn't horribly slow. Probably speed up a bit. These are all real slow though. Okay, we might size this all up. Yeah, two might be a lot. 1.5 I guess. It's fine. Speed it up. Bam. Good. Good good good. So now I don't know why I don't just hide that. That's just in my face. >> [snorts] >> And we're going to add something similar to the end. So
>
> `[22:00]` I'll probably just duplicate this whole thing and start deleting stuff and then work from there.
>
> **[22:06] Refining secondary details**
>
> `[22:06]` 40's where our end was. So we'll get rid of glows, get rid of flares. Don't need these. Probably don't want this stuff either. We'll just keep the star for now. We'll start from there. End the VFX, rename that so I don't get confused. Bam. Uh, I might want the glow back actually. Like a slight glow though. This one. Yeah. Okay, so I just remember this whole thing's been moving. So I'm going to lock these. And then I'm going to want some unlocked ones here. We'll add some like specs and smoke and stuff. So our end looks nice. Paste the color. Bam. Do like 0.41 maybe. Or a minute in every direction. Where did it go? I'm losing
>
> `[23:06]` it, man. 90 We'll set our size pretty high. Or it's side What? Set our speed pretty high. Add some drag. Seven might be excessive. Six? I don't even know. We'll add our glass texture back in. Oh, brother. Okay, actually, I'm just going to add >> [snorts] >> I'm going to throw it in here. I don't know why I haven't yet. Bam, we're going to size it down at the end. We don't really need this one to fade in since it's starting on an impact. 20's way high. Might lower the drag a bit, too, so it goes a bit further out. It's also tiny now. So, we're going to randomize this, drag it up a bit, slightly.
>
> `[24:09]` Yeah, that's fine. We'll probably add another circle impact back in here. Just cuz I'm not a fan of Well, it just looks weird. Oh, that's the wrong one. We want the star duplicated. We're going to undo the squash. We're going to make it stay the same size, probably. I'm not sure, actually. Slow that down a lot. A lot, a lot. We'll size fade in, probably. To make that bigger. Crank it right back up a a just so there's more of them. Set this to zero, so it's on the bottom. And we'll stir. I don't know if we need to speed it up, actually. There we go. That's fine. I also realized that a glow over this might be
>
> `[25:10]` nice. So, we could just duplicate one of these beams and artificially add one with another beam. So, 4 4 maybe? I don't even know. I don't know if I have any good beam textures that would work. This maybe. We're going to set our speed to zero. Just cuz we want this to glow. Not uh seven No, I don't like the stars on there. We need a different one. This one would work real well. Point one, that's real high. Point 01, point 05. We have to set this down. 4 4, that's still not good. With this, sometimes you can get away with putting particles in a beam. Sometimes it looks really stupid, though. Let's see. Yeah, see like that's the issue. So, we could crank up the length. No, we couldn't.
>
> `[26:12]` That looks even dumber. Unless we might actually not look all that horrible. It's actually not that bad. Yeah, I don't think there's any great beam textures in here that I could add a glow with. Just might have to give up on that. Let's see. I feel like our glass shards are really slow compared to everything else. I'm going to speed these up. Randomize rotation cuz for I didn't. And that looks so weird. Could add some specs like this. We'll make the speed constant. We'll just size it up just so it all stays in like a circular shape. 10 might be a good
>
> `[27:12]` new perpendicular. Just so it's still a 3D. The texture doesn't line up. See we're going to have to do this. We'll size it up to 10. That's fine, I guess. All right, it's about high. I don't know. Let's see how much there's actually in here. 63 particles. That's actually good. >> [snorts and laughter] >> It's a lot less than I thought it would be. We can add some more smoke in here. We might make some dark smoke. Want this to lag behind. I don't want these lagging. Oh, those are already locked. Oh, cool. So we'll probably face camera this and make this a constant size, but we're going to
>
> `[28:14]` have to fade it in. Actually, we'll do an info from and slightly grow just so it's not so static. We're going to have to transparency fade in and out like this probably. I don't know. Let's see. How does this look? Okay, I just drag an attachment. All right, all right. That's fine. Cuz this might be dragging against the ground, so I want to drag it a bit just to see how it would look. And I think that's decent. I'll make it a bit bigger though. Yeah, we're going to make it bigger and less transparent or more transparent. Since it's really popping out. It's fine. I might lock the specs though. Cuz that looks weird. It's lagging behind. Oh, brother. I'm losing it. Yeah, I like that a bit more. Could also duplicate the glow and unlock that one.
>
> `[29:17]` Just so we get some glow behind the Uh, the rate's too low though. I don't know if I want to spam it when lifetime is one. I don't know. Let's try it. Let's try it. Yeah, no. That's going to look weird no matter what we do. It doesn't help that this is actually so huge. I might size this down. I'm realizing the glass on this looks weird. Is it the size fade? No, we don't do a size fade. Oh, it's probably the It's probably that. We might slow down too. 0.5 might be excessive. Rate's also really high. Probably don't actually need that many. 20? Yeah, that's fine. I do want some half
>
> `[30:17]` tones in here. We can try it. I don't usually do this, but it works kind of well on beams from stuff I've seen other people do. This texture is really condensed though. So, it might actually look stupid. I I know. Let's try it. Just going to have to set this way more transparent. Like I don't want to see this at all. Like that. You should barely see it. We could add
>
> **[30:56] Scripting and animation**
>
> `[30:57]` some wind. Could add some little smoke beams for wind effect, just so this isn't so flat. Feel like it's super thin compared to everything else. I'm going to go here. Oh, brother. Attachment. Five, maybe. I don't even know. And add a beam under here from here to our end, wherever it is. Face camera. Clear that out. Bam. Zero. I'm going to make the start transparent, just so it's not so sharp. Uh we're going to want it to curve. That's the wrong way. It's also going backwards, I'm now realizing. This should be flipped.
>
> `[31:58]` Yep. And we're going to flip this, too. We do actually want this to be like that. Bam. Segments. Maybe just up slightly. Well, 0.1 on the brightness. Cuz it's way too dark. Um okay, that's fine. We're going to add a couple more. I don't even remember how far away I put it now. Was it five? Probably was. Five this way, five back that way.
>
> `[32:59]` And we might have to Never mind. We're going to have to flip this one. Nope. We have to actually flip the value on this. So, five. Bam, like that. Now, we're going to go These are all way too bright now that I have multiple. Bam, that's good. They're sticking out pretty far. We might change this. So, instead of five, try like three. Oh, brother. Three, three. Oh, that's not the taste of them. I like that a little more. Just so it's not so far away.
>
> `[34:02]` This texture is also a little bit weird. I know there's another one I like. Wish I could actually just filter for it. That. Yeah, I usually use this one. Works a bit better. Yeah. That's a good. We are going to sync this up now. So, I'm not really sure how I'm going to do this. Oh, brother. It's just I want to see the animation first. All right. Cuz it kind of starts Well, let's just throw it in. We'll start it up and if it looks weird, we can add a fade in. We're going to add
>
> `[35:03]` our Well, I'm going to name this first. Script. We're just going to do simple script between the beams and and enable the particles. So, part equals See, it already knows. We'll get our tween service. What else do I need? I don't know if I need anything else. part do is going to loop through. If it is a particle, then we're going to enable it. It's true. Uh I don't need another loop. I just need another if statement. If it's a beam and we'll get that started. Bam, bam, bam. Delete this garbage. width we want to fade it in
>
> `[36:04]` which I should actually get values for our Okay, we're going to add a start and end with value. Uh it's a number with zero and with one. We get to go through and oh, brother. 7.52 Okay, we got width values for those. We're going to do brightness for these
>
> `[37:05]` cuz it's wind. And the brightness tween looks better. Oh, that's wrong. So, we're going to do How should I split these? If feed up parent.name is beam then this is our main beam cuz our wind is under other attachments. beam We're going to put this up here and one's really high. We're going to do like 0.3 maybe. TS create beam info Let's see. This is our main beam. So, we're going to do width tweens. equals V get attribute width one
>
> `[38:09]` zero play that else we're going to tween the brightness instead. >> And this should be in brackets. So, that'll tween it up to what we want. And then I'll probably just split this so it's easier to copy and paste. I'm just going to add a second script for when we disable everything. I'm going to set the brightness to zero. I'm going to set this to zero. I'm going to set the other one to zero. Set this to false. Yeah. Okay, let's just throw these in.
>
> **[39:08] Final testing and adjustments**
>
> `[39:11]` I don't even know where this starts. What, like 10, I guess we'll call it. Oh, that's interesting. 10 then. It does a wall. Pop. So, we'll call it 85, I guess. I don't even know. Oh my god, I can't highlight it. Okay. Start. [snorts] Call this one end. And we'll grab this one. Throw it in here. Grab the other one, throw it in the other one. Pop. Okay, the tweens didn't work. So, that's interesting. We played in this. It works in there. Is it just the plug-in spitting out?
>
> `[40:15]` Hold up. Now we got to Oh my god, I forgot I was testing a theme in this one. Shit's ugly, man. >> [snorts] >> Okay, you got to give Moon a few few minutes to load. Okay. So what was it? 10 and 85, I think. What color is it? Oh, brother. >> [snorts] >> Let's try it in here. Bop. Okay, it works in here. It's just that plug-in. Our glow is really slow. We're going to have to speed these up.
>
> `[41:15]` It is pretty much static the whole time, so I can kind of just Well, it does flicker a bit, but I don't think that's going to matter cuz everything else is flickering on top of it. We just want to appear and disappear. Yeah, with everything. And now all this flare is lagging behind. Bop. Bop. We're going to speed these up. It's going to flicker a lot faster, but that's fine, honestly. Looks fine either way. Yeah, I don't know if we need all that much else. Oh, I didn't set the Okay, hold up. I'm being special. I didn't actually set the values for this. I was like, why isn't that showing up?
>
> `[42:18]` It's because I didn't change the numbers.
