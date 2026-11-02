> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Aura VFX in One Hour"
tags: [source/youtube, lesson/video, art-assets, guide]
original_title: "How to Learn Roblox Aura VFX in 1 Hour"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=u2o-wHKDlpw
date: 2026-03-01
duration: "41:46"
duration_seconds: 2506
video_id: "u2o-wHKDlpw"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "first lesson of his VFX course: a thorough particle-property walkthrough, then a character aura built layer by layer (ground glow, ambient smoke, ice shards, snowfall, highlight) with budget tips"
---

# Aura VFX in One Hour

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=u2o-wHKDlpw) · 2026-03-01 · 41:46

![[Twist_VFX-u2o-wHKDlpw-01.jpg|320]]

## Summary

The opening lesson of his free VFX playlist. The first 8 minutes are a detailed tour of ParticleEmitter properties (ZOffset, Shape and ShapePartial, LockedToPart, TimeScale, Size versus Squash, zero envelope randomization, and the flicker you get when Lifetime equals Rate). The rest builds an icy character aura: rising core particles, ambient background smoke, wind beams, a glowing ground ring under the feet, glass and ice shard specks, snowfall above the head, and a Highlight on the character for a soft glow. Along the way he slows the effect with VFX Forge's retime tool, says effects read better in darker scenes, and warns against stacking 200 particles from one emitter.

## Key steps

1. Attach emitters to the character's HumanoidRootPart (or an attachment on it) with LockedToPart on, so the aura follows the player.
2. Core: upward particles with low Speed, a Size curve that grows early, and a cool colour gradient.
3. Atmosphere: faint ambient smoke behind the character and a couple of wind beams.
4. Ground: a flat glowing ring (VelocityPerpendicular) placed just under the feet, slowly spinning with RotSpeed.
5. Details: ice-shard specks with size fade, and snowfall from an area emitter above the head.
6. Finish with a Highlight on the character (FillTransparency high) and check the total particle count.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter.LockedToPart`
- `ParticleEmitter.ZOffset`
- `ParticleEmitter.Shape / ShapePartial`
- `ParticleEmitter.Squash`
- `ParticleEmitter.RotSpeed`
- `ParticleEmitter.Orientation`
- `ParticleEmitter.TimeScale`
- `Beam`
- `Highlight.FillTransparency / OutlineTransparency`
- `Attachment`

## Gotchas

- Lifetime 1 with Rate 1 flickers on some frame rates. Overlap lifetimes.
- Auras run constantly, so keep Rate low. An always-on effect costs more than a one-shot burst.
- Highlight outlines can't get thicker, only more or less transparent.
- Sizes that look right in Studio's bright default lighting can look washed out in game, so test in darker scenes.

## Example (original Luau, not the creator's code)

```lua
-- Attach a looping aura template to a character and remove it later
local function addAura(character: Model, template: Folder): () -> ()
	local root = character:WaitForChild("HumanoidRootPart") :: BasePart
	local holder = Instance.new("Attachment")
	holder.Name = "AuraAttachment"
	holder.Parent = root
	for _, obj in template:GetChildren() do
		local copy = obj:Clone()
		if copy:IsA("ParticleEmitter") then copy.LockedToPart = true end
		copy.Parent = holder
	end
	local glow = Instance.new("Highlight")
	glow.FillColor = Color3.fromRGB(140, 210, 255)
	glow.FillTransparency = 0.85
	glow.OutlineTransparency = 0.6
	glow.Parent = character
	return function() holder:Destroy(); glow:Destroy() end
end
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=0s) Intro
- [1:19](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=79s) Particle Properties
- [8:28](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=508s) Aura

## Keyframes

_Frames from the video (metadata stripped)._

**[1:27](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=87s)**

![[Twist_VFX-u2o-wHKDlpw-01.jpg]]

**[12:10](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=730s)**

![[Twist_VFX-u2o-wHKDlpw-02.jpg]]

**[22:37](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=1357s)**

![[Twist_VFX-u2o-wHKDlpw-03.jpg]]

**[29:35](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=1775s)**

![[Twist_VFX-u2o-wHKDlpw-04.jpg]]

**[40:01](https://www.youtube.com/watch?v=u2o-wHKDlpw&t=2401s)**

![[Twist_VFX-u2o-wHKDlpw-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - How to Start Learning VFX]]
- [[YouTube - Twist_VFX - Stylized Explosion VFX]]
- [[YouTube - Twist_VFX - Slash VFX with Beams, Meshes and Debris]]

**Skill hubs:**

- Skill - VFX and Particles

**In the vault:**

- ParticleEmitters
- Particle Shape
- Particle Time Scale
- Art - VFX and Particle Recipes
- Art - Lighting and Post-Processing

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Have you been trying learn Roblox VFX, but have no idea where to start? It's a real struggle and we've all been through it and I've had a lot of people ask me, you know, how do you make your stuff? Can you teach me how to do this? Can you teach me how to do that? So, I decided, hey, I'm just going to make an entire YouTube playlist of videos because I've tried to go on YouTube and give people videos to watch and I to be honest, they all suck. And you can go on Discord servers, but people aren't usually helpful. So, I've thought it'd just be so much easier for me to make a YouTube channel dedicated to VFX tutorials and just send people stuff. So, I hope I'll be able to make your VFX journey a little bit easier, whether you found me randomly off YouTube or I sent you here or whatever. I like to think I got something for everybody. If you don't know who I am, my name's Twist. I've been a VFX artist for about 2 years now. I'm currently working for The Forge and I made some stuff for other games that you might have seen before. So, I like to think I'm qualified. Anyways, enough with the garbage introduction stuff. Today, I decided I'd just take it easy. I'll teach you to make some auras. But with
>
> `[1:01]` all that out of the way, let's hop in the studio. Hello, editor Twist here. I just realized that my voice sounds pretty weird in this video in some parts. I don't usually record my voice, so I don't really know what I'm doing and I'm also sick right now, so it sounds really weird at some points in this video, but I promise it'll get better in the future.
>
> **[1:19] Particle Properties**
>
> `[1:19]` So, once you got your particle in studio, you'll see it'll pop up like this. You have your properties here. Color, I assume you know what color is. Light emission, that's just how much it glows. If it's got like a back background, something like this, right? You can see the texture has some black in it. Put that all the way up, it gets rid of the black and lights it up. So, you'll see a lot of textures have like back backgrounds. That's how you get rid of it. Light influence, that's just how the light and colors is influenced by your game settings, like all your lighting and stuff. Orientation, that's just what way it faces. So, face camera, you'll see I look at it, it's facing me. Face camera world up, it still faces me, but if I go up and down, you'll see it goes a little flat there. Velocity parallel, it'll just face parallel to the velocity. So, if I were to turn this, but if I go up like this, it'll be flat. Velocity perpendicular is pretty much the opposite. Just faces perpendicular. It'll go flat like this. I don't need to explain size. Squash is just
>
> `[2:23]` it'll just stretch it. Transparency is just, you know, the transparency of the image. Uh, Z offset will move it towards or away from your camera, depending on where you put it. So, if I were to shove this underground, you'll see the star disappears, but if I crank this up a bit to like five, it'll reappear even though it's under the ground still. All this data stuff is pretty useless. I mean, you can rename it and choose what its parent part is, but I'll assume you know how to do all that. Emission direction, that's just what direction it comes out of your part or attachment or whatever. So, if I turn this on actually, you can see what direction it's coming out of. That's a plugin by the way. You're not going to find that. Lifetime is just how long it lasts. So, I can put this down, make it a lot shorter. Rate, that's how many come out per second. So, I can set it to one. Rotation, just you know, rotates the image. So, I can set it to 20, 40. You'll see it slowly starts rotating backwards. With stuff like rotation, you can actually just put commas and it'll
>
> `[3:24]` randomize the value. So, I can go -360 360. And if I turn the rate up a bit, so you can actually see they're all different rotations. Rotation speed, just it starts rotating after it emits and you can do the same thing. You can do -360 360 or whatever. You usually not going to put that high. I'll do it something like this. Just depends on what you're making. Speed, that's how fast it comes out. You can crank it up. You can set to zero. I would not set it to zero because a lot of the time if you have face perpendicular, I think it just clips out of existence. Yeah. So, I always set it to 0.001 cuz it still doesn't move, but it stays there. So, never put that to zero. There's really no reason to. Spread angle, that's just the angle it emits from part at. So, I can set this up to 40 and if I turn this back up, you'll see we'll get this little cone shape now. So, you can crank this all the way up to 180. I increased the part size a bit just to show you this.
>
> `[4:25]` The uh shape is just, you know, what shape it takes when it's in here. So, you can see cylinder, we'll make a cylinder. Disc is a disc. It looks pretty much the same honestly on squares. It just has different Sphere is sphere. In out, that's just what way it goes. So, outward will go out from the part, in goes into the part. You can set to both for both directions. Shape style, you can set to surface. So, you can see right now it's coming from inside the part. If I set this to surface, it'll take my emission direction and put it on that surface. So, if I change this, it'll go that side. If we go back, these three all have different properties that show up. If we go back to shape, you'll see when I click one of these, shape partial pops up. When you drag this down, it'll change the shape. So, you can change your cylinder to cone. Your disc will just have a little ring appear in the middle. So, you can stop them from emitting in the center and just make a little ring. And then sphere just changes the spread angle. All right, flipbook layout. If
>
> `[5:26]` you get a plugin to import textures, you probably won't need to mess with this, but I'mma show you it anyways. Basically, in Roblox with textures, you either have a flat texture or a flipbook. All the animated textures you're going to see are flipbooks. As you can see on the left here, it's just a bunch of images put into a grid to try and make that shape so it moves. So, when you go here to flipbook layout, it'll split that up. So, if it's 4x4 like this or like the one I'm currently using, it'll split it into 16 grids and then play them. If I set it to 2x2, I mean, it's going to break, but you'll see it splits into two. That, there's eight. There's actually a custom feature now, which we didn't used to have. You're never really going to use this cuz people don't make them like this cuz we never had any reason to until recently. This will just let you choose your X and Y bounds. All right, flipbook mode, it'll automatically be loop, I think. This will just set it to loop over and over. You'll have to set the frame rate. So, I can turn that up to 32
>
> `[6:27]` and it'll play twice since my lifetime's one. One shot, it'll just play it over the lifetime. It'll only go through once. Ping pong, I think plays and then goes backwards. I'm honestly not sure cuz I never use this and I don't know anybody that does. I think random is just a loop, but the frame rate gets randomized a bit. I haven't really used that one either. And then start random, you can probably guess what that does. It'll just start it randomly on one of those 16 images and then play it to the end or play it whatever frame rate you set. For acceleration, I'mma put this under an attachment. So, if you put particles under an attachment, you will see instead of being under that whole shape, now they just emit from this tiny little spot. So, if I go here, it'll let you set your X, Y, and Z and it'll just, you know, accelerate in that direction. Your particles here, you got drag. It'll just slow it down as it's moving. So, if I set this up to 10, you'll see it slows down a bit at the end. And I can make it real extreme so you can actually see it well. But it's
>
> `[7:27]` basically just negative acceleration. Lock to part, that'll just lock it. So, if a part's moving and it's enabled, it'll stay there. If I turn it off, it'll stay where it was. Time scale, this will just let you slow down. Um, I don't use this. I don't know people that do. Cuz you can just mess with like speed and rate and lifetime and stuff. There's really no reason to mess with that. These last two, you're not really going to use that often. Velocity inheritance will just make it so if a part's moving and you're locked to part is disabled, I think. It'll just inherit the velocity. Wind effects drag, uh, if I do this, actually, I don't know how to mess with the wind cuz they changed it. But if your game has the wind set up, the wind will push it, which again, you're not going to use that often. This is probably for like map makers and stuff. I don't think I've ever used this once. All right, that's it for particles. I'mma do like beams and trails and other stuff in a different video cuz that's a whole other thing to deal with. So, like
>
> **[8:28] Aura**
>
> `[8:29]` I already said, we're going to do an aura for this video cuz that's the easiest thing you're ever going to make and it's pretty simple to teach. Your life is going to be a lot easier if you have a reference to go off of. I'll throw mine on the screen. I'm making something simple just to show you guys. If you don't have anything to copy off of, just start making stuff and hope it works. That's all I can really say. I'm probably actually going to make this a bit better than the show does because obviously they have a lot more limitations with drawing than I do here. We're going to start off with the main thing here, which is all the little spirits flying around here. So, for this, I'm just going to take part. I don't know how big I'm going to make it. We can mess with it later. We're going to throw this down. I'm going to make it transparent. They kind of just fly around randomly. So, I'm going to change this a bit. Yeah, they don't last super long. The speed we'll probably want down. That's going pretty fast. We'll set it like one to three,
>
> `[9:29]` maybe. We're going to randomize the direction. Turn light influence off cuz I don't feel like messing with that. Actually, I'mma find a texture before I mess with anything else. I'll put some VFX plugins down the description or something. I don't feel like going over them cuz that's probably a waste of time. But this one is so neat of visuals, I'd definitely get this. There's a bunch of textures here and it's going to make your life a lot easier. So, for this, I think I'm just going to take some specs like this. I don't usually do transparency fade. It kind of just looks weird on things that last a bit longer. I mean, it works. But, I don't know. I prefer size. It's all preference. This actually does look a bit weird with how fast it is. So, I think I'm going to slow this down a bit. We're going make the maximum size a lot lower. Probably like two. Oh, yeah, I forgot to mention this. Zero envelope just randomizes it in a graph. So, I can do like this. There we go. That works. I
>
> `[10:29]` will do some bigger ones with transparency. But, some small little effects like this might not be a horrible idea. I'm actually just going to duplicate this. We'll set the size as probably high. Like this. We'll go transparency. Drag that a bit. There we go. It doesn't actually look that bad. I thought it'd look worse. We're going to up the speed on that a bit. If you want these to move around a bit more, you'll do this a lot with fire as well. You can take textures like this where it's off-center. And then you can rotate it. So, I'll just randomize this. Set this to like 180 or something just to show you. You'll see it spins. So, I'm probably not going to spin it that much, but we'll do like -45 to 45. And you'll see they just float around a bit better. I think I'm going to also make it glow a bit more. And the show the environment's really dark, so it's probably not going to look like this if
>
> `[11:29]` you were to do it in an actual game. If I can set this up. We'll just throw I usually use point lights. You can mess with the other lights, but point lights are usually good enough. And then you can make characters glow. If you put an attachment and then throw a particle in it. I usually try to find a texture where it fades out a bit more. So, you can see like this, there's no fade. It's kind of just a sharp edge. For glows, I like it to fade a bit like this. And this is probably the best you're going to find if I'm being honest. So, we're going to throw that in there. We have it here now. Want the color. Forgot about that. I'm set the Z offset up. Probably doesn't need to be too high. I usually do like two, three, four. Just depends on what you're making. Set the size up. Maybe not 10. And then if you want a texture to stay here without like flickering, it's doesn't seem to be doing it now. It might depend. You'll see sometimes when you throw textures in and you have the
>
> `[12:31]` lifetime and rate both set to one, it'll like flicker instead of staying there naturally. It's not doing it here for me. I don't know if that's cuz my frame rate's turned up or what. So, you can set your light emission up. If we go set your transparency graph, put a little V here. And then I'll set this to two. So, if you can imagine, we have two of these going at once. They're offset by half a second. So, when one's here, the other one's also here. They'll add up. They will add up to zero. The transparency. When one's halfway through its lifetime, one will just be ending it, so it'll be at zero. And then the opposite for one. So, you'll see it'll stay there. And it works pretty well. That's way too bright, though. We're going to tone that down a bit. But, as you can see, we got a nice little glow now. Sometimes I'll put this up a bit and make this a lot darker. And then like duplicate it, make it smaller. Just depends on what texture you have, honestly, cuz sometimes, like I said, they don't fade out very well. If you're
>
> `[13:31]` trying to do stuff like Souls RNG, you'll see a lot of those VFX artists will just spam the hell out of spec textures, which are these textures with a bunch of little dots in them. So, I could throw this in. Uh I don't know why I put 40. If I do like this, you'll see that looks a lot more like the RNG aura games. They love these textures. And I use them a lot, too. It actually does make it look pretty good for, you know, not a lot of work. Probably will tone it down a bit, though. Just something like this. Maybe turn this up cuz it's a little inconsistent. You can find a lot of those textures. I don't use many of them cuz I don't like them. If you have something with like dots like this, though, you could probably just get away with setting transparency to zero for most of it and then dragging up the ends. So, it glows a lot, but it still has a
>
> `[14:32]` fade. Always do a size or transparency fade if you're putting in a particle. I see so many people put stuff in and they just like pop in and out of existence. Like you can see here. It looks stupid. Just fade it. It's so easy. There you go. It's all it took. So, this doesn't actually look that bad. I was shit-talking it, but now I'm realizing it's probably fine. You usually can't find many good ones with a lot of little dots. This one's not that bad. Just depends on what you're making. Just play with it. Think I'm also going to throw in some smoke just slightly in the background. Don't want to overdo it, but you can always make stuff look a little bit better with just some ambient smoke in the background. So, we'll drag that down a lot. Maybe put it like this. I don't know. Actually, that's way too high. What am I doing, bro? Just have to play around with it a bit, I guess. It's a bit annoying sometimes.
>
> `[15:34]` I might set this to sphere, actually, so it sticks more towards the center instead of the edges of the box. So, yeah, when I turn it off, it's hard to notice. But, you see it just adds a tiny bit more. VFX is very, you know, about the little things that you add. At least with stuff like this. So, if I was just going off of show, I think this would probably be good enough. I might mess with it a bit more, but I think I'm going to add some other stuff just to make it a bit more like the RNG games cuz they usually go real crazy with that stuff. Let's see. I got to actually think now. It's a lot harder to make stuff without references cuz, you know, you actually got to try a bit. Think I might add something on the ground here. Just have to play with it a bit. We'll see how it looks. So, for ground effects, you are going to want to I'll turn this down first of all. And then like I said, 0.1 earlier. Set it to perpendicular. And now I can drag up the size and you'll see it's on the ground.
>
> `[16:34]` If it's super close to the ground, I wouldn't crank up your V offset cuz you can see it if I move it a bit closer like that, you'll see V offset just puts half of it underground. I really don't know why. It's annoying. So, if it's on the ground, I just set that to zero and then just set it slightly over the ground cuz it won't clip like that. Let's see. We'll have to find some good textures here. >> [snorts] >> I might actually throw this one here on her body. Uh we'll have to make that a lot brighter. Randomize this a bit and probably up the rate to like, I don't know, six. We'll I think I'm going to put it behind her, actually. And I just realized that glow was really high up. Why did I put it there? So, that feels like too much now. Maybe just something like this. We could
>
> `[17:34]` slow it down, definitely. And you see, I kind of use the plugins a lot cuz if you slow down, it'll mess with the lifetime and the rate and the speed. It just does everything for you. So, that's not that bad. It's probably a little bright. Not too bad. Okay, back to what I was actually doing. I usually for ground try to find some sort of ring texture to start with. Kind of just depends what you're making, but they usually look good if you have rings coming out. So, I could grab, where is it? I use this texture a lot. You will notice if you look at like individual VFX artists' stuff, and once you actually start making your own, you'll settle into your own theme and you'll kind of reuse textures a lot. So, like this, where is it? This ember spec I added earlier. You saw I typed it in. That's I use that all the time. We're going to tone that down a lot. A lot, a lot. And then I think I'm going to make it Well, I want a bit of a fade at the start cuz it feels
>
> `[18:36]` very abrupt there. Probably keep it like this so it glows a bit more once it gets away from her. And I think I might actually just make it a bit darker. See, sometimes I'm a bit lazy. If you set the light emission to one, then brightness will make it more transparent. If I just do like this, you'll see it's not much more transparent. It's kind of just darker. So, with static colors like this and stuff where you don't have any darker colors, you can really easily get away with just messing with brightness to make it transparent. Cuz if I have something like this, if I want to mess with transparency, then I'll be dragging both these up and it's just a pain to mess with. So, I just avoid it. I'm thinking I actually like the glow a bit, so I might just lower that and make it come out a bit less. You can also set the size graph to something a bit less than linear. So, it'll grow a bit more at the start.
>
> `[19:38]` A little ripple might be kind of cool. For ripples, you try to just keep them there the same way I did with this. So, I might actually just take our glow here and throw it there and change it. Do a bit of a transparency fade here. That's fine. We're going to size that down definitely cuz that is real big. I'm going to be a larger actually. I'm going to be cutting a lot of this out as you'll see but but I kind of just mess with textures. A lot of this is just looking for the right textures unless you have a really clear image in your mind and already know what texture you want. I'm not that good with the creativity so I have to look through a lot of stuff. Just depends on your artistic skills I guess. And of course you're going to get a lot better with it as you do this. When I first started I had no idea what was going on. I couldn't even make stuff if you gave me all the textures to look at. This is
>
> `[20:39]` another texture I actually use quite a lot. Probably not going to have it static like that. See you can just throw it on the ground here and make it like this. Yeah. Yeah, yeah, yeah. I might actually throw in some beams here. So like I said, I'm not going to talk too much about these in this video. I'll still walk you through my thought process here. I kind of just want something spiraling around her a bit. And you can definitely code some parts of the effects to go around her. Uh I'm real bad at coding so I'm not going to try and mess with it right now. I can set the curve size up like that. We'll have to face these out so they actually curve. Oh yeah, brother. You'll see there's a lot of beam textures if you have a plugin. I don't know if I'm going to use any for this. Something like this might work
>
> `[21:39]` actually. I think I'm going to set it to like specs though. Let's set the segments up so it doesn't look all pixelated like that. Face camera so you can actually see it from anywhere. Right now I'm kind of just messing with it so I can think about how I actually want this to look cuz I want to do some beams so it spirals a bit. I just don't have a clear image in my head of how I actually want that to look. You'll see sometimes with beams you can use like non-beam textures but you'll run into issues like this where it just gets split up and bunched together. So you'll kind of want something that goes all the way to the edge on both sides. Like that works a lot better. I don't think I'm going to use it but it works better. I might take this texture actually. Let's see. Does that work? I don't know. It's too dark now. Crank that up. That's not too bad actually. I'll raise this up a bit. Okay, I like that more than I thought I was going to.
>
> `[22:41]` I'll probably also put some smoke back there. Beams are real nice if you throw some wind in there. I mean it just depends on what you're making. Like I said and I'm probably going to say a million more times cuz it's Most of the effects doesn't apply to everything else. You kind of just have to learn how specific effects are supposed to look. So there something like that. That ain't bad. See we'll duplicate this. Go like this, this. Negative on the curve will probably work. Yep. Just flip it around like that so it's mirrored. Now unrelated to this effect but you can showcase the effects really nicely in dark lighting like this but don't make it in dark lighting because it's really easy to make something in dark lighting and then you light it up and it looks super dumb. It's pretty much never going to look bad going from light to dark but it's very easy to go bad from dark to light. Stuff only looks bad in the dark when it's a dark effect which is not super common. That's really only
>
> `[23:42]` like, you know, shadow magic or whatever. I'm starting to like this a bit more. I think the ground could use some work. The body aura is definitely I think getting to the point where we can call it done. I might add some lens flare actually. Oh yeah, we can go like this. Size that up a bit. Uh we'll tone that down. Here we go. Just get a slight rainbow. Where's a good lens flare texture? A lot of the times I use stars more than I do lens flares for lens flares cuz I feel like a lot of lens flare textures aren't actually that good but we'll just have to take some crap and mess with it I guess. It's really just all VFX is. You don't get better at making effects. You just get better at learning how to BS your way through the whole thing. Uh that's probably fine. I might want to change it up and do a bit more of a
>
> `[24:42]` circular flare. But like I said, good lens flares are hard to find. Unless I'm just bad at my job which is probably equally true. This one might not be horrible. Oh, never mind. That looks real dumb. I mean if it's slight like that. Uh I hate that little like thing sticking out though. >> [laughter] >> Uh let's see. If I set that to seven put that back up a bit. I'll put it behind her first of all. I might actually just rotate it 90°. Let's put that thing under the ground. There we go. Doesn't look as bad. It's definitely still too bright though. Could I add a texture like this? They usually look pretty nice. Uh make this a lot bigger. 0.1 Um it's a really thick texture now that I'm looking at it.
>
> `[25:44]` So we might try and find a similar texture without that big of a ring in it. Sometimes if a texture is thick you can mess with the squash like I said and it'll stretch it. With diagonal textures you see it does not work. So you kind of just either have to mess with it a bit more or just get a new texture. Like something like this is super bad actually. >> [laughter] >> This could maybe work. We'll have to make it a lot less noticeable though. Doesn't look bad so we'll keep it. That's probably fine actually. You don't need to go super crazy with lens flares. Just a little bit in the background on top of that glow helps it look a bit better. Definitely going to mess with the ground though. I kind of got distracted and stopped doing that. I should also name this stuff. The issue with ground stuff like this is just you don't know what to put. Some effects like water are super easy cuz it's obvious. But for effects like this
>
> `[26:44]` where you don't see them very often, you kind of just got to mess with it a bit. We could add a little magic circle might look dumb though. You know I said I didn't want a magic circle but I was looking at it earlier and it actually doesn't look all that bad. We'll probably just make it super slight like this. A good tip for aura VFX especially if you're trying to copy games like Souls RNG and that stuff. I don't know other RNG games. So I'm just throwing shade at them I guess. If you run out of ideas, always do specs because it never fails and it's super easy. So I can just do that. Crank up the transparency at the end. There we go. Probably size it up a bit. There. It doesn't look horrible. I might actually make it grow a bit faster at the start though. And I'm feeling like that's way too fast so we're going to slow that down a bit and we might spin it a bit. I don't know. Sometimes that looks dumb. Sometimes it works.
>
> `[27:45]` Eh, it kind of works. We'll leave it like that. I might also make the ground glow a bit. You can just take this. We'll size that up a bit. You'll see I set the brightness super high just so I could actually see where I'm putting it. Probably crank that up a bit more. Make it darker again. But if I turn it off you can see especially on the edges here that glow just makes it look a tiny bit nicer. We could add some like fine spec textures or not specs or some smoke stuff in there. Let's see. Copy this again. Textures like this where it's like a ring with like the little spiky edges. I don't know what to call it. They usually work pretty well for auras too. Uh we'll have to tone that down a lot. But if I go here and make it grow like that you'll see it doesn't look all that bad.
>
> `[28:48]` Probably crank that up. Lower that. Brightness. There we go. Just a little bit of extra stuff to spice it up. I'm thinking now I might actually split this up into two parts and put the ground aura separately because I want to make some stuff coming out of the ground but I don't want to change the size of the main part. So if we split it up and throw it in a model we could very easily mess with that stuff. So we're going to grab Name this first. Group these. Going to grab the ground and just throw it in there. And since it was an attachment, it changes relative to its parent so when you change it you're going to have to throw it back. And I'm now realizing that nothing here is locked in place which is annoying. Just drag it so it's barely over. And now I can
>
> `[29:48]` take some textures and make some stuff come out of the ground. So, I'm just going to duplicate this only because it already kind of functions the way we want it to. I think I'm add some like glass or ice textures. Sometimes it really is easy to just turn off the transparency and up the brightness a bit so you can actually mess with your speed and size. Uh I'll set that back to zero. I don't know why. Forgot that existed. >> [sighs] >> Size up a bit. There we go. That should work. So, we're going to take You'll see some textures sometimes or this it looks stupid as a flip book. These are actually meant to be static images, but what you do is you will set the size. We'll go to loop 0.01 cuz I don't think zero works. And then we'll start random. So, now it'll randomly pick one of these four images in there.
>
> `[30:50]` And it'll operate as a static effect. So, we're going to size those down at the end a lot. Also at the start. Cuz it's real big. Uh the rate's probably a bit too high. Uh I didn't put transparency at the start. There's no fade in. I don't think I'm going to do it, but I might as well demonstrate it. If you want to throw some lines in we'll set this to zero. If you want like lines going straight up, you'll see they look weird from the side. Earlier when I talked about the particle properties set it to face world up. We'll make this a bigger so you can see. Now it looks normal. Now it looks like there's some lines there. And it actually works a bit. So, I said I didn't want it, but it actually doesn't look all that horrible. So, I might just leave it in there. But I'mma flip this cuz it's larger on the bottom. And maybe squash a bit. I might do a size fade instead of transparency.
>
> `[31:55]` Uh I lied. I don't like it. Uh I might put some some some some snowflakes in there. Uh there we go. That looks fine. We'll probably slow down a bit. It's always nice to mess with the speed of stuff cuz if they're all moving at the same speed, it doesn't look horrible, but it's a very easy way to make it look better if you just randomize the like lifetime and speed a bit. So, that works. It's one shot. Oh, it's random. That's why they weren't moving at all. I'm second-guessing this actually. I might change this. And instead of coming out of the ground, I might make it like snowfall. Which means I'm going to have to move the ground. That was a crazy one. I might have to move the ground back down. But I think snowfall would look a lot better. Yeah, you can already see it's probably going to work a lot better. We're going to get rid of this maybe. Um yeah. We're going to do size fade instead.
>
> `[32:56]` The shard specs aren't actually that bad. I might just look put them back in here. Make them static effect. There. Probably turn down the rate a bit now since it's confined in a smaller space. Okay, back to our snowfall here. There are actually some snow textures you can find. Uh I don't know why I got rid of that. All right. Uh yeah. So, right here you can see some snowfall textures and it's not showing up. So, uh is it too small? Yep. As you can see, there's some black outlines in there that I do not want. So, we're going to set the little mission to one and it's gone. We don't want random rotation like that. Probably set this like -30 maybe. Just to randomize the direction it falls at slightly. And I think we're going to make it smaller. Definitely going to
>
> `[33:58]` need it to fade in a bit. Leave it somewhat transparent. You don't really want snow to glow. I might just make it white. I like that a lot more than what we had before, I think. I will, however, change this. If I set this, you'll see it emits as a buh buh buh uh square. Whatever that shape is called. And it's not really noticeable in this effect. If I were to do this the rate were a lot higher, you'd see that's a square. That looks stupid. So, I think I'm going to change this to disk. I don't remember off the top of my head. It does work though. So, now it'll emit in a circle like we want it to. So, I might actually up the rate a bit cuz I feel like that's kind of low. I think I might change this to be white now to match the thing which means I'm have to make that glow a lot less. Uh whoop. Set it like that.
>
> `[35:02]` Uh we'll probably size down a bit. There we go. Up the rate probably a lot so you can actually see it stick out there. There we go, brother. I think I'mma raise it a bit more over her head. Let's see how this looks on this bit darker. Yeah, so like I said earlier, effects always look better in the dark. Well, not always, but 99% of the time they're going to look better just because, you know, you got more natural contrast. We're going to disable and re-enable everything. I like to do that because in a real game it's all going to enable at the same time. If you make textures with the same lifetime and rate, but you add them at different times, they'll look like they're playing separately. Like spread apart a bit time-wise. And then when you re-enable them, they'll play at the same time and it'll look really stupid. Uh these beams are kind of getting covered up now. I think I'mma move the beams up.
>
> `[36:04]` Now that we made this whole thing a bit bigger. Probably just going to move this up. Move these back. Maybe up the curve size to like seven. Nope. That's too high. Six is good. I might take these and rotate them a bit just so they're not on the same height. I'm also realizing this white is kind of sticking out a bit. Which I don't think it's horrible, but I might make these just a little bit more transparent. Just so they don't stick out as much as they already are. Could make it move a bit as it falls. It's pretty high. One maybe. Uh now that nothing is rising from the ground, I'mma throw it back in here. But I'm going to want to move this a bit off probably so it kind of falls into her. And I've actually neglected
>
> `[37:04]` her body glows a lot more in this show. I kind of bitched out a bit with the glow here. I could change the highlight. Override it a bit. That might look stupid though. Hey, it doesn't actually look that bad. Uh we'll put that back down. Not that far down. Maybe just like that. See you can see kind of adds slightly a glow so we don't actually have to mess with the effects here. I wish you could make highlights like thicker. You can mess with the transparency, but the outline can't get any bigger. Which is annoying. I could also very easily add some effects to her. Like the actual avatar instead just around it. So, I might go right arm particle.
>
> `[38:10]` I'mma speed my process up a bit here now that I've shown you guys what I'm actually doing and explained it a bit. Uh we're going to put it behind her probably. Yeah, like that. Uh we'll grab a circle. Just any random circle's fine probably. Transparency fade. I might actually get a texture with a sharper edge because I don't like how f- giant I have to make these to make them glow. See, if I was just making this for practice, I could easily like crank this up to 200 so it stops waving. But I think I'mma throw this in an actual game somewhere. So, I try not to spam particles. Which I'mma have to go back and mess with probably a bit because I think I did earlier. Let me just copy this and throw it on everything else and see how it looks after it's in the whole body. Hey. It's not that bad. I think I like this.
>
> `[39:12]` This might be where I stop. Uh I spammed a bit here, I think, with the particles. Let me check. And I'm kind of just checking the rate compared to the lifetime. You can have a high rate, but still have a low low of low lifetime and it won't really spam as much. We just don't want it there to be like you know, 50 particles at once coming from one particle emitter. So, like this is a bit high. If I put this down like six, it doesn't look all that much worse. And it's just less particles at once, which is good. Uh I think these are all mostly one particle. I just kept copying stuff. That's five. That's five. That's 10. That's probably good. You just want to avoid having like like I said like 200 things coming from one. I don't want to take something like this, like the specs, and crank it up.
>
> `[40:13]` Like that's it. >> [laughter] >> I mean, it looks bad, but it's also just too many particles. So, I'll probably lower this. I think it could stand to be a little bit higher than what it was. Now that I really think about it. But, yeah, we don't want to overdo it. And I've probably cut this up a lot cuz I spent a lot of time just staring at it and messing with stuff. I will put a full-length video down in the description of just me making it. I'll probably cut out the audio just in case you want to actually watch me do it. But, I feel like I've talked through a lot of my thought process, so you might not even need it. But, it's there if you want it. All right, I think that'll do it. I might tweak it a bit later, but as far as teaching goes, there's not much else I can do with this. So, I'm probably just going to end it here. Like I probably said in the intro, I have a Discord server down below if you want to join it. I'll try and make a channel and just post all these there. If you have questions, just DM me, comment, whatever, I'll answer. I'm not one of those people who gatekeeps everything.
>
> `[41:14]` I'm a loser. So, just swing by, ask for help if you need it. I'll be there. If you're watching in the future, I'll probably just link the playlist or throw this in it. I'm not sure how YouTube works too well, but yeah, I'll do some. I'll try and organize it a bit so you can just jump around easily. With all that being said though, I hope you enjoyed it. I had fun making this. It was definitely more depth than I think I'd normally go. But, it turned out pretty well. Anyways, yeah, I hope you enjoyed it. I hope you learned something cuz that's what you're here for. Thank you for swinging by and have a good day.
