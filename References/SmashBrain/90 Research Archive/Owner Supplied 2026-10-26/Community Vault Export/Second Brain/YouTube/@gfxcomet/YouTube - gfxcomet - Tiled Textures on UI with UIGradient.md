> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Tiled Textures on UI with UIGradient"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui, art-assets]
creator: "@gfxcomet"
platform: youtube
url: https://www.youtube.com/watch?v=JgboJbRdDSw
video_id: "JgboJbRdDSw"
original_title: "how to add textures to roblox ui 2026!"
date: 2026-10-04
duration: "1:10"
views: 3449
likes: 75
comments: 3
chapters: 0
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Tiled Textures on UI with UIGradient

From [[@gfxcomet Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=JgboJbRdDSw) · 2026-10-04 · 1:10 · 3,449 views · 75 likes

> Reviewed 2026-10-24: recent (under 2 months old) and accurate for current Studio, apart from the beta caveat below.

## Summary

A 70-second Short on texturing UI in Studio: import a square, white-on-transparent texture, tile it in an ImageLabel, then fade it with a Radial UIGradient transparency curve so the pattern is strong at the edges and soft in the middle. Because the texture is white, colour is set in Studio (ImageColor3 or a gradient) rather than baked into the asset. Same idea as the tiled stud textures in the vault, with the new radial fade on top.

## Key steps and settings

1. **Make the texture:** square canvas (1:1), pattern in **white on a transparent background**, export PNG. White lets you recolour it in Studio with ImageColor3 or a UIGradient.
2. **Enable the beta** (for the radial fade only): File → Beta Features → *Upgraded UIGradients*.
3. **ImageLabel:** add one inside the panel, Size {1,0},{1,0}, BackgroundTransparency 1. Upload the texture and paste its asset ID into **Image** (right-click the asset → Copy ID).
4. **Tile it:** ScaleType = **Tile**, TileSize = **{0,100},{0,100}** (offset 100, scale 0). Smaller TileSize = smaller pattern.
5. **Fade:** add a UIGradient to the ImageLabel, **Type = Radial**, then edit the Transparency curve so the centre is more transparent than the edges.
6. Tint with ImageColor3 or the gradient's Color, and lower ImageTransparency if the texture is too loud.

## Caveats and checks

- Upgraded UIGradients (Type, TileMode, Scale) are a **Studio beta** as of Oct 2026 (File → Beta Features → Upgraded UIGradients, announced 2 Sep 2026). Beta gradients render only in Studio: they don't work in published games until Roblox releases them to the client, so for a live game today use an image-based version instead.
- The tiling and white-texture parts work in live games today. Only the radial fade needs the beta; a normal Linear UIGradient (Rotation 90) gives a top-to-bottom fade that works everywhere.
- TileSize in offset pixels means the pattern size doesn't change with screen size. That is usually what you want for textures, but check it in the Device Emulator.

## Keyframes

![[gfxcomet-JgboJbRdDSw-00009s.jpg|360]]
[0:09](https://www.youtube.com/watch?v=JgboJbRdDSw&t=9s)

![[gfxcomet-JgboJbRdDSw-00021s.jpg|360]]
[0:21](https://www.youtube.com/watch?v=JgboJbRdDSw&t=21s)

![[gfxcomet-JgboJbRdDSw-00038s.jpg|360]]
[0:38](https://www.youtube.com/watch?v=JgboJbRdDSw&t=38s)

![[gfxcomet-JgboJbRdDSw-00059s.jpg|360]]
[0:59](https://www.youtube.com/watch?v=JgboJbRdDSw&t=59s)

## Timestamps

_No creator chapters; the transcript below is split into ~15-second blocks:_ [0:00](https://www.youtube.com/watch?v=JgboJbRdDSw&t=0s) · [0:15](https://www.youtube.com/watch?v=JgboJbRdDSw&t=15s) · [0:30](https://www.youtube.com/watch?v=JgboJbRdDSw&t=30s) · [0:48](https://www.youtube.com/watch?v=JgboJbRdDSw&t=48s) · [1:03](https://www.youtube.com/watch?v=JgboJbRdDSw&t=63s)

## Related

- Channel: [[@gfxcomet Profile]]
- [[YouTube - gfxcomet - Radial UIGradient Vignette]]
- [[YouTube - gfxcomet - 3D Weapon Wheel UI Breakdown]]
- [[YouTube - gfxcomet - Anime Header UI in Photoshop]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- ImageLabel and ImageButton
- Image ScaleType and 9-Slice
- UIGradient
- TikTok - uglyydev - Stud Textures on UI Frames (Tiled ImageLabel)
- [[YouTube - Kingkade3D - Clean Stud GUI in Studio]]
- [[YouTube - Kekuzav - Stud UI Shop in Figma]]

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "radio" = Radial, "screen GUI" = ScreenGui, "surface GUI" = SurfaceGui). Links are removed; store plugs are kept only as spoken, with the store name replaced._
>
> **[0:00](https://www.youtube.com/watch?v=JgboJbRdDSw&t=0s)**
>
> Here's how I would add textures onto UI. You want to make sure the canvas or aspect ratio is a square. And also, you want your texture to be white with a transparent background. Like this. This will allow us to modify the color inside
>
> **[0:15](https://www.youtube.com/watch?v=JgboJbRdDSw&t=15s)**
>
> of studio. Inside of beta features, you want to make sure you have upgraded UI gradients here enabled, as you see. To add our texture, we'll simply add image label, like so. Let's go for scale. Once you have your asset,
>
> **[0:30](https://www.youtube.com/watch?v=JgboJbRdDSw&t=30s)**
>
> right-click, copy ID, like this. We're going to fix the scaling. The scale type, we're going to go for tile, like so. We're going to go 100 for offset. Zero for scale. Now, you can see our texture. We're going to add a UI gradient inside. We can go for type.
>
> **[0:48](https://www.youtube.com/watch?v=JgboJbRdDSw&t=48s)**
>
> We're going to go for radio. Let's go for transparency curve, right here, and we can modify this. Like that. Also, make the center less visible. Now, you can see we have a checker pattern texture. Check out my UI assets
>
> **[1:03](https://www.youtube.com/watch?v=JgboJbRdDSw&t=63s)**
>
> and icon packs at [creator's store]. Drop a like, and I will catch you all next time.
