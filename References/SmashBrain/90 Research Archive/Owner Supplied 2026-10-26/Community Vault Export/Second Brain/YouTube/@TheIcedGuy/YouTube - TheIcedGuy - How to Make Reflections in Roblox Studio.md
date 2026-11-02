> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Reflections in Roblox Studio"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-lighting-atmosphere, topic-interior-design, topic-building-parts]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=om112zl8c-s
video_id: "om112zl8c-s"
original_title: "How to Make Reflections in Roblox Studio"
date: 2026-07-10
duration: "5:17"
duration_seconds: 317
views: 21376
likes: 1292
comments: 57
chapters: 6
quality: keep
quality_score: 18.1
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make Reflections in Roblox Studio

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=om112zl8c-s) · 2026-07-10 · 5:17 · 21,376 views · 1,292 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-om112zl8c-s-01_00004s_introduction.jpg|480]]

## Summary

Three ways to get reflections in Roblox:

1. **Mirror-like MaterialVariants** (white metalness, black roughness). These work mainly in **interiors**.
2. An undocumented **Glass + Highlight trick** that gives a warped, glassy pseudo-reflection outdoors.
3. **Layered puddle meshes**: the glass-trick part sandwiched between a masked SurfaceAppearance on top and a ground texture below.

## Key steps

1. **Mirror material:**
   - make a **MaterialVariant** with a **white MetalnessMap** and a **black RoughnessMap**, which gives a chrome or mirror look;
   - apply it through MaterialService or the Material Manager;
   - a flat-colour normal map keeps it perfectly flat, and a real normal map warps the reflection;
   - grey roughness or lower metalness dulls it;
   - you can paste a ready folder of variants into **MaterialService**.
2. **Why interiors:** reflections sample the environment, so they look convincing indoors but weak outside.
3. **Outdoor trick (as shown):**
   - a **Glass** material part with **Transparency of at least 2** (he says "up to 200 or something");
   - add a **Highlight** with FillTransparency and OutlineTransparency both 1;
   - the result is a slightly magnified, warped glass look, and a higher Transparency (e.g. 30) warps it more;
   - he then **disables the Highlight** and says the effect stays, so you can stack many without hitting the Highlight limit.
4. **Puddles:**
   - in Photopea, a ground texture with a **raster mask** that cuts puddle holes, background at 30-40% transparency;
   - a **normal map** from an online generator (bias ≈ 70);
   - in Studio, stack thin layers: masked top MeshPart (SurfaceAppearance, AlphaMode Transparency, normal map) → the **glass-trick part** just under it → a copy with the solid ground texture at the bottom;
   - lower the reflective part's Transparency to change how strongly it reflects; player models show in it too.

## Settings and values

| Goal | Setting (as shown) |
|---|---|
| Mirror | MaterialVariant: Metalness white, Roughness black, flat normal |
| Dull metal | Roughness grey or lower Metalness |
| Outdoor warp/shine | Glass part, Transparency ≥ 2 (≈ 30 for more warp), Highlight Fill/Outline Transparency 1, then Highlight disabled |
| Puddle stack | top: SurfaceAppearance AlphaMode Transparency + normal · middle: glass-trick part · bottom: ground texture |

## API check

- The `MaterialVariant` maps and `MaterialService` are current.
- `BasePart.Transparency` is documented as **0 to 1**, so "Transparency 2" is an out-of-range value whose effect is undocumented. It may change or stop working; treat it as a hack.
- The Creator Docs' current Highlight limit is **255 simultaneous Highlights** on the client; extras are silently ignored. He says 50, which is out of date. The claim that a **disabled** Highlight still leaves the effect is his observation and is not documented.
- `SurfaceAppearance.AlphaMode` = Transparency for cut-outs is confirmed.

## Chapters

- [0:00](https://www.youtube.com/watch?v=om112zl8c-s&t=0s) Introduction
- [0:15](https://www.youtube.com/watch?v=om112zl8c-s&t=15s) Basic material setup
- [0:40](https://www.youtube.com/watch?v=om112zl8c-s&t=40s) Refining reflections
- [1:50](https://www.youtube.com/watch?v=om112zl8c-s&t=110s) External reflection tricks
- [2:31](https://www.youtube.com/watch?v=om112zl8c-s&t=151s) Creating custom puddles
- [4:53](https://www.youtube.com/watch?v=om112zl8c-s&t=293s) Final tips

## Keyframes

![[theicedguy-om112zl8c-s-01_00004s_introduction.jpg|360]]
[0:04](https://www.youtube.com/watch?v=om112zl8c-s&t=4s)

![[theicedguy-om112zl8c-s-02_00022s_basic-material-setup.jpg|360]]
[0:22](https://www.youtube.com/watch?v=om112zl8c-s&t=22s)

![[theicedguy-om112zl8c-s-03_00048s_refining-reflections.jpg|360]]
[0:48](https://www.youtube.com/watch?v=om112zl8c-s&t=48s)

![[theicedguy-om112zl8c-s-04_00118s_external-reflection-tricks.jpg|360]]
[1:58](https://www.youtube.com/watch?v=om112zl8c-s&t=118s)

![[theicedguy-om112zl8c-s-06_00300s_final-tips.jpg|360]]
[5:00](https://www.youtube.com/watch?v=om112zl8c-s&t=300s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - UV Unwrapping and PBR Texturing
- Art - Lighting and Post-Processing
- Art - Map Environment and Interior Design
- [[YouTube - Kingkade3D - Stud Textures with MaterialVariants]]
- TikTok - dminer_rbx - Highlight Objects on Hover
- [[YouTube - TheIcedGuy - MASTER Roblox Lighting With This Video]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=om112zl8c-s&t=0s) Introduction**
>
> Okay, so this is how to make reflections like this and this in Roblox Studio. Let's begin. Do you want to learn how to make these reflections? Well, before we begin, it's important to know that these only work on interiors. If you bring them outside, it will just reflect the skybox. But inside, they look pretty cool. But how do we make them? So first,
>
> **[0:15](https://www.youtube.com/watch?v=om112zl8c-s&t=15s) Basic material setup**
>
> you want to make a new material variant. So go up to here, click on the material manager, and then create material variant. Add that, find it. Now, all we need is to change the metalness and the roughness map. The metalness, you want to import or use a white image. And for the roughness, you want to import or use a black image. And if I just duplicate this, apply it, you see that it's reflective. And that's really it. But there are a lot of cool little things that you can do to tweak the texture. Like as you can see all of these here.
>
> **[0:40](https://www.youtube.com/watch?v=om112zl8c-s&t=40s) Refining reflections**
>
> Let's first talk about the normal maps. Now, the normal maps warp how the light is reflected. So I would only recommend using these in very specific circumstances. So you can see it can create some pretty weird-looking results. Now, to get normal maps, all you want is one of these colors and just plug it into the normal map. Just copy the decal and paste it in here. Then you wait for it to load, and it will create a normal map. Now, all of these different colors will warp the reflection differently. Now, to create these different variants like this, like a little less sharp, a little more dull, what you want to do is to darken or lighten the color of the roughness and metalness maps. Now, to do that, as you can see here, the roughness is gray instead of black, and that creates a more dulled, a less sharp result. Now, to make it dull out like this, what you want to do is decrease the metalness.
>
> As you can see here, this just goes through the gradient, slightly less reflective each time. So I would recommend creating a little color palette like this, and then just plug in the decal values into the materials to see how they look. Now, I will be making some model and linking it in the description. So if you want to know how to quickly create these materials, just open up the model I linked, go to this folder, select all of these, copy it, then just paste it into the material service, then you'll see all of these pop up. That's how to
>
> **[1:50](https://www.youtube.com/watch?v=om112zl8c-s&t=110s) External reflection tricks**
>
> quickly do it. Okay, so if you want reflections that reflect outside, you'll have to do a couple little tricks. First, just add in a part, just scale it like that. Then, make sure this part is set to a glass material like that. Then, make sure the transparency is two. Has to be at least two. You can go up to 200 or something, but it has to be at least two. Then, go in and add in a highlight. Then, set this highlight transparency to one, the outline transparency to one, and boom. As you can see, there's a weird little effect going on as if it's like magnifying it a little bit. To increase this effect, you can go into this part transparency. Just set this to like 30. You see it becomes more distorted, more warped, creates a weird little reflection. But, there are ways to improve this. So, first we need
>
> **[2:31](https://www.youtube.com/watch?v=om112zl8c-s&t=151s) Creating custom puddles**
>
> to make a custom material. So, you can just Google in. I'm just going to do an asphalt texture. Then, just download any of these. I'll just do this one. Save it. Then, go into a photo editing software. I'll be using Photopea. Then, just open up that texture you downloaded. Here it is. Now, to create a puddle-like effect, you want to add in a little transparent areas. Now, the way I typically do that is I just duplicate this, hide that, add in a raster mask. Then, I select this brush, make sure it works good, increase the size a little bit, just create little splotches like this. Okay, that's good enough for me. If this was for an actual game, obviously, you could spend more time. Then, I just add in a little dodge and blur to feather out the edges a little bit better. The more you do this, the more subtle the puddle will look, the less drop-off it will have. Then, for this background one, you want to set it to like about 30% transparency like that.
>
> Yeah, honestly, set it a little bit more. Set it to like 40. Okay, then just download this texture. And another thing you can do is create a normal map. So, to do that, go into this website. I'll link it below in case you want to use it. So, just load in the image you created. Then, I like increasing the bias a little bit. I'd say about 70 works. Just save it. Also, create a normal map of just a regular texture without the holes in it. Save that, too. Okay, once you're back here, add in a mesh part to workspace. Now, I add in a mesh part instead of regular part because I can add in a surface appearance, which is what I want to use for this. Go to surface appearance and on the color map add in that image you just downloaded and wait for it to load. Okay, once it loads in like this, you can increase this part size as much as you want. Okay, make sure the alpha mode is set to transparency, let that load.
>
> Now you can also add in your normal map, so just add in the image, choose the file, like that. That way it creates just a little bit more depth. Okay, once you're done with that, what I typically do is make this pretty thin. Now we want to use this reflective material that we made before. Make sure this is scaled accordingly. Okay, then also make this one thin, too. Then what we want to do is move this one on top of that transparent material, like that. You can already see that there are some reflections going on, but what I typically do is duplicate this material and make this surface appearance the original image without any holes. So just add in the normal and the original image, then you'll see the holes go away. Okay, now with this texture, you want to drag it underneath the top layer and the reflective layer, so it's at the bottom, like that. And there you go, that's how you make it.
>
> Now to change
>
> **[4:53](https://www.youtube.com/watch?v=om112zl8c-s&t=293s) Final tips**
>
> how it reflects, you can always just decrease its transparency. There you go. Player models will reflect in this as well, so that's another neat bonus. Also, what you should do with the reflective part, since it has a highlight, Roblox Studio only limits 50 highlights, so what you can do is just disable it there. The effect will still work, but you can just stack as many of these as you want now. And that's how you make it. If you found this video helpful, please like the video. Goodbye now.
