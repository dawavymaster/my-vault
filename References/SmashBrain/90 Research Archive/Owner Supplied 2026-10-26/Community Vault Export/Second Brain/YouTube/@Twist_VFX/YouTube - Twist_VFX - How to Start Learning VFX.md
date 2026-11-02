> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Start Learning VFX"
tags: [source/youtube, lesson/video, guide]
original_title: "How to Start Learning Roblox VFX"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=GJOTJiUiYr4
date: 2026-04-10
duration: "19:10"
duration_seconds: 1150
video_id: "GJOTJiUiYr4"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "a beginner roadmap: every ParticleEmitter property demonstrated, then beams, trails, the two plugins he uses, practice tips, communities and the Lighting settings that matter"
---

# How to Start Learning VFX

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=GJOTJiUiYr4) · 2026-04-10 · 19:10

![[Twist_VFX-GJOTJiUiYr4-01.jpg|320]]

## Summary

No effect is built here. Instead he gives a learning roadmap. He demonstrates ParticleEmitter properties one by one: Color, LightEmission, Transparency and Size number sequences, ZOffset (toward or away from the camera), Shape (box, sphere, cylinder, disc) with ShapeStyle, ShapeInOut and ShapePartial, Speed, SpreadAngle, Acceleration, Drag, LockedToPart, Rotation and RotSpeed, Orientation and TimeScale. Then Beams (FaceCamera, Segments, CurveSize) and Trails. For plugins he recommends a paid VFX texture library (the auto-captions render the name as "Zonito Visuals") and VFX Forge (scale, retime, copier, shifter and curve-editor tools). Tips: practise by recreating references and take apart open-source VFX. He points to VFX Discord communities, and for lighting says to mainly adjust Bloom and ColorCorrection, testing effects under the game's real lighting.

## Key steps

1. Learn the core emitter properties first: Lifetime, Rate, Speed, Size, Transparency, Color, LightEmission and ZOffset.
2. Then shape and motion: Shape, ShapeStyle, ShapeInOut and ShapePartial for rings and cones, then Acceleration, Drag and SpreadAngle.
3. Use the number-sequence curves for Size and Transparency (for example a quick fade in, a hold, then a fade out) instead of flat values.
4. Learn Beams (Attachment0 and 1, widths, CurveSize, Segments) and Trails (Lifetime, WidthScale, FaceCamera).
5. Practise by recreating effects from references, and open free VFX packs to see how they're layered.
6. Before building, set the target game's Lighting (Bloom Intensity and Threshold, ColorCorrection), because effects can look very different there.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter.Size / Transparency (NumberSequence)`
- `ParticleEmitter.Color (ColorSequence)`
- `ParticleEmitter.LightEmission / LightInfluence`
- `ParticleEmitter.ZOffset`
- `ParticleEmitter.Shape / ShapeStyle / ShapeInOut / ShapePartial`
- `ParticleEmitter.Acceleration / Drag / SpreadAngle`
- `ParticleEmitter.LockedToPart / TimeScale / RotSpeed`
- `Beam.Segments / CurveSize0 / CurveSize1 / FaceCamera`
- `Trail.Lifetime / WidthScale / FaceCamera`
- `BloomEffect.Intensity / Threshold`
- `ColorCorrectionEffect`

## Gotchas

- With Lifetime and Rate both at 1, emitters can visibly flicker. Overlap lifetimes a little.
- Scaling only Size doesn't scale an effect. Speed and spread must scale too (VFX Forge's scale tool does this for you).
- Paid plugins and Discord servers are optional. Don't buy anything until you've learned the free properties.
- Bloom makes everything glow, so tune the effect under the final Lighting, not Studio defaults.

## Example (original Luau, not the creator's code)

```lua
-- Quick emitter preset to experiment with (attach to a part)
local emitter = Instance.new("ParticleEmitter")
emitter.Rate = 30
emitter.Lifetime = NumberRange.new(0.4, 0.7)
emitter.Speed = NumberRange.new(6, 10)
emitter.SpreadAngle = Vector2.new(25, 25)
emitter.Drag = 4                                   -- slows particles after launch
emitter.Acceleration = Vector3.new(0, 6, 0)        -- drift upward
emitter.LightEmission = 1
emitter.ZOffset = 1
emitter.Size = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 0),
	NumberSequenceKeypoint.new(0.15, 1.2),
	NumberSequenceKeypoint.new(1, 0),
})
emitter.Transparency = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 1),
	NumberSequenceKeypoint.new(0.1, 0),
	NumberSequenceKeypoint.new(1, 1),
})
emitter.Parent = workspace:WaitForChild("VFXTest")
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=0s) Intro
- [0:34](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=34s) Particle Properties
- [8:44](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=524s) Beams
- [11:02](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=662s) Trails
- [11:38](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=698s) Plugins
- [14:50](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=890s) Tips
- [15:40](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=940s) Discord Servers
- [16:56](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=1016s) Game Lighting
- [18:55](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=1135s) Outro

## Keyframes

_Frames from the video (metadata stripped)._

**[0:42](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=42s)**

![[Twist_VFX-GJOTJiUiYr4-01.jpg]]

**[11:10](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=670s)**

![[Twist_VFX-GJOTJiUiYr4-02.jpg]]

**[11:46](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=706s)**

![[Twist_VFX-GJOTJiUiYr4-03.jpg]]

**[14:58](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=898s)**

![[Twist_VFX-GJOTJiUiYr4-04.jpg]]

**[17:04](https://www.youtube.com/watch?v=GJOTJiUiYr4&t=1024s)**

![[Twist_VFX-GJOTJiUiYr4-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - Aura VFX in One Hour]]
- [[YouTube - Twist_VFX - Stylized Explosion VFX]]
- [[YouTube - Twist_VFX - Simple Beam Effect]]

**Skill hubs:**

- Skill - VFX and Particles
- Skill - Studio Basics

**In the vault:**

- ParticleEmitters
- Particle Shape
- Particle Drag
- Particle Acceleration
- Particle Time Scale
- Beams
- Trails
- Art - Lighting and Post-Processing
- Art - VFX and Particle Recipes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Intro**
>
> `[0:00]` Recently, I've had a lot of people ask me how I started VFX and how they should learn. Things like what plugins do you use? How do you learn? What tips would you give somebody new? What servers do you join? Questions like that I get a lot. So, today I'm going to take a step back. We're not going to do any effects. I'm just going to talk about things that new VFX artists should know. If you want, there will be timestamps on this video, so you can just skip around to the things you'll need cuz I know not everybody needs all this stuff. But, we're going to start at square one and I'm going to teach you things like particle properties and how to use beams and trails. Cuz if you don't understand this stuff, you're not going to get anywhere. So, I've already thrown a
>
> **[0:34] Particle Properties**
>
> `[0:34]` particle in. We'll just start and work our way down from the top. Color is uh the color. I hope you know what that is. Light emission essentially just cuts out all the dark parts of your texture. So, if you see this texture has some black on that side, this is the default like sparkle texture that Roblox will give you. If I set that to one, it's going to cut out all the black and everything's going to be brighter. Light influence is just how much your particle is influenced by the light around you. You can see that changes as I mess with it. So, if you want your game lighting to affect how your VFX looks, then you're going to use this. I don't use it that often. This is more so for map builders and stuff, but it's there if you want it. All right. So, orientation, you have four orientation modes. First is face camera, which is the default. This will face the particle towards your camera as the name suggests. The next one is face camera world up, which is almost the same thing except you'll see it kind of flattens out. It'll stand perfectly perpendicular to
>
> `[1:37]` where your ground is. So, this is really nice for VFX where you have like lines coming out of the ground and lightning and stuff like that. Velocity parallel just faces parallel to your velocity. Is if it's coming out the top like this, it'll look the same as world up did. But, if I go right here, you can see I can change it. Then velocity perpendicular is just the same thing, but it faces perpendicular, so it'll go flat. This is used in a lot of ores and stuff as you'll see. Size is just size. You know, you make it bigger. For most properties, you can click these three dots right here and actually change it over time. So, I can make it grow with time. This is also a color thing. I just didn't mention it. So, you can make color gradients. It's pretty useful. Squash just stretches your texture. So, if I go one, it'll stretch up. If I do negative one, it'll go sideways. Texture is just your texture ID. Transparency just how transparent it is. Once again, you can make a number graph here. Which the lifetime is really high, so
>
> `[2:37]` you can't actually see it. There you go. Z offset moves it towards and away from your camera. So, if I do like -10, you see it'll clip into the ground. And if I had a part here in front and I do 10, you can see they go over the part. So, that's really nice when you're trying to layer effects. All right. This emission section is going to control how your particle behaves once it's emitted. So, your direction as you can see, you can change it. This will just change what face it comes out of your shape. Enabled, that just lets you toggle on and off. Lifetime, that's just how long it lasts. So, I can do one. With these values, you can randomize them as well by adding commas. So, I can do like 1 to 20. And now it'll randomize how long that particle stays alive. Rate is just how many per second come out. So, I can set that to like one. I think the max it goes is 555. Uh you're never going to turn it that high, but that's how high it goes. Rotation just rotates your texture. If I
>
> `[3:38]` set it to like 15, you'll see the texture slightly rotates. Like I said before, you can also randomize this. So, I can do -360 to 360. And now it'll just face a completely random direction, which I'm not even sure you need the negative now that I think about it cuz 0 to 360 is a circle. Rotation speed, it'll just start spinning once you emit it. Once again, you can randomize it. Speed, that's just how fast it comes out. You can set this to .01 and that'll freeze it. You can set it to zero, but if you do any of these options, actually not world up, but if you do velocity parallel and velocity perpendicular, it'll just snap out of existence. So, I stay at this. I never put it to zero. Spread angle just emits it at an angle from the part. So, if I crank my rate up, you can see it a little bit better. They'll emit 30° out from that top line. Your emitter shape is just, you know,
>
> `[4:39]` how it's shaped. If it's under an attachment, this really isn't going to do anything. But, if I put it under this part, you'll be able to see it a lot better actually. And now you'll see emitter shape box just deletes it as the box. Cylinder does a cylinder. Disc does a disc. And that's a sphere. There's not much to it. Most of them you can change the partial, which will just change the angle at which it comes out. And with the disc, you can make a little donut shape and the cylinder makes a little triangle. Or a cone. Whatever it's called, man. Your shape in out just, you know, controls what direction it goes. So, out, it goes out. In, it'll go in. If this was a sphere, you'd see it a lot better actually. They go into the center of the sphere now instead of away from it. In out is just both of them. As you could probably guess. Shape style, you just have volume and surface.
>
> `[5:40]` So, volume emits it through the entire shape and surface will put it on the surface of the shape. It'll take your face that you set here and emit it from that. Flipbook layout, that's just what size your flipbook is. So, if I add this, you'll see the plugin sets it for me automatically. But, this is an 8x8 texture. Blend frames, I think just does a transparency blend between all the frames. I'm not sure. That's a new feature. I haven't noticed a huge difference, but it's there. All right. Your default mode when you get in is going to be loop. That's just going to keep looping the texture at whatever frame rate you set this to. So, it'll start at one, I think. And then you can just keep cranking this up as high as you want. One shot, it'll just look at how many frames there are and how long the lifetime is and it'll just make it play once for the lifetime. Ping pong, it's the same as loop. It just goes backwards at the end instead of resetting. So, if I set this really high to like, I don't even know, 80,
>
> `[6:41]` it'll start to go backwards. I don't use this ever. I don't know anybody that does, but it's there. Random, I don't even know what this does. I'm going to be honest. Then flipbook start random is just going to start at a random point in the flipbook. So, you'll see some of these move a lot faster than others because they're starting later in the texture instead of it to start right here. I really only use random for flipbooks. You'll see flipbooks like these sometimes that don't actually play correctly. It's just meant to be four static textures, but it optimizes your game a lot when Roblox only has to load one texture instead of four. You can throw it in and you can set your frame rate to something like .001 and then you can start it randomly and it'll just choose one of the four images to play. Acceleration just moves it after it emits. So, if I crank this up to 10, it'll start accelerating that way. You can do it negative. Pretty self-explanatory. Drag is just negative acceleration. It'll slow down. So, if I set the speed
>
> `[7:42]` to 10 and then put this up to like five maybe, you'll see it starts moving and then slows down a lot. Lock to part just, you know, locks it to the part as the name suggests. So, if I move it with it off, they'll stay where they were. But, if I lock them and then move the part, they'll stay at that position relative to the part. Time scale just slows it down. I don't think I've ever used this once because you can just change the speed and the lifetime, but it's there if you want it. Velocity inheritance, if your part is scripted to move, if you crank this up, they will inherit the velocity of the part as they emit. Wind effects drag, this will just make it so if you have a wind, it's going to push the effect. So, I just added some wind here and if I add just a little bit of drag, it will Actually, maybe low values don't work. It'll just change how the drag pushes on your particle. It's pretty easy to remember what all these do cuz the names are self-explanatory, but just make sure you're comfortable with these. All
>
> **[8:44] Beams**
>
> `[8:44]` right. Now, we are going to do beams. So, if I add another attachment in here, we'll spread them out a bit. A beam is essentially just a texture that connects two attachments. So, if I add a beam to this one, I can go down here to attachment zero, set that to one of them, set attachment one to the other and you'll see it'll connect them. Now, it has most of the basic properties that particles have. You know, you got your color. All this is the same, but now you could see we have texture length, mode, and speed. Texture length is just how long your texture is. So, if I set this to two, it'll fit the texture in there twice before looping. Three is three, so on and so forth. Texture mode is just how it fits the texture in there. So, stretch, it'll make sure this length is always one. So, if I stretch this out, it's going to stretch with it. Static makes it so it's always the same size. So, if I drag this, you'll see it doesn't stretch it. It just loops it more. So, here I'd have to change the length to closer match, you know, the distance
>
> `[9:45]` between the two instead of how many times you want it to loop. Wrap, I'm honestly not sure what it does. I feel like it behaves the same. Curve size is how much it bends. So, I can set this to like five then I can rotate this one and it'll bend. Face camera will just make it face your camera if you have it enabled. If not, it'll just go flat like this. Segments is just how many segments there are in the texture. So if I go and bend this, you'll see it looks a little pixelated. Well, if I crank this up, it's going to look a lot smoother. 100's probably a lot higher than you need, but you can slowly crank this up until it looks good. If it's a straight line, you kind of just need it to match these graphs here. You'll see if I set a color gradient like this, goes to white to green to red. If my segments are one, it's only going to put one segment in. So it's going to skip out on that color. So you want this to match however many control points you have in here minus one. So if I set this to two, it'll show up now. Anything higher is useless.
>
> `[10:48]` Just another way to optimize your stuff. Your width is just, you know, how wide it is on each side. Not much to it. This also depends on your segments. So if you have it changing, you're probably going to want this to be a bit more like 10.
>
> **[11:02] Trails**
>
> `[11:02]` All right, and finally we have trails. They're basically just beams. Except the texture's not going to repeat width-wise along these two attachments instead of length-wise, and it's only going to show up when you move it. So you can see all these are the same as your normal beam. The only difference is down here now you have these. Your lifetime is just, you know, how many seconds it stays. Max length is how long it can be. Minimum length is how long it has to be. And then your width scale, you can scale the size over time. So you see if I drag the end down, it'll make the end get smaller. All right, now
>
> **[11:38] Plugins**
>
> `[11:38]` let's talk about plugins. What plugin should you buy? Number one, Zonito Visuals. This is a plugin that I'm pretty sure almost everybody has. I don't know if there's an alternative to this. It's just a bunch of textures. I don't know how many there are now, it's probably thousands. But this is super useful. And I think it's only like \$5 or 1,000 Robux if you want to buy it with a shirt, but it's definitely worth the money. So I'd get this before anything else, honestly. The only other plugin I really use is called VFX Forge. This just has a bunch of tools you can use to mess with your VFX, and it speeds up the process a lot. So I can do things like resize the effect here. This isn't the same as upping the size here. Because as you can see, if I set this to like two, I guess, it'll emit it in all directions. It'll scale up my speed to match it. So perfectly scales the effect up by whatever multiplier you put in here. It's not just the size of the particle. Retime, that's the same thing. It doesn't just multiply the lifetime.
>
> `[12:39]` It'll affect your rate and your speed and all that. Copier just lets you copy attributes. So if I go here and I make, I don't know, let's say I'm doing some of my red particle. I want to keep making an effect with the same particle. I can just copy the color, and then I can throw it on this one. Your shifter just lets you add values. So if I go to size here, I can do two, and then I can multiply, add, subtract, or divide it. This will just change whatever attribute I select. Then you have a curve editor over here. This just lets you add curves for a lot of things. You can come over here and add them manually, but it's a lot more work. So it's just nice to have this. It's a very basic rundown of all the stuff this plugin has. You can also add a bunch of stuff here. You can like tween stuff. You can add mesh decals. You can basically just skip a lot of the scripting if you don't know how to do it. That's pretty much the main feature of this plugin, to be honest. It's all the scripting you can do without needing to know code at all. It's pretty useful. Last time I checked,
>
> `[13:39]` this was like 15 to 20 dollars. So it's going to run you a lot more money than the last one, but if you're doing commissions, you're going to make that back really quick. Like personally, I think I'm making minimum 20 dollars per effect I do. That's paid off the plugin already. So if you are serious about VFX, get this plugin. If you don't want to spend the money, a good alternative is VFX Suite. So it's got all the stuff to change your particles. You just can't add any of the fancy scripting stuff, but this is like, I don't even know, I think \$5. So if you don't want VFX Forge, it's a good cheap alternative. And then the last plugin, this isn't really for VFX, but Moon Animator. If you're doing any animations with VFX, you're going to want this. As you saw in my last video, if you watched it, you can add animation events, which they're actually not here cuz I moved my stuff around. But that makes it really easy. You can just add events, put code in them, and then it'll play the effect at the keyframe. Super useful. Last time I checked, this plugin is 30 dollars. So it's very
>
> `[14:39]` expensive. But as I said, once you get good at VFX, if you're doing commissions, you're going to want this. So if that's a lot of money to you now, just wait until you start getting some work, and then you can pay it off really
>
> **[14:50] Tips**
>
> `[14:50]` easily. All right, now just some general tips for learning. Personally, I think the best two things you can do are just practice and take apart open-source effects. This really is that kind of skill where you can sit here and listen to somebody talk forever, but if you don't do anything, you're not going to learn. So just find good references of stuff you're interested in, and just keep making effects based off that. Taking apart open-source VFX is also a super good way to learn. That probably taught me more than anything, to be honest. You can find a bunch of stuff in servers. If you're confused on how somebody did something, taking apart their effect and looking at it is a really good way to learn. You can also just try and copy people's stuff. I mean, obviously don't like sell copied effects or say it was yours. But as it is with most artistic hobbies, copying people for practice is a super good way to learn. All right,
>
> **[15:40] Discord Servers**
>
> `[15:40]` now let's talk about Discord servers, cuz I'm sure most of you have Discord. To be honest, there's not that many servers worth joining if you're trying to learn VFX. My personal favorite is a server called VFX Society. It'll be in the description with everything else. People in this server are super helpful and super nice. It's definitely a huge contrast to most other servers I've seen. If you're ever confused about something or want feedback on an effect you make, this server is probably the best one. I don't think I've ever gone in that server and asked a question without getting some kind of answer and learning something. So it's definitely worth it. They also have some open-source textures, but really not that many. So if you're looking for open-source stuff, the server isn't amazing, but they're there if you want to check them out. Another very good server you could join is called RoVFX. It's kind of just the opposite of VFX Society. They're not super helpful, but they have a lot of amazing open-source stuff. They have a whole like council people that makes their own stuff to open-source. So if you want good animations to practice with or good effects to take apart like I mentioned
>
> `[16:40]` earlier, this is definitely the server you should join. Those are really the only two servers I think you need to be in. You know, one has really good open-source stuff, and one has a super helpful community. And that's really all you need to learn VFX. So like I said, the link to both of those will be in the description. Go join both. All right,
>
> **[16:56] Game Lighting**
>
> `[16:56]` the last small thing I thought I should mention because somebody asked is lighting. Lighting is a super important part of VFX, because if your lighting's garbage, your effect can't look good. The default lighting's actually pretty good for effects. You can stick with this for the most part. The only actual issue I've had with lighting is when people want me to make them something for a commission, and I ask them to send me the lighting so I can fit it to their game. More often than not, people have super bad lighting settings, and I'll just have to do the whole thing for them. So that can be a bit annoying. But yeah, if you're doing commissions, always ask for their lighting settings because they might look horrible once they import it. It's good to find out that kind of thing before you make an effect and not after. To be honest, all I really mess with is the bloom and color correction. You can turn your bloom up to make stuff glow more. Threshold is just, you know, how bright something has to be before it'll start glowing. Size is just size, and then intensity is how intense it is. I don't usually crank this all the way up.
>
> `[17:56]` As you can see, when it's bright out, it looks stupid. But it's nice to tone this up a bit sometimes. And then color correction just lets you change, you know, the brightness, contrast, saturation, stuff like that. I usually don't go too crazy on this. Like you see, even point one's real high for that. But you can change your color values to make effects look nicer. This is really useful if you make a new like place for one specific effect you're doing, if you just want to show it off. You can customize your lighting to fit that color really well. And then as I'm sure most of you know, if it's dark, your effect is going to look better. This is really nice when you're showcasing stuff. I would say though, never make your effect when it's dark, because if you make something when it's dark, and then you put it in a game where it's light, it could really easily look stupid. It's pretty uncommon for an effect to look garbage once you take it from light to dark. So yeah, don't be afraid to showcase your stuff when it's dark, but don't make an effect with dark lighting. All right, well, thank you for
>
> **[18:55] Outro**
>
> `[18:56]` watching. I hope this makes it just a little bit easier to start your VFX journey. It's going to be hard at first, it's going to be annoying. It takes a long time to get good. I still think I'm not good. So, just stick with it, and you'll get it.
