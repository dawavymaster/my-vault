> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make VOLUMETRICS in Roblox"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-lighting-atmosphere, topic-vfx-particles, topic-optimization]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=GbVhFtF_3wQ
video_id: "GbVhFtF_3wQ"
original_title: "How to Make VOLUMETRICS in Roblox"
date: 2026-10-03
duration: "16:32"
duration_seconds: 992
views: 161789
likes: 4772
comments: 105
chapters: 6
quality: keep
quality_score: 34.9
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make VOLUMETRICS in Roblox

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=GbVhFtF_3wQ) · 2026-10-03 · 16:32 · 161,789 views · 4,772 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-GbVhFtF_3wQ-03_00071s_part-mesh-volumes.jpg|480]]

## Summary

Roblox has no real volumetric lighting, so this video fakes **god rays and light shafts** three ways and compares their cost:

1. **Stacked transparent planes** (parts or meshes).
2. **ParticleEmitters**: cheap and soft.
3. **Stacked Beams**: the best-looking because they take shadows, but the most expensive.

For plain fog, `Atmosphere` is the cheapest option. The last chapter shows his free camera-following volumetric script (see the flag below).

## Key steps

**1. Part/mesh volumes**
1. In Blender: add a plane and an **Array** modifier set to **Relative Offset 0** on X/Y with a constant Z offset, then raise the **Count** to stack planes. Export **FBX**.
2. In Studio: import it, **Ctrl + U** to ungroup, set **DoubleSided** on, and set **Transparency ≈ 0.9 or higher**.
3. In his tests, **parts** in the stack picked up shadows and point lights better than **meshes**. This is his observation and isn't stated in the docs.

**2. Particle volumes**
1. Put a ParticleEmitter in a part sized to the light shaft.
2. Set **LightInfluence = 1** so the particles take the scene's lighting and shadows.
3. Set the Transparency sequence to about 0.85, with the first and last keys at 1 so particles fade in and out. Keep the Size large.
4. Long **Lifetime ≈ 15**, **Rate ≈ 50**, low **Speed (< 10)**, and widen **SpreadAngle**.
5. He measured about **5k triangles in one draw call**, which is cheap.

**3. Beam volumes**
1. Add two Attachments and a Beam (**Attachment0 / Attachment1**). Rotate the attachments **90°** so the beam faces sideways.
2. Set **LightInfluence = 1** and **Width0 / Width1 ≈ 100**.
3. Duplicate the beam/attachment pair in **1-stud steps** to build up depth, with each beam very faint (**Transparency ≈ 0.996**).
4. Beams catch shadows best, but each beam is its own draw call.

**Tuning:** if the scene gets too bright, lower `Lighting.ExposureCompensation` and raise ColorCorrection **Contrast**.

## Settings and values

| Method | Property | Value (as shown) |
|---|---|---|
| Planes | `MeshPart.DoubleSided` | true |
| Planes | `Transparency` | ≥ 0.9 |
| Particles | `ParticleEmitter.LightInfluence` | 1 |
| Particles | `Transparency` | ~0.85 in the middle, 1 at both ends |
| Particles | `Lifetime` / `Rate` / `Speed` | 15 / 50 / < 10 |
| Beams | `Beam.LightInfluence` | 1 |
| Beams | `Width0` / `Width1` | ~100 |
| Beams | `Transparency` | ~0.996, duplicated every 1 stud |
| Fog | `Atmosphere.Density` | low; cheapest option |

## API check

- `MeshPart.DoubleSided`, `ParticleEmitter.LightInfluence` / `Lifetime` / `Rate` / `Speed` / `SpreadAngle`, and `Beam.Attachment0` / `Attachment1` / `Width0` / `Width1` / `LightInfluence` / `Transparency` all exist and are current in the Creator Docs.
- `Lighting.ExposureCompensation` is current.
- Triangle and draw-call counts are from his scene; measure your own with the MicroProfiler or the Render stats.

> [!warning] Third-party script
> The final chapter promotes a free camera-attached volumetric script from his Discord and the Creator Store. It was **not reviewed or run** for this note. If you use it, read every line first; see TikTok - whyitsjohnny - Check Free Models for Hidden Scripts. The video also plugs a community event and an asset-store sale.

## Chapters

- [0:00](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=0s) Intro
- [0:26](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=26s) What are Volumetrics?
- [1:03](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=63s) Part/Mesh Volumes
- [5:44](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=344s) Particle Volumes
- [10:44](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=644s) Beam Volumes
- [14:43](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=883s) Custom Volumetric Script

## Keyframes

![[theicedguy-GbVhFtF_3wQ-03_00071s_part-mesh-volumes.jpg|360]]
[1:11](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=71s)

![[theicedguy-GbVhFtF_3wQ-04_00212s.jpg|360]]
[3:32](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=212s)

![[theicedguy-GbVhFtF_3wQ-06_00496s.jpg|360]]
[8:16](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=496s)

![[theicedguy-GbVhFtF_3wQ-07_00652s_beam-volumes.jpg|360]]
[10:52](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=652s)

![[theicedguy-GbVhFtF_3wQ-08_00779s.jpg|360]]
[12:59](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=779s)

![[theicedguy-GbVhFtF_3wQ-09_00891s_custom-volumetric-script.jpg|360]]
[14:51](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=891s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - Lighting and Post-Processing
- Art - VFX and Particle Recipes
- Guide - Beam and Trail VFX
- Skill - VFX and Particles
- Reference - Performance Checklist
- [[YouTube - TheIcedGuy - MASTER Roblox Lighting With This Video]]
- [[YouTube - TheIcedGuy - How to Make Realistic Fire & Smoke in Roblox Studio]]
- [[YouTube - RobloxCreators - How to add rain to Roblox games]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=0s) Intro**
>
> What is the secret to realism in games? If you said the lighting or the models or even the textures, you would be right. But do you know what else is pretty cool? Volumetrics. If you have a bland-looking scene, just slap on a volume and it becomes photorealistic in a second. But how can I make this? You might be wondering. Well, I'm going to be showing you three different methods, all with different uses. And stay until the end to see how you can easily add optimized volumetrics
>
> **[0:26](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=26s) What are Volumetrics?**
>
> to your own game. But what are volumetrics? Well, volumetrics in games is the effect you see when light passes through dust, fog, or smoke. Most notably seen in sun rays. In real life, this is caused by thousands of small particles scattering and absorbing light. However, matching this in game engines would be terribly laggy. So many ways to replicate this effect have been created. What most methods use is an approach of transparent layers creating a gradient-like effect that will highlight shadows and lights. But it's important to understand that this effect is fundamentally created by layering multiple objects. So some amount of lag will always be generated.
>
> **[1:03](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=63s) Part/Mesh Volumes**
>
> Let's begin with method one, part volumes. Part volumes are basically just a whole lot of semi-transparent parts just stacked on top of each other like this. And because each of them are slightly transparent, by stacking this it slowly becomes more and more opaque. So you can create different effects and you can create different levels of optimization by changing the gap between each part. And of course, having more parts causes more lag, but can create a better effect. So as you can see here, there are multiple different layers stacked on top of each other. This one has the most parts and is very dense. And it's honestly a little too dense because you can hardly see the shadow fade and creates this weird lighting effect. And it's just very laggy. So I would say the sweet spot is one of these. Now another way you can do this is through creating a mesh. And the way you can do this is by going into Blender, deleting the default cube, do shift A, add in a plane, go to this plane, add in a modifier, select array, then do offset, set this to zero, then set the Z as much as you want.
>
> The higher the count and the greater density will create a better effect, but will cause more lag. So, you need to find a sweet in between. Then, once you have your desired amount, go into file, export FBX, and simply just export it and bring it into Roblox Studio. And once you're in Roblox Studio, you can go up to right here, select the FBX you just exported, then import. It'll be grouped as a model, so what you can do is just do control U to ungroup it. You can name this if you want to. Then, make sure it's double-sided. Then, all you have to do is set the transparency to as high as you like. I recommend doing at least 0.9 and probably even more than that. As you can see, there's already a bit of a volume going here. And what you can do with these part volumes is instead of just orientating it one way, you can rotate it and align a whole lot of different parts, so this effect works from every angle.
>
> Because, if you look at this head-on, the volume doesn't work as well as when you're viewing from the top. The mesh can also be rotated like the parts and fit any axis. Okay. And now, the color also dictates how the volumetric will work. So, if you set this to a darker color, it starts to be a little bit more clear, starts to fade out a little bit more. But, if you set it too dark, then it becomes like a void-like effect. And what the part volume is the best at is creating precise casts like this. So, if you have a window, for instance, you can quickly create a cast like that. But, where it lacks, thank you, but the main drawback is creating massive scenes like this because the shadows don't properly cast across the volumetric. But, it's great for isolating singular areas. When you're doing lights like this from the window, what I recommend doing is simply grabbing your mesh, bringing it to the window, see where the light ends, which is right here, then orientating it so it aligns it as close as possible.
>
> As you can see, the window ends right here and the light ends right here. What you want to do is orientate this to get as much of the volume as you can into the light without wasting any of it. That way you can optimize it as much as you can. So, since it ends right here, I want the very edge of the volume 10 right there and simply just rotate it to fit the window. And that's where this type of volumetric really shines. Now, again, the main drawback, large outdoor scenes and the optimization. Because if we look at the scene triangle count, as we can see, this right here takes up a decent amount of triangles and a decent amount of draw calls. This is basically just a whole lot of parts just smooshed together, which creates a whole lot of triangles, which isn't great for optimization. Now, if you wanted to use this great fog, you can because it's great at just creating a subtle little falloff at the end.
>
> Now, this example is pretty extreme, but then again, you know what else creates a nice even fog? It's the atmosphere in the lighting. If you ever want to create fog easily and optimized, just use the atmosphere in the lighting tab cuz this will basically create any simple fog effect you want without using thousands of triangles. And if you were wondering, using meshes for volumetrics does not capture light. As you can see with this point light, the volumetric doesn't capture, it doesn't enhance it any way. It simply just adds a box of fog. Okay, so I was just editing and then I thought about something. What if the mesh and the part volumes actually behave differently for some reason? And it turns out they do because shadows are caught with the part volumes and they're not with the mesh volumes for some reason. I don't know why. If someone can comment explaining why, that would be very helpful.
>
> And also, part volumes capture the light of point lights as well, which is also interesting. Well, yeah. Sorry for the interruption, but I'm currently hosting
>
> **[5:44](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=344s) Particle Volumes**
>
> a 10,000 Robux game event. And for this event, you don't even need to make a game from scratch like a game jam. I just want to see my community's cool creations and make a video about them. So, if you find this interesting or want more information, then join my Discord. Now, particle volumes are simply a particle that creates a volume. Now, the way I do this is by adding a particle emitter into a part. You do this just by clicking this button right here and just typing in particle emitter, then boom. Then the settings I would recommend is setting the light influence to one. That way the light influence is at the maximum and most of these are the default settings. Now, the size we'll get into later. Now, for the transparency though, for particles, I recommend keeping the start and the end at zero. That way you don't see them flicking in and out like that cuz that's pretty distracting. And for the rest of it, you want it to be pretty transparent.
>
> The amount of transparency you add here will, of course, change the amount of transparency you have down there. If you set this to like 0.5, then you can see it's very dense and it's very opaque. There's not much transparency going on in that center bit. But if you increase this, it becomes less dense. There's more transparency. You can actually see through more. You should find a happy medium between the amount of particles you have and the transparency. Cuz the more particles, the more opaque it'll become and the less particles, the more transparent it'll become. So, for this instance, I'm just going to leave it at 0.85. And if you really wanted to, you could drag out another value about like right here. You want this to also be 0.85. Now, this will be the same value. The way you can make these particles more or less dense is changing the size. Now, by changing the size, it simply makes the particles larger.
>
> So, more of them interact with each other. Because if you have a small particle, it won't take up as much space. Therefore, it won't interact with as many particles. And another way to make this more or less dense is increasing this lifetime. Now, this lifetime sets how long the particles will exist in the world for. So, if you set this to 15, each particle will last for 15 seconds. But if you set this to one, they will disappear quite a lot faster. See, they won't even escape this little region here. And then the rate is how quickly particles spawn in. So, if you set this to 50, 50 particles will spawn in each second. And then those 50 particles will last for 15 seconds because of this lifetime. So, the amount of particles adds up fast. Then, the speed here will basically determine how large the volume will be. So, if you set this to 30, you can see it spreads out a whole lot more. But, you usually never want it to be this fast because you can see the particles moving and it ruins the illusion of of a volume.
>
> So, I recommend keeping this below 10. Then the spread angle, I recommend increasing a little bit so that way it shoots out a little bit more. Now, each one of these volumes has a different value associated with them. And you can create different effects, but keep in mind each one will have different levels of optimization. If you look right here, the scene triangle count is largely particles. But, all things considered, this many particles only creating 5,000 triangles isn't that bad. And it only creates one draw call, which is even better. But, it's when you get to larger scenes like this, it's when the triangle amount starts to get out of hand. Now, one area that particles lack is creating nice shadows. While you can kind of see some effects going on between the trees, it really creates an un inspirational effect, especially if you actually go into the fog, everything gets way too dark.
>
> And with the larger scenes, you get start to see some weird clipping effects where particles start loading in weirdly. But, the main benefit for using particles is that you can actually animate them to create nice smoke and fog effects. So, for instance, as you can see here, the fog is subtly moving, which creates a very nice effect. If you've seen my particle tutorial, you know you can create nice environments like this with a massive volumetric scene. But, another drawback with particle lighting is that it can take a long time for the particles to actually load in. Because if you look away for long enough, then the particles themselves will actually despawn. Because of this, quick effects can take some time. And for indoor environments, I would simply just never recommend using them. Now, it can also really work well for massive scenes like this where you want to create a nice little foggy effect on a hill.
>
> Again, if you go too far, it can create these artifacts that look very weird. But, it is one of the most optimized options. Now, one of the areas that particle volumes shine the best in is actually interacting with light. As you can see here, the particles take the color of the light. And using this, you can create some very cool effects. This works best, for instance, if you have like a car headlight or something you need to illuminate at night. It adds a nice little glow to it. And if you were to do this, what I recommend doing is setting the light very bright and making the range pretty small. Make sure it doesn't clip to the edge or exceed the volume amount, or else you'll see the borders of the volume because it might ruin how it looks. Did you know, you're over halfway through this video. So, if you found it at all helpful so far, it would mean a lot if you could help me reach my goal of 10,000 subscribers before the end of the year.
>
> Also, my asset store is having a 25% sale this week. So, check the link in the description for some tailor-made Roblox assets.
>
> **[10:44](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=644s) Beam Volumes**
>
> Now, using beams for volumes is very similar to using parts or meshes for volumes. But, instead of using triangles or parts, it uses beams. So, the way I would typically make it is adding in a part. Then, into this part, you should add in a attachment and name this attachment attachment one. Then, with this attachment up, what you should do then is duplicate this attachment and name this attachment attachment zero. Then, just drag that attachment down. You can also just set this part to transparent. Then, what you should do is add in a beam. And for this beam, set the attachment one to attachment one and set the attachment zero to attachment zero. Then, you might be wondering, "Why don't I see the beam?" And the reason is, you need to actually rotate these attachments 90 degrees. That way, you'll be able to see it. And another thing I recommend doing is going into this gear icon and going down to constraints and selecting that.
>
> That way, you can easily view the attachments. This is the basic setup you need. And what I recommend doing here is making sure the light influence is set to one. Then, set this transparency to as light or dark as you want. I usually keep it at .5 while I set the scene up. You can use face camera in certain instances, but I'm going to keep this flat for now. Set this width zero and width one very large. Something like a hundred will work. And while you're at it, you can set this top attachment to as tall as you like. Something like that will work. Then, all you need to do is simply duplicate this and bring it out. And make sure that the amount you bring it out is equal every time. For this example, I'm doing one stud. And then, just simply repeat this action until you have a large enough volume. Once you're happy with the size of your volume, you can just simply select all of these beams, then edit the transparency.
>
> Again, I recommend doing very, very high, like 996. We'll do that. As you can see, the volume is finished. Now, similar to the mesh volume, this only works from one certain angle. If you go at it from the side, as you can see, it's less effective. But if you go from the front, it still works. So, the way to combat that again is simply to duplicate this and rotate it. That way, it covers all of the axes. But again, that will cause more lag. Now, this can work very well in indoor scenes where you want the windows casting out light, like this. It can also work very well by just using it as a volume. Because it will highlight the light better than every other method we've tried. The area it works best in is capturing shadows outside. As you can see here, the trees are casting shadows, and the beam volume is actually picking up that data and creating realistic volumetrics. But unfortunately, the main drawback for this method is the amount of draw calls it takes.
>
> Because each beam takes up its own draw call. If you use a lot of beams for your volume, it will add a whole lot of draw calls, which takes up a whole lot of memory and creates a lot of lag in your game. But, it does create the best results. Now, as you can see here, using beams also interacts with point lights and captures the lighting around it. So, as you can see here, the higher the brightness, the greater the effect usually. And you can use any color you want, of course. But, this effect works best if the light is larger. As you can see here, it creates a less rough, little rounded edge compared to this one, where you can see like the little boxel pieces. Even though these two lights have the same brightness value, the larger one is significantly more bright. And this effect gets immediately cut off once the volume ends, which could create a cool effect. Now, the uniqueness of using point lights is that you can actually capture the shadows within the volume.
>
> So, as you can see here, this point light's casting off light and you can see how the volume warps around it. It can create some cool effects. Even though it looks pretty rough and not perfect, it still is pretty cool. And this is how it looks using spotlights and surface lights. As you can see here, it just follows the emitted light. Now, I actually had no idea that it actually curves at the top for spotlights. So, that's pretty cool, I guess. Now, let's talk with an expert
>
> **[14:43](https://www.youtube.com/watch?v=GbVhFtF_3wQ&t=883s) Custom Volumetric Script**
>
> that made a simple script that creates optimized volumetrics, no matter where you look. And the entire thing is like fixed onto your camera, so you don't have to worry about performance. Just a lot of beams connected to the camera, like a like a FPS view model. And I like scale the fog beams attachments for it to like fit the viewport and the FOV. The amount controls how many beams are on the view model, color determines the color the beams, and spreadable determine the amount of like distance between the beams. So, like if you have like a high distance, like like let's say like five studs, each beam will like be five studs apart. And like tighter the spread is, the more smoother it'll look. Well, if you want that distance, you have to increase either the spread or the amount. And the transparency is basically just transparency. Okay. So, what you want to do is once you go into the Discord server, go down to public resources, click on the simple volumetric fog, and click on this link right here.
>
> Then, you should be brought to the Roblox Creator Store. And right here, there should be something called, I think, get item or something like that. You just click on that. Then, go into Roblox Studio, click on toolbox. If you go into my models, it should be right here. It should be brought into your workspace, and just drag the script down into starter player scripts. Then, you can adjust all these different attributes depending on your scene. So, I'll probably set the color to about 200 each. Then, you can test it and see how it looks. And if it's a little too bright, what you can do is go into this lighting tab right here, scroll down to the exposure compensation, and just turn it down a little bit. Then, what I also recommend doing is just slightly increasing your contrast, so it doesn't look washed out or anything. And yeah, that's it.
