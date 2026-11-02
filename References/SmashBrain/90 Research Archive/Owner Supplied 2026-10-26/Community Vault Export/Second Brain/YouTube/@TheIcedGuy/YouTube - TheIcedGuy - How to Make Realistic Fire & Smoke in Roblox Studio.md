> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Realistic Fire & Smoke in Roblox Studio"
tags: [source/youtube, type/technique, lesson/video, guide, reference, art-assets, topic-vfx-particles, topic-roblox-api]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=87ElgplCRPY
video_id: "87ElgplCRPY"
original_title: "How to Make Realistic Fire & Smoke in Roblox Studio"
date: 2026-07-21
duration: "13:15"
duration_seconds: 795
views: 9775
likes: 589
comments: 19
chapters: 5
quality: keep
quality_score: 27.5
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make Realistic Fire & Smoke in Roblox Studio

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=87ElgplCRPY) · 2026-07-21 · 13:15 · 9,775 views · 589 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-87ElgplCRPY-01_00008s_introduction-to-flipbooks.jpg|480]]

## Summary

A full **ParticleEmitter property walkthrough**, followed by recipes for realistic fire, smoke, fog, clouds and a layered explosion built from **flipbook** textures. The core idea: a flipbook trades the number of frames against the resolution of each frame. Big effects are made by stacking several emitters with different settings and ordering them with **ZOffset**.

## Key steps

1. **Flipbook basics:** a flipbook is a grid of animation frames on one texture. More frames means smoother animation but lower resolution per frame.
2. **Set the flipbook:**
   - **FlipbookLayout** = the grid (e.g. Grid4x4);
   - **FlipbookFramerate** = the frame count (16 for 4×4), so one loop plays per second;
   - **FlipbookMode** = Loop, OneShot, PingPong or Random;
   - turn on **FlipbookStartRandom** so particles don't animate in sync.
3. **Look:**
   - **LightEmission** high for fire (additive glow), and **Brightness** / **Color** to taste;
   - **LightInfluence** 0 for self-lit fire, 1 for smoke that takes scene lighting. Brightness only matters when LightInfluence is 0.
4. **Shape over time:**
   - a **Size** NumberSequence with an envelope for random variation;
   - **Squash** for stretch;
   - a **Transparency** sequence fading in and out.
5. **Motion:**
   - Lifetime and Rate;
   - **Rotation** -30..30 and some **RotSpeed**;
   - Speed and SpreadAngle;
   - **Acceleration** (e.g. +Y for rising smoke) and **Drag**.
6. **Emitter shape:** **Shape** Box, Cylinder, Disc or Sphere, with **ShapeStyle** Volume or Surface and **ShapeInOut**.
7. **Other properties:**
   - **LockedToPart** makes particles follow the part;
   - **TimeScale** slows the whole effect down;
   - **WindAffectsDrag** makes particles drift with GlobalWind;
   - **ZOffset** controls layer order.
8. **Recipes:**
   - **Fog:** a large, low plane emitter with Lifetime 1-3 and slow movement.
   - **Clouds:** big, slow emitters placed around the scene.
   - **Explosion:** he says it is "five effects stacked together"; four are named in the narration:
     1. a thin fire layer at the base;
     2. a starting explosion burst;
     3. a second explosion at the top as a transition;
     4. a smoke trail that slowly fades out (Lifetime ≈ 1, +Y Acceleration).
     Order the layers with ZOffset 0-10, and put a **PointLight** under the fire for real light.

## Settings and values

| Property | Value (as shown) |
|---|---|
| `FlipbookLayout` | Grid4x4 (8x8 for more frames) |
| `FlipbookFramerate` | 16 for a 4×4 sheet |
| `FlipbookMode` | Loop (fire), OneShot (explosions) |
| `FlipbookStartRandom` | true |
| `LightEmission` | high for fire |
| `Rotation` | -30..30 |
| `ZOffset` | 0-10 to order layers |
| Smoke | Acceleration +Y, Lifetime ≈ 1 |

## API check

- All the properties used are current on `ParticleEmitter` (Creator Docs).
- `FlipbookLayout` options are **None, Grid2x2, Grid4x4, Grid8x8 and Custom**. Custom uses `FlipbookSizeX` / `FlipbookSizeY`, so non-square sheets need Custom.
- `FlipbookMode`: Loop, OneShot, PingPong, Random. `Orientation`: FacingCamera, FacingCameraWorldUp, VelocityParallel, VelocityPerpendicular.
- `Brightness` scales light **only when `LightInfluence` is 0**. `TimeScale` runs 0-1. `WindAffectsDrag` follows `Workspace.GlobalWind`.

> [!info] Promo
> He sells a particle pack on the Creator Store; it wasn't reviewed for this note.

## Chapters

- [0:00](https://www.youtube.com/watch?v=87ElgplCRPY&t=0s) Introduction to flipbooks
- [0:40](https://www.youtube.com/watch?v=87ElgplCRPY&t=40s) Particle emitter settings
- [7:19](https://www.youtube.com/watch?v=87ElgplCRPY&t=439s) Creating fog and clouds
- [8:54](https://www.youtube.com/watch?v=87ElgplCRPY&t=534s) Building fires and explosions
- [11:59](https://www.youtube.com/watch?v=87ElgplCRPY&t=719s) Final scene composition

## Keyframes

![[theicedguy-87ElgplCRPY-01_00008s_introduction-to-flipbooks.jpg|360]]
[0:08](https://www.youtube.com/watch?v=87ElgplCRPY&t=8s)

![[theicedguy-87ElgplCRPY-02_00048s_particle-emitter-settings.jpg|360]]
[0:48](https://www.youtube.com/watch?v=87ElgplCRPY&t=48s)

![[theicedguy-87ElgplCRPY-04_00542s_building-fires-and-explosions.jpg|360]]
[9:02](https://www.youtube.com/watch?v=87ElgplCRPY&t=542s)

![[theicedguy-87ElgplCRPY-05_00727s_final-scene-composition.jpg|360]]
[12:07](https://www.youtube.com/watch?v=87ElgplCRPY&t=727s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - VFX and Particle Recipes
- Skill - VFX and Particles
- Guide - Beam and Trail VFX
- TikTok - whyitsjohnny - VFX Studio Plugin for Making VFX
- [[YouTube - Kekuzav - Sprite Sheets and Flipbook Animation in UI]]
- [[YouTube - TheIcedGuy - How to Make VOLUMETRICS in Roblox]]
- [[YouTube - TheIcedGuy - MASTER Roblox Lighting With This Video]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=87ElgplCRPY&t=0s) Introduction to flipbooks**
>
> This is how you can make realistic fire and smoke in Roblox Studio using particles. Let's begin. Okay, let's begin with how to actually make realistic particle effects. So, all you really need is a flip book texture like this. Now, you can find this in the toolbox or you can find it online. I've compiled a decent amount of textures that I'll be linking below in a model. Now, flip books can be any size. It can be 8x8. It can be I think this is 16x4. So, it can really be any size, but the more pictures, the higher the frame rate will be, but the texture quality will be lower because the more pictures take up more space on the texture. It's important to find a nice balance so you don't get really pixelated textures.
>
> **[0:40](https://www.youtube.com/watch?v=87ElgplCRPY&t=40s) Particle emitter settings**
>
> Now, let's just begin with the basic settings you'll find. You can add a particle emitter into a part or just into an attachment. If you put in an attachment, it will be only in that center point. It will emit perfectly in the middle there. But if you add it on a part, you can scale the part and it will distribute it randomly around that as you can see here. Now for the particle emitter, just go here, particle emitter, and apply it. You want to import your flip book into the texture property. And then you want to go down here and enable the flip book and set it to however much the grid is. This one's a 4x4, so I'll set it to grid 4x4. And the flip book frame rate, you want it to be as many pictures as you have. So 4x4 would have 16 frames. So I set this to 16. If you decrease this, the frame rate will be slower and the image will be slower. So if you want a really jittery looking flip book, that works.
>
> Then if you increase it, it will just play it faster. This will result in a smoother looking image and a faster looking one. So use that for certain instances. Now for the flip book modes, loop just means that it will loop. Oneshot means something. I don't know. Ping pong means it goes back and forth. As you can see here, goes forward, then it reverses it. And random just means it'll randomly go through the frames instead of just going in order. So, you know, I would just recommend having it on loop for most of these effects. Now, flip book start random just means it'll start on a random frame. If you have a flip book that loops perfectly, then I would recommend using this to add some variety. But if it doesn't loop properly, then it will have a little bit of jitter to it, which doesn't really look that good. Okay. Now, light emission changes how the particle looks, but doesn't actually cast out any light.
>
> So, for fire, I just recommend having this pretty high. Something like 7 to one works pretty well. Now, brightness, just how bright the texture looks. You can add in a custom color here. Just change the hue of it. Now, the light influence affects how light influences it. If you set the light influence to one, however, the brightness will go away. So, just be cautious of that. So if you have a point light or you want to make fog, then I would recommend increasing the light influence. Now the orientation just affects how the particle is orientated. So facing camera world up changes the rotation so it always faces the camera. But if you look at it from the top, it'll always just be pointed up. But facing camera just means it'll always face the camera. I would just recommend having the orientation set to facing camera or facing camera world up. Now the size is where you can affect the size of the particle.
>
> Now, you can just set a number value here if you want. Set to one or three or something. There's no limit to these. You can set it to like 2,00. It'll just be massive. But if you click on these three little dots right here, you get this menu. Now, on this side is how it begins. So, if you set it to zero, it will scale out. This is where it ends. And this is everywhere in between. So, you could make it at zero for the start and at the end. Then you can drag in another key frame so it increases in size. and then decreases in size at the end. So you get this effect. Set all of these. Now for the envelope, this is how much randomness it will be. So if you set the envelope to one and the value to two, the result could be either three or one and anywhere in between that because it's a random value. Now you can quickly do that just by holding this little bar here. Just increase or decreases that.
>
> So adding some randomness through the envelope can create nice variation from the texture. Now the squash is just how compressed or squashed the texture will look. You set this to two, you can see it's pretty pretty squished. You set this to -2, it'll flatten. So yeah, now the transparency is similar to the size value. You can set this to like a number or you can click on these three dots and just change the values to how you want it to look. Bringing it to one will make it fully transparent so you can't see through it. Setting it to zero will be fully opaque. So if you don't have an animation that loops properly, I would recommend just making it increase in transparency at the end and at the start so it just blends together a little bit more nicely. Now we'll get into the Z offset later because right now it's not applicable. Now the emission direction just changes in which way the particle will be distributed, but since it's just a thin little part like this, it doesn't really matter.
>
> Now lifetime is how long the particle will stay. So you set this to three. Let me just increase the size. it will stay three times as long. So if each loop is 1 second, this will stay for three seconds. Now if you increase the rate, this increases how often new particles will be emitted. The rotation, you can set a minimum and a maximum value. This just changes how the particles will be emitted, whether they have a random rotation. So if you just set this to like -30 and 30, you'll see that the textures will start having a random little tilt to them. Rotation speed affects the rotation throughout the animation. So you can see it turn a little bit as it plays. As you can see, they're turning now. Now speed affects how the particle will move. So if you set this to couple random values, now it's being distributed up. Set it to 30 and have some really fast ones and have the minimum at one. So there's really slow ones.
>
> Now the spread angle determines the angles at which particles may be randomly emitted measured in degrees, obviously. Now for the emitter shape. If the emitter shapes a box, then it will be emitted in a box-like shape. If the emitter is a cylinder, it will be emitted in a more cylindrical shape or something. I don't know. It's like a disc, it'll be emitted in a circular shape. If it's a sphere, then it will be emitted outwards in every direction. I would recommend just keeping this as a box. The shape in and out. Outward means it will go up. Inward means it will go down. In and out means it will go up and down at the same time. For acceleration, this affects how the particle moves further into its animation. So to 30, we'll start slow and then speed up. So this can be used to create nice little smoke trails like something like that. Just goes up and then slightly moves. Now for these properties, I don't really use them that much, but drag determines the rate at which particles will lose half their speed through exponential decay.
>
> If you have lock toart disabled, and if you move it, the particles will respawn slowly and won't stick to the part. But if you enable locked to part, then when you drag it, it will stick to it. That's good for things. Now, time scale affects how fast the animation plays. So, if you set this to half, you'll see it plays really slowly. But if you set it to one, everything plays faster. Now, wind effects drag is good if you want to use the global wind value to affect how your particles work. So, you can just go into wind and then just change how this works. So, that's a quick little rundown on all the properties. Now, this
>
> **[7:19](https://www.youtube.com/watch?v=87ElgplCRPY&t=439s) Creating fog and clouds**
>
> is how you actually create these effects. Hey, did you know that not even 5% of people who watch subscribe? So, if you found this video genuinely helpful, then it would mean a lot if you could help the channel grow. Back to the video. Let's start with fog. Now, to create a fog like effect like this, just quick little weird looking volutric. It looks better at night. You can see that these lights affect the fog. So, the way you do this is just create a large little plane. Add a particle emitter. Make the size really big. You can create a curve like this. And then set the transparency to very high, fading out at the beginning and the end. This way you can see through the fog a little bit. To get really dense fog, you want to increase the lifetime a lot and increase the rate a lot. Now, this will probably cause a bit of lag if you have a massive scene with this. Then you want to set a random rotation.
>
> Make sure it rotates a little bit and add just a little bit of speed so it spreads out a little bit. Now, for this effect, if you want like a foggy little scene, you do most of the things you did with this one, but just decrease the transparency even more. So that's pretty cool. Now, if you wanted something like this, something like this. Now, the downside of using particles is that it can take a while to get to its full effect. So, just be aware of that. But if you want these clouds like effect, what you can do is just have a whole lot of volume surrounding the main scene, but not actually over it, just around it. And do the same thing you did with this area right here, just on a larger scale. You want to increase the size of these to be massive. Then yeah, you can also add in these little point lights. This just creates a nice little lighting effect. Just add some more depth to the scene.
>
> **[8:54](https://www.youtube.com/watch?v=87ElgplCRPY&t=534s) Building fires and explosions**
>
> And yeah. Okay. Now to create these nice little fire and explosion effects. Basic principle. It's basically just having a lot of the same effect with a little bit of speed, a little bit of acceleration, and have it fade out. So for this one, these are the settings I used. You want to start a little smaller and get a little bit larger at the end. You want a lot of variation between the points. Same thing for transparency. You want to start completely transparent and make it visible, then make it fade out at the end as if it was smoke. I'm going to move on from this since it's not amazing. Move on to this one. This one's five effect stacked together. That's how you create really nice looking combinations. Now, it starts with a small layer. This one is just a layer of fire like this. Doesn't need to be that dense. Then it's a a beginning explosion effect. Then it's another explosion effect at the top just to create a little transition.
>
> And then it's a smoke trail at the very end. Just have it slowly fade out. Okay. Now, specifically, these are the effects I used for this bottom one. Just have the size massive, but have a slight variation. Have the transparency fade out as it gets towards the end of the animation. Just increase the rate a lot so there's a lot of explosions, but make sure the lifetime set at one so it doesn't loop multiple times. and just add a slight little amount of Y acceleration so it goes up a little bit. Add a little bit of X variation and Z variation if you want it to head a certain direction. Now, I would recommend decreasing the time scale of all these animations because they play just too fast. Normally, if you decrease that, it'll look like a smaller fire or larger fire. Now, for the second one, it's basically the same thing. You just want the size to be pretty high. You want the transparency to fade out.
>
> And it's basically the same principle just with a different texture and slightly higher. Then you want the fog. The fog works slightly different. It's not an actual fire texture, so it doesn't need any light emission. The size, you want it to be massive. Transparency, you want it to fade out, too. I personally like having the fog more transparent than these other textures, so it sits at the back more. Then increase the acceleration more. And since this will be smoke, you want to increase the lifetime to have a minimum of one and a maximum of three. The higher the lifetime, the further out it will trail, but you can create these weird little gaps that don't look too great in my opinion. Increase the rate a lot and all of that stuff. Now, a nice little trick you could do is adding a little light at the bottom. This just causes this effect, which I think looks better. It looks more lit up, like the fire is actually causing some light.
>
> I think it just looks a little bit more realistic with that nice little light falloff. Also, if the effects aren't stacking properly, as in you want the fire to show up before all these other effects, what you can do is increase this Z offset. So, the higher the number, the closer it will appear to you. So, let's just, for example, select this smoke. If I increase it to like 10, it will appear in front of all the other effects. So, you want to order this, set the smoke to zero, then just increase it as the effect goes on. So, you want the fire to be at like 10, then just layer it. Okay.
>
> **[11:59](https://www.youtube.com/watch?v=87ElgplCRPY&t=719s) Final scene composition**
>
> Now for this effect, this effect follows a lot of the same principles as the other one, but let's start with the base here. This is just one fire plane mixed with another fire plane just to create a nice little gradient and add some cool little variation to it. Then at the top here is a smoke plane because without it, the scene just feels a little more empty. So adding a little bit of smoke makes it look quite a bit better and quite a bit more realistic. Now the smoke's pretty similar to the other one. It's just playing at a faster speed since it's a smaller flame. And yeah, now having all of these particles does cause some lag as you can see. So I would just be aware I wouldn't add this much. Now for this window, it's just a fireball. It's a square with a whole lot of fire texture. But since this texture loops, you can increase the lifetime a little bit. Increase the rate. Don't need to go over the top with it or anything.
>
> Then you can add in a light. And this just adds some nice little light emission. So it creates a cool little effect as if the fire was actually casting light. For the roof, it's the same principle, but you can add some more smoke since all of this area as opposed to this little smaller area. Just looks a little bit better. And yeah, I'll be linking all of these in the description. If you want to look more into it or use it in your own builds, you're welcome to do that. Anyways, goodbye
