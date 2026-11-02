> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to UV Unwrap Anything in Blender"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-modeling-blender]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=wo-Ov--FtGk
video_id: "wo-Ov--FtGk"
original_title: "How to UV Unwrap Anything in Blender"
date: 2025-12-10
duration: "4:34"
duration_seconds: 274
views: 71705
likes: 1282
comments: 51
chapters: 4
quality: keep
quality_score: 14.4
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to UV Unwrap Anything in Blender

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=wo-Ov--FtGk) · 2025-12-10 · 4:34 · 71,705 views · 1,282 likes

> [!warning] Staleness check
> This video is 318 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[theicedguy-wo-Ov--FtGk-01_00008s_introduction-to-uv-unwrapping.jpg|480]]

## Summary

A short, clear **UV unwrapping** primer. It explains what UVs and seams are (the cut-up shirt analogy) and gives his workflow:
1. Add a UV-grid test texture.
2. Mark seams on sharp edges with Select Sharp Edges.
3. Unwrap **Angle Based**.
4. Fix any distortion with extra seams (making a new edge with **J** if needed).
5. Pack tightly, because he works with 1K textures.

## Key steps

1. **Concept:** seams cut the mesh so its faces can lie flat on a 2D texture. Put seams at natural breaks and sharp edges, hidden where possible. Don't run a seam across an open, visible face.
2. **Apply scale first** (Ctrl + A → Scale), or UVs from different objects won't match in size.
3. **UV grid:**
   - in the **UV Editing** tab, **New** image with **Generated Type: UV Grid**;
   - in the **Shading** tab, add an **Image Texture** with that grid and plug it into **Base Color**;
   - view it in Material Preview.
4. **Seams:**
   - Select → **Select Sharp Edges**, with sharpness set high (he uses 89);
   - **Mark Seam**;
   - **Unwrap → Angle Based**.
5. **Fix distortion:** look for stretched squares on the grid and add seams there, then unwrap again. In the UV editor, move an island to see which part of the mesh it belongs to.
6. **No edge where you need a seam?** Select two vertices and press **J** (Connect Vertex Path), then Mark Seam.
7. **Packing:** for 1K textures, fill the UV square as much as possible; extra seams give a tighter pack. With 2K or 4K textures, prefer fewer, cleaner seams.

## Settings and values

| Step | Setting (as shown in Blender) |
|---|---|
| Test texture | New Image → Generated Type **UV Grid** |
| Fast seams | Select → **Select Sharp Edges** (sharpness ≈ 89) → **Mark Seam** |
| Unwrap | UV → Unwrap → **Angle Based** |
| Add an edge | **J** (Connect Vertex Path) |
| Before unwrapping | Ctrl + A → **Scale** |

## API check

No Roblox APIs. The Blender menu names are as shown. "Angle Based" is one of the Unwrap method options in Blender 4.x. The captions call the presenter "BlackGuys"; on the other videos it's "Black Eyes".

## Chapters

- [0:00](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=0s) Introduction to UV unwrapping
- [1:01](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=61s) Setting up the UV grid
- [1:45](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=105s) Marking seams and unwrapping
- [3:22](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=202s) Optimizing and finalizing UVs

## Keyframes

![[theicedguy-wo-Ov--FtGk-01_00008s_introduction-to-uv-unwrapping.jpg|360]]
[0:08](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=8s)

![[theicedguy-wo-Ov--FtGk-02_00069s_setting-up-the-uv-grid.jpg|360]]
[1:09](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=69s)

![[theicedguy-wo-Ov--FtGk-03_00113s_marking-seams-and-unwrapping.jpg|360]]
[1:53](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=113s)

![[theicedguy-wo-Ov--FtGk-04_00210s_optimizing-and-finalizing-uvs.jpg|360]]
[3:30](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=210s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - UV Unwrapping and PBR Texturing
- Skill - Blender and Model Making
- Art - Blender to Roblox Export Workflow
- [[YouTube - TheIcedGuy - How to Easily Create Professional Roblox Models]]
- [[YouTube - TheIcedGuy - Blender Tutorial for Beginners]]
- Video - SmartyRBX Ultimate Blender Modeling Guide

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=0s) Introduction to UV unwrapping**
>
> I'm BlackGuys, and I believe you can become a better developer. And in this video, you'll be learning about UV unwrapping. We'll be going over what it is and how to do it. Now, what is UV unwrapping? Now, when you have a 3D model, you have to texture it through a 2D texture. And through UV unwrapping, you can translate this face information to a 2D plane. You do this through selecting seams that will cut the faces. Now, a good example is imagining a shirt. If you cut all the seams on it and lay it out, that's basically what UV unwrapping is. Now, every texture needs seams. And good seams will make the texture the same size and won't distort it. And most of the time, you should place seams in the breaks of a model. For example, seams on a shirt or sharp edges. Now, a general rule is to try to hide your UVs. This way, you don't have any seam stretching across an open face of the model, cuz this can lead to a visible gaps or edges in a texture.
>
> Now, before we begin, always make sure to apply the scale to your object. Because if you have multiple objects, this can lead to uneven UVs, which is not good. Anyways, let's get to my workflow for UV unwrapping. Okay, so I
>
> **[1:01](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=61s) Setting up the UV grid**
>
> have this model here, and I want to UV unwrap it. So, what I usually start with is to go into the UV editing tab. Select new. You can rename this to whatever you want. I'll just rename this to uh UV grid. Then, it's usually generated blank by default, so you want to set it to UV grid. Then, just click new image. And then, here it is. And you go into the shading tab. Select your model. Import an image texture. Find that UV grid we just saved. Plug it into the base color. And now, we have a UV grid. But, as you can probably tell, it's slightly messed up. So, head back to the layout tab. Go into material view. And now, it's time to UV unwrap this.
>
> **[1:45](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=105s) Marking seams and unwrapping**
>
> What I always tend to do is just start by marking uh seams on all of the sharp faces. So, basically, anything that has a 90° angle, I'll put a seam there. And I also tend to change it to different textures so I can see the red UV lines. A fast way you can do this is go to select sharp edges, crank this up a lot, let's do like 89, and then just mark seam. There we go. We unwrap angle based. You can already tell it's slightly better. If you look right here, you can see it's distorted, which is exactly what you don't want. So, what we need to do add a seam like right here, unselect that, mark seam. I would mark seam right here, too. Okay, now let's unwrap again. Okay, nice. It's basically unwrapped already. Let's go to the UV editing tab and see our UVs. You can highlight everything to see it better. Now it's filling up a decent amount of the grid, but there's still a lot of gaps. And if you're working with like a 1K texture for performance, you really want to fill this up as much as you can.
>
> So, I might go around adding a couple more seams so it can be a tighter unwrap. And usually with curves, it has a whole lot of empty space. So, sometimes you'll want to unwrap. Now, only do this if you really have to because you can easily get these ugly uh texture areas where you can clearly see the line. And that's pretty bad because if you don't correctly texture it, it'll look really ugly and it'll probably just ruin the complete texture. So, only do that if you really have to. Uh there's still a weird slice
>
> **[3:22](https://www.youtube.com/watch?v=wo-Ov--FtGk&t=202s) Optimizing and finalizing UVs**
>
> right here. So, a good way to find things is just highlight it here, move it around, and you can see it moving here. Now I know that I need to edit this. Find out where, I think right there. Since there's no edge right here that I can select to add a seam, I'll just create my own by pressing J and then marking that seam there. That way it splits it up a little better. Now, the smaller the grid, the more high-quality the texture will be. That's why I'm just going in, selecting some extra extra edges to add seams to, so the unwrap will be tighter. But again, you don't need to do this if you're working with like 2K or 4K textures. It's better to have cleaner seams where it's not blatantly going across the model. But since I work mainly with 1K textures, I'm just doing this to optimize it further. Now this this is a pretty good UV. It's pretty compact. If you look here, there's no distortion and now it's basically ready to be taken into Substance Painter and texture it or to texture it in whatever program you use.
>
> Okay, tutorial over. If you found it helpful, then like and subscribe. I post development and modeling guides every couple of days. If you have any questions, then comment and I'll try to answer as quick as I can. Goodbye now.
