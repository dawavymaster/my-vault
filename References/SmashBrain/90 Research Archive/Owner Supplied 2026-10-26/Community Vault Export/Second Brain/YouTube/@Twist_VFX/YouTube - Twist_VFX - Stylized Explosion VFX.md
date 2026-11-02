> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Stylized Explosion VFX"
tags: [source/youtube, lesson/video, art-assets]
original_title: "Stylized Explosion VFX Tutorial | Roblox Studio"
channel: "@Twist_VFX"
platform: youtube
source: https://www.youtube.com/watch?v=J8uIGox3xfU
date: 2026-03-13
duration: "16:34"
duration_seconds: 994
video_id: "J8uIGox3xfU"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "compact explosion build with clear settings: fire core, smoke layers, offset ember specks, randomized lifetimes, glow, shockwaves and perpendicular wind"
---

# Stylized Explosion VFX

From [[@Twist_VFX Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=J8uIGox3xfU) · 2026-03-13 · 16:34

![[Twist_VFX-J8uIGox3xfU-01.jpg|320]]

## Summary

Explosions reuse pieces (wind, impacts, specks) you'll need in almost every effect, so they're good practice. He starts with the explosion shape: a large fire texture at low Speed with FaceCamera on, then fireball and smoke layers, then refines textures. Specks use an off-centre texture so they read as floating embers, with heavily randomized Lifetime (for example 0.8 to 1 s) and Size so they don't flash together, and a high ZOffset. Then come glow and shockwaves, then wind as perpendicular particles with SpreadAngle 180, Emit around 5 and strongly randomized sizes, plus a final polish.

## Key steps

1. Core: a big fire texture, low Speed, short Lifetime and a Size curve that pops then shrinks.
2. Layer a fireball and two smoke emitters (one dark, one lighter), with the smoke lasting longer than the fire.
3. Embers: an off-centre speck texture, randomized Lifetime and Size, and Drag so they float out and slow down.
4. Glow: a soft circle with high LightEmission. Shockwave: a flat ring with VelocityPerpendicular orientation and Size growing linearly.
5. Wind: perpendicular streaks, SpreadAngle 180, Emit about 5, with sizes randomized a lot (uniform wind looks fake).
6. Trigger everything with `Emit` and clean up after the longest Lifetime.

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ParticleEmitter.Texture`
- `ParticleEmitter.Lifetime (NumberRange)`
- `ParticleEmitter.Size (NumberSequence with envelope)`
- `ParticleEmitter.ZOffset`
- `ParticleEmitter.Orientation`
- `ParticleEmitter.SpreadAngle`
- `ParticleEmitter.Drag`
- `ParticleEmitter.LightEmission`
- `ParticleEmitter:Emit`

## Gotchas

- Particles whose size pulses look synchronized and fake unless Lifetime is randomized widely.
- Wind is the layer where identical sizes are most noticeable. Use big size ranges.
- If a texture sticks out awkwardly, swapping it beats endlessly tweaking numbers. Cut layers that don't add anything.
- A Size NumberSequenceKeypoint envelope adds per-particle randomness to the curve.

## Example (original Luau, not the creator's code)

```lua
-- Randomized ember emitter for an explosion (call Emit when it goes off)
local embers = Instance.new("ParticleEmitter")
embers.Enabled = false
embers.Lifetime = NumberRange.new(0.6, 1.0)       -- wide range = no synced flashing
embers.Speed = NumberRange.new(18, 30)
embers.SpreadAngle = Vector2.new(180, 180)
embers.Drag = 5
embers.Acceleration = Vector3.new(0, -8, 0)
embers.LightEmission = 1
embers.ZOffset = 2
embers.Size = NumberSequence.new({
	NumberSequenceKeypoint.new(0, 0.4, 0.25),     -- value, envelope (random +/-)
	NumberSequenceKeypoint.new(1, 0),
})
embers.Color = ColorSequence.new(Color3.fromRGB(255, 200, 90), Color3.fromRGB(255, 80, 20))
embers.Parent = workspace:WaitForChild("ExplosionFX")
embers:Emit(25)
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=J8uIGox3xfU&t=0s) Introduction
- [0:20](https://www.youtube.com/watch?v=J8uIGox3xfU&t=20s) Basic particle setup
- [1:20](https://www.youtube.com/watch?v=J8uIGox3xfU&t=80s) Fire emitter properties
- [2:40](https://www.youtube.com/watch?v=J8uIGox3xfU&t=160s) Fireball and smoke layers
- [4:08](https://www.youtube.com/watch?v=J8uIGox3xfU&t=248s) Refining textures
- [6:14](https://www.youtube.com/watch?v=J8uIGox3xfU&t=374s) Adding movement and details
- [9:39](https://www.youtube.com/watch?v=J8uIGox3xfU&t=579s) Adding glow and shock waves
- [12:13](https://www.youtube.com/watch?v=J8uIGox3xfU&t=733s) Wind, embers, and final polish
- [15:42](https://www.youtube.com/watch?v=J8uIGox3xfU&t=942s) Conclusion

## Keyframes

_Frames from the video (metadata stripped)._

**[0:06](https://www.youtube.com/watch?v=J8uIGox3xfU&t=6s)**

![[Twist_VFX-J8uIGox3xfU-01.jpg]]

**[1:28](https://www.youtube.com/watch?v=J8uIGox3xfU&t=88s)**

![[Twist_VFX-J8uIGox3xfU-02.jpg]]

**[4:16](https://www.youtube.com/watch?v=J8uIGox3xfU&t=256s)**

![[Twist_VFX-J8uIGox3xfU-03.jpg]]

**[9:47](https://www.youtube.com/watch?v=J8uIGox3xfU&t=587s)**

![[Twist_VFX-J8uIGox3xfU-04.jpg]]

**[15:50](https://www.youtube.com/watch?v=J8uIGox3xfU&t=950s)**

![[Twist_VFX-J8uIGox3xfU-05.jpg]]

## Related

- Profile: [[@Twist_VFX Profile]]
- [[YouTube - Twist_VFX - Lightning Strike Effect]]
- [[YouTube - Twist_VFX - Aura VFX in One Hour]]
- [[YouTube - Twist_VFX - Slash VFX with Beams, Meshes and Debris]]

**Skill hubs:**

- Skill - VFX and Particles

**In the vault:**

- ParticleEmitters
- Particle Lifetime
- Particle Size
- Particle Drag
- Art - VFX and Particle Recipes

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Introduction**
>
> `[0:00]` Welcome back to another VFX tutorial. Today, I decided I'd do an explosion effect cuz it's pretty easy and I think it's one of the more common effects you're going to make. Explosion effects also have a lot of things like wind and impacts that you're going to end up using pretty much every effect you make. So, it's good to practice it with something easy. I won't waste any more your time though. Let's get into the video. I'm going to assume you guys
>
> **[0:20] Basic particle setup**
>
> `[0:21]` already know the basic particle properties. So, if you don't know it, you can either go to my last video or I'll try and link one. Explosions are pretty easy. It's really just like a flash and then debris shooting out. So, I usually go from anywhere to like 0.03 to 0.05-ish. Kind of just depends. I try and find a texture like this or it's full on the inside so your flash will cover the entire effect. Cuz some of these you'll see they have holes in them and it'll end up looking weird if we do this and then have particles in the middle under it. See the offset? Probably going to want Probably not that high, but crank it up a bit. I'm also going to try and put another particle under here with slightly higher lifetime to give it a little like one-two effect. I like using stars a lot and you you see I flipped the size graph there. It's That's just personal preference. I think it looks better when they shrink. But, it's pretty hard to notice so probably doesn't matter that much. For
>
> **[1:20] Fire emitter properties**
>
> `[1:20]` fire effects, it's kind of hard to make cuz I feel like a lot of textures aren't that amazing. So, you're kind of just going to have to play around with these until you find something you like. But, what I'm going to do is I'm going to emit these all out in a ring. We're going to do 180 in velocity parallel. Some people try to leave it like face camera and then just emit it as a circle, but that'll end up looking super flat. So, if you do this, it's hard to tell now, but it'll look a lot more 3D once we're done with it. Since this is an explosion effect, I'm going to crank the speed up probably pretty high. I want a bit higher than that. And you're going to up the drag. So, this is going to you know, fling it out and then it'll slow down really fast. A common mistake you'll see a lot of beginners make is they won't use any dragon and they'll just emit these particles out with like a super slow speed and it doesn't really look like an explosion. Cuz it doesn't have that impact when it moves so slow. So, yeah, just try and avoid that. And I'm probably actually
>
> `[2:21]` going to randomize the speed. Cuz we don't want them all to shoot out of same spot or it'll just look like a sphere. I kind of did this backwards, honestly. I'd actually recommend starting with making your like actual explosion shape and then doing these small little specs on the outside. For your explosion,
>
> **[2:40] Fireball and smoke layers**
>
> `[2:41]` you're just going to want somewhat of a bigger fire texture. If I can find one. But we're going to make the speed a lot lower. And I think I actually will keep face camera on for this one. We essentially just want this to be at the center to make your actual like fireball shape. Something like this. Yeah, so it looks a lot fuller now. And all I did was I added one particle. I'm also going to add some smoke in here. So, I think I'm actually just going to copy this same one I just used. Okay, we're going to make it black. We're going to layer it under everything. And then we're going to crank this transparency up a bit. You don't want your smoke to be like pitch black, but you still want to see it. Okay, I messed this up a bit. We actually want to like make the size grow like this. I had that linear. For particles that really aren't moving in the center, you want to do this kind of shape for size. Cuz it's going to end up being the same principle as these things that just shoot out. You
>
> `[3:41]` want it to go fast at the start and then slow down. So, we're going to do size, not transparency. 7.5-ish. And that's a bit better. Same thing here with our smoke. And I've made these giant so I have to turn my impact size way up. That'll also make your smoke last a bit longer probably. You want your smoke to stick around just a tiny bit longer than your flames do.
>
> **[4:08] Refining textures**
>
> `[4:08]` I think I'm also going to change my texture for the fire. Because it's if you can see, it's kind of hard to tell, it's flat on the bottom. I thought I could work around it, but it's not really working. If you're doing a fire effect like me, something you got to keep in mind is you want some natural contrast in the actual texture. Cuz a lot of these will be super white and then you'll see it'll end up looking a little flat. But stuff like the one I was just using with contrast looks a lot more like fire. Just works better usually. This one might work. It's not horrible. I might actually just use this for the outside. Like that. Get a little ring of texture. I think this texture will work. We're definitely going to drag up the transparency cuz it doesn't actually end very well. Kind of just abruptly cuts off. I might make it a bit smaller and then make it shoot out further. Cuz it feels like it's all sticking
>
> `[5:09]` together. Now for a lot of fire effects, you can find some spec textures that are offset a little bit. And then it'll look like embers floating. Let's see. Uh That's not what I wanted to type. It's like this. We find an off-centered spec. And then we size it down instead of up. Which you'll see they kind of rotate and shrink. We're going to have to mess with it so it looks natural, but we're going to want these. I think my start was just a bit too big. If we keep them small like that, it should work, but we're definitely going to want to drag up the transparency at the start cuz it's kind of just appearing and I don't like that. Uh we're going to make them shoot out further, a lot. We want to actually lower the drag wherever that is. And make the speed low. And you also want these to
>
> `[6:10]` kind of match your smoke lifetime so they stay a bit longer.
>
> **[6:14] Adding movement and details**
>
> `[6:14]` There we go, something like that. I might get rid of the random rotation so they all rise up at the end. We'll probably give it a bit of an envelope here. Like Oh, don't want that negative. We'll randomize it slightly. But yeah, I want them to rise. You could also add another spec texture and make it like flash. You'll see this a lot more with like lava effects. We don't really do it with fire, but it still looks good. Going to not pick a texture with a black background cuz that just makes it look weird. If I put light emission, it's just going to make that color super bright and I don't like that. There we go, something like this will probably work. I try and find shapes that aren't perfect circles. If you have like cubes or something like this, that usually looks a bit better. Although it's not super noticeable, so probably won't be the end of the world.
>
> `[7:15]` But we're going to take the size here. We're just going to do some little bumps just randomly. And then we can tweak it however we want. I think I'll make these shoot out a bit further. Look like 35 50, maybe. And for textures like this that, you know, the size goes up and down, we want to randomize the lifetime a lot more cuz it's going to be more noticeable. If we have it super close like this, they'll all kind of flash together and looks weird. So, we want to randomize that a lot. And I'm also going to randomize the actual size, so they don't all flash the same. Uh, it's probably good enough. They actually seem really big. So, I'm going to decrease these a bit. I might add some realistic smoke textures now that I think about it, just to give us some texture variety. You kind of want to be careful mixing styles of textures cuz it can look weird
>
> `[8:15]` really easily. Just play around with it, and if it looks stupid, you can always get rid of it, but I always like a bit of a realistic texture in mine. Like that, it's not super noticeable, but it doesn't ruin the effect. I have a like stylized anime look, but it still works with the realistic texture. I might throw in some smaller smoke textures, actually. We can try and mess with that. It might look dumb. It kind of works, but I don't really like it. I know I have a better texture that I could use for this. Uh Yeah, this. I kind of like these vertical textures cuz they work really well for explosions when you're emitting everything in multiple directions. Let's see. Uh, we want it to actually point outward. Wait a minute. There we go, -90. You can see it it looks pretty good.
>
> `[9:16]` I might squash it a bit. Other direction. There we go. That's really opaque, so we're going to up this. And I'm probably going to set this up so it matches our little specs.
>
> **[9:39] Adding glow and shock waves**
>
> `[9:39]` I also just realized I never even added like a glow over it. For most effects you do. This might just be personal preference, but I'm always adding glows to stuff. Cuz it's a really easy way to make it look better. So I'm just going to put the speed that's already down. 0 0 face camera. We're going to make it last longer. I think my longest specs are about 0.7 seconds. So I'll probably put this to like 0.8 to 1 because when it gets lower on transparency you're barely going to see it. >> [snorts] >> I'll keep the size. That's not the size at all. Keep the size constant. We're going to put the Z offset pretty high cuz it's a glow you're going to want it to go through the ground a bit and be over everything. Uh and then transparency we're going to do a little V shape. And I'll probably actually move it a bit
>
> `[10:40]` more towards the left. We just want it to grow less transparent as the effect starts and then slowly fade out. So we're going to size that up a bit actually. And I really don't like this texture because it doesn't I feel like the edge is really sharp. I think I'm going to up the transparency a bit cuz it's sticking out a lot. We want it to be kind of subtle. But yeah, having a glow over everything makes it look just a little bit better. And I might also take this. You can add kind of circle textures as it explodes like a shockwave. We don't really want to like overpower everything, but if we keep it subtle it'll probably work pretty well. Texture like this will probably work. And that's really visible. Whatever, I'll try it. Put that to like 12 maybe? Nope, 15. Want to grow more at the start.
>
> `[11:42]` See, just something like this. Like just have a little ring on the outside, but we are going to make it less visible. Because it's not subtle at all, I guess. Maybe down like this a bit. Just up the transparency. Going to randomize our rotation. It's not a huge deal since you're only emitting one, but if you actually use this in a game it's probably not a bad idea to have some randomization in there.
>
> **[12:13] Wind, embers, and final polish**
>
> `[12:13]` Then I'm probably going to add some wind in here. Some effects you don't want wind for. You kind of just got to play with it and see if it looks good. We might end up getting rid of this. But it's never going to hurt to try, so we might as well. So, for wind again, we want it to be 3D. So, we're going to set it to perpendicular. Spread angle to 180. That's already 360. We're going to emit a lot more than one. Try like five. Going to up the size. I like to randomize the size a lot on wind. Wind kind of looks weird if it's all the same size. Most particles you can get away with it, but wind is you're going to notice it. It's going to look like garbage. I'm also going to rotate it a bit after it comes out. We'll probably do like -20 20. We don't want it to spin super obviously, but we want it to rotate just a little bit. Just for some movement. It kind of works though. I also like to mix in some larger wind textures. Like you saw that one was
>
> `[13:14]` really tiny. Let's see if I can find one here. Uh, this one might work. I'm going to set this down and only emit like one or two. Cuz those are a lot easier to see. And then we could add like a shockwave. I think we want to set this to face camera cuz it looks weird when it's perpendicular cuz of how large it is. We're going to make it a bit more linear and probably speed it up just a little bit. It kind of looks weird. I might make it black and see if it fits the smoke. Uh that's a black texture, so that's not going to work. I'll work with this, I think. Maybe. Wherever it is. Yeah. Yeah, that works a bit better. I'm thinking that looks pretty good. We might take the glow and add a rainbow effect. Let's see. Flares.
>
> `[14:15]` Uh that might work. Set the light emission to one, size that up a lot. We're definitely going to make that a lot more transparent. We don't want to see it that easily, but we want it to be slightly noticeable. Probably make it even bigger than that. Like that, probably. Could add another one. We could also add a bit more detail if we want. We're going to add some embers with a spec texture. Uh we'll probably put those above it. 10, maybe. Turn transparency off. Speed that up a lot. We want to fade out with everything else. You kind of got to be careful adding ember textures in, especially if you're doing something stylized like this. It kind of works, but it kind of looks weird, so I might find a different one. I'm not sure if I'm going to find anything better, though, so I might just have to get rid of it. I mean, I guess it's really not that
>
> `[15:15]` bad, but it's sticking out quite a lot. Eh, it's probably fine. And again, after I mess with stuff, I'm starting to realize my impact is not showing as well as it should. So, I'm just going to size this whole thing up again. There we go, just like that. I think this is fine. We probably don't need to go too crazy with it cuz this is supposed to be a beginner tutorial. I probably already did more than I should have.
>
> **[15:42] Conclusion**
>
> `[15:42]` All right, I hope this video helped you. I definitely explained less in this video than I did in the last one cuz I feel like last time I went way too in-depth and this is supposed to be a beginner tutorial. So, if you had questions, just comment them or you can join my Discord. It's in the description. Also, just let me know if there's any specific tutorials you guys would like to see. I don't really have a clear idea of what tutorials I want to make yet. So, if there's something you want to learn, just let me know. I'll make it. And then most of the time, I'll end up just giving the effect that I make in my Discord for free so you can go download it and take it apart to learn how I made certain stuff or just use it for yourself. This one won't be in there cuz it was for somebody's game. They just allowed me to do this for a video. But usually, they will be in there. So, if you'd like to download the stuff I make, just join the server. Again, I hope I was able to help you a little bit. I hope you enjoyed this video and have a good day.
