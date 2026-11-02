> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Simple Explosion VFX with ParticleEmitters"
tags: [source/youtube, lesson/video, type/technique, guide, topic-vfx-particles, art-assets]
creator: "@MoldySugar2205"
platform: youtube
url: https://www.youtube.com/watch?v=i7NOk8jyYRY
video_id: "i7NOk8jyYRY"
original_title: "Simple Explosion Quick And Easy Roblox VFX Tutorial"
date: 2026-03-01
duration: "4:42"
views: 17126
likes: 390
comments: 36
chapters: 9
transcript_source: youtube manual subtitles (en)
reviewed: 2026-10-24
---

# Simple Explosion VFX with ParticleEmitters

From [[@MoldySugar2205 Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=i7NOk8jyYRY) · 2026-03-01 · 4:42 · 17,126 views · 390 likes

> Reviewed 2026-10-24: about 8 months old (inside the 12-month window). ParticleEmitter properties and the curve editor are unchanged, so it's still accurate.

## Summary

A 4.5-minute beginner explosion recipe: one ParticleEmitter on an Attachment, made to glow and freeze in place, with a flipbook texture, random rotation and eased size/transparency curves. Then layer more emitters (stacking) until it reads as an explosion, and emit them all at once. It openly calls this a starter method ("flipbook merchant") rather than hand-made VFX.

## Key steps and settings

1. **Base:** transparent Part → **Attachment** (keeps the effect in one spot) → ParticleEmitter.
2. **Glow:** Appearance → **LightEmission 1**, **LightInfluence 0**.
3. **Freeze in place:** Lifetime **1**, Rate **1–2**, Speed **0.001**. Then set Size to taste.
4. **Texture:** pick an impact **flipbook** (VFX Studio plugin → Textures → Impact → Flipbook in the video). Raise Size and Brightness.
5. **Randomise:** Rotation **-360 to 360** and RotSpeed matched to the effect's speed (5 for a short burst), so each emit looks different.
6. **Curves:** open the Size sequence (range ~20) with **Ease Out Exponential** (small → big fast) and the Transparency sequence with **Ease In Exponential** (fade out late).
7. **Stack:** duplicate the emitter, swap the texture, repeat. It looks cluttered while editing, so select all and Emit to judge the whole effect, then remove or tweak layers.

## Caveats and checks

- Rate 1–2 is only for previewing. In a game, set Rate 0 and call `emitter:Emit(n)` from a script on the hit, or the explosion loops forever.
- Stacking many big flipbooks with LightEmission is expensive on mobile. Keep the layer count low and check the particle budget (see the performance note).
- Re-using store flipbooks is fine for learning; for a commercial look, make your own textures.

## Keyframes

![[moldysugar2205-i7NOk8jyYRY-04_00049s_emission.jpg|360]]
[0:49](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=49s)

![[moldysugar2205-i7NOk8jyYRY-05_00071s_textures.jpg|360]]
[1:11](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=71s)

![[moldysugar2205-i7NOk8jyYRY-06_00093s_rotation.jpg|360]]
[1:33](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=93s)

![[moldysugar2205-i7NOk8jyYRY-07_00128s_graph.jpg|360]]
[2:08](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=128s)

![[moldysugar2205-i7NOk8jyYRY-08_00171s_stacking.jpg|360]]
[2:51](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=171s)

## Chapters

- [0:00](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=0s) Intro
- [0:08](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=8s) Setup
- [0:14](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=14s) Appearance
- [0:42](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=42s) Emission
- [1:06](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=66s) Textures
- [1:25](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=85s) Rotation
- [2:00](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=120s) Graph
- [2:43](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=163s) Stacking
- [3:45](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=225s) Outro

## Related

- Channel: [[@MoldySugar2205 Profile]]
- [[YouTube - MoldySugar2205 - 2D Particle VFX for UI with Emitter2D]]
- [[YouTube - MoldySugar2205 - Sync VFX to Animations with Animation Events]]
- [[YouTube - MoldySugar2205 - Tween Mesh VFX with JV Mesh Player]]

**In the vault:**

- Skill - VFX and Particles
- Art - VFX and Particle Recipes
- c_hit_impact_vfx
- particle_texture_basics
- n_particle_emitter_rules_perf
- e_beams_and_particle_shapes
- TikTok - whyitsjohnny - VFX Studio Plugin for Making VFX

> [!note]- Transcript
> _Three of the four videos have creator-written subtitles (so spelling is the creator's own); the mesh-tween video uses YouTube auto-captions ("tweeting" = tweening, "spyro"/"viral" = Spiral, "BFX" = VFX, "slay mesh" = PlayMesh). Links are removed and other creators' names are replaced._
>
> **[0:00](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=0s) Intro**
>
> Hello everyone this is a quick tutorial on how to make a decent quality explosion vfx with VFX Studio If you don't have vfx studio check out my tutorial
>
> **[0:08](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=8s) Setup**
>
> on it or download it from the description. First make a part, make it transparent,
>
> **[0:14](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=14s) Appearance**
>
> add an attachment so the explosion stays in one spot and add a particle emitter. Now instantly what you should usually change especially when starting and not knowing coloring is to just have light emission set to 1 in Appearance and youll see this nice glow. now set light influence to 0.
>
> **[0:42](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=42s) Emission**
>
> Now to actually have it explode I always use these emission properties. Set lifetime to 1, set the rate to 1 or 2, and the most important change the speed to 0.001 so its frozen in place. so now resize it however you want and this is where you can be a Flipbook merchant but thats aight especially when starting.
>
> **[1:06](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=66s) Textures**
>
> Textures: Open up VFX Studio where all the textures are and go to textures and ill be using the impact tab, now switch from All Too Flipbook and youll see all these moving textures which are animated textures called Flipbooks. Now to make it look way cooler and more random ill set the size higher
>
> **[1:25](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=85s) Rotation**
>
> first and the brightness higher. Now ill make the rotation and rotation speed random in Emission, 360 to -360 is usually the best and consistent. for the speed make sure it matches your effect based on how quick it is, ill only do 5 cause its pretty short. now when you emit it rotates randomly on a different position which is perfect for an explosion. Now ill change the color and add a graph for this. where the emit panel was click on the
>
> **[2:00](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=120s) Graph**
>
> line and a graph will open at the top right. set the range to 20 just for a small size up. Now for an explosion you want a fade out and an increase from small to big in size so the graph i usually use is Ease Out Exponential because its the cleanest and looks the best for explosions usually also make sure to click the plus and look for size and click. now for transparency Ease In exponential is usually the one i use too. make sure to click the plus and hit transparency also.
>
> **[2:43](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=163s) Stacking**
>
> Now with all of the you can start stacking but you need to be careful with this otherwise you will be called out for it if your making something for someone but you should be fine. So to do this close the graph panel and enable your effect. Now open up the textures again. With that you can start stacking textures or flipbooks depending on what fits best just duplicate the particle and change the texture. when stacking itll look extremely cluttered but just keep going because when you select all of them and click emit they all come together so choose what you think looks cool and edit after. Now you should have something that looks decent, otherwise keep either stacking or removing flipbooks or regular textures till your effect looks good or decent and just keep repeating this. Soon you wont have to rely on emission and low quality textures but this is the simplest way to make one and learn I found out.
>
> **[3:45](https://www.youtube.com/watch?v=i7NOk8jyYRY&t=225s) Outro**
>
> Ill be posting more tutorials to show cooler vfx and how to make them but this is basically how i started if you look at my older videos alot of my effects are just explosions. Anyway If you found this helpful like and subscribe but otherwise tell me what to improve for later videos and ill see you all next time.
