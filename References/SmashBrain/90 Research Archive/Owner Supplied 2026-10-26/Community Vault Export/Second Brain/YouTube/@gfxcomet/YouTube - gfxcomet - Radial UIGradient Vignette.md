> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Radial UIGradient Vignette"
tags: [source/youtube, lesson/video, type/technique, guide, topic-ui-gui, art-assets]
creator: "@gfxcomet"
platform: youtube
url: https://www.youtube.com/watch?v=QczEOaOgab8
video_id: "QczEOaOgab8"
original_title: "how to make a VIGNETTE ui effect in roblox studio!"
date: 2026-10-18
duration: "0:55"
views: 1050
likes: 24
comments: 1
chapters: 0
transcript_source: youtube auto-captions (en-orig)
reviewed: 2026-10-24
---

# Radial UIGradient Vignette

From [[@gfxcomet Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=QczEOaOgab8) · 2026-10-18 · 0:55 · 1,050 views · 24 likes

> Reviewed 2026-10-24: recent (under 2 months old) and accurate for current Studio, apart from the beta caveat below.

## Summary

A 55-second Short with a complete recipe: a full-screen black Frame plus a **Radial** UIGradient whose transparency curve is clear in the middle and opaque at the edges gives a soft screen vignette with no image asset. Scale 1.5 makes it softer. It relies on the Upgraded UIGradients Studio beta, so read the caveat before using it in a live game.

## Key steps and settings

1. **Enable the beta:** File → Beta Features → *Upgraded UIGradients*, then restart Studio.
2. **Frame:** in a ScreenGui add a Frame, AnchorPoint 0.5, 0.5, Position {0.5,0},{0.5,0}, Size **{1,0},{1,0}** so it fills the screen. Turn on ScreenGui.IgnoreGuiInset if it must cover the top bar too.
3. **Gradient:** add a UIGradient to the Frame, Color = black, **Type = Radial**.
4. **Transparency curve:** open the Transparency sequence and make the centre fully transparent (1), rising to opaque (0) at the edge. Add extra points to soften the falloff.
5. **Softness:** UIGradient.**Scale** sets how far the gradient reaches. 1.5 in the video gives a very soft vignette; lower values make a tighter, darker one.
6. Keep the Frame's BackgroundColor3 black (the gradient colours the frame), and set Active = false so it doesn't block clicks on UI underneath.

## Caveats and checks

- Upgraded UIGradients (Type, TileMode, Scale) are a **Studio beta** as of Oct 2026 (File → Beta Features → Upgraded UIGradients, announced 2 Sep 2026). Beta gradients render only in Studio: they don't work in published games until Roblox releases them to the client, so for a live game today use an image-based version instead.
- A Radial gradient is a circle sized to (width + height) / 4, so on a wide screen it looks round, not screen-shaped. The docs now also list an **Elliptical** type that fits the element's bounds, which usually suits a full-screen vignette better.
- Live-game fallback: a full-screen ImageLabel with a soft black vignette PNG (ScaleType Stretch) does the same job today.

## Keyframes

![[gfxcomet-QczEOaOgab8-00003s.jpg|360]]
[0:03](https://www.youtube.com/watch?v=QczEOaOgab8&t=3s)

![[gfxcomet-QczEOaOgab8-00013s.jpg|360]]
[0:13](https://www.youtube.com/watch?v=QczEOaOgab8&t=13s)

![[gfxcomet-QczEOaOgab8-00023s.jpg|360]]
[0:23](https://www.youtube.com/watch?v=QczEOaOgab8&t=23s)

![[gfxcomet-QczEOaOgab8-00036s.jpg|360]]
[0:36](https://www.youtube.com/watch?v=QczEOaOgab8&t=36s)

## Timestamps

_No creator chapters; the transcript below is split into ~15-second blocks:_ [0:00](https://www.youtube.com/watch?v=QczEOaOgab8&t=0s) · [0:18](https://www.youtube.com/watch?v=QczEOaOgab8&t=18s) · [0:34](https://www.youtube.com/watch?v=QczEOaOgab8&t=34s) · [0:50](https://www.youtube.com/watch?v=QczEOaOgab8&t=50s)

## Related

- Channel: [[@gfxcomet Profile]]
- [[YouTube - gfxcomet - Tiled Textures on UI with UIGradient]]
- [[YouTube - gfxcomet - 3D Weapon Wheel UI Breakdown]]
- [[YouTube - gfxcomet - Anime Header UI in Photoshop]]

**In the vault:**

- Skill - UI and GUI
- Art - UI and GUI Design
- UIGradient
- d_ui_modifiers_corner_stroke_gradient
- GuiInset and Safe Areas
- TikTok - uglyydev - Shine Light Effect on UI Frames (UIGradient)

> [!note]- Transcript
> _YouTube auto-captions, so expect mis-hearings (e.g. "radio" = Radial, "screen GUI" = ScreenGui, "surface GUI" = SurfaceGui). Links are removed; store plugs are kept only as spoken, with the store name replaced._
>
> **[0:00](https://www.youtube.com/watch?v=QczEOaOgab8&t=0s)**
>
> Let's make it really quick vignette effect. Let's go for a frame, position center, make sure it fills the whole canvas. So, let's go scale all the way up. Make sure it is 1 1 for scale right here. Let's add a gradient, like so. Make the color black. Let's go for type radio.
>
> **[0:18](https://www.youtube.com/watch?v=QczEOaOgab8&t=18s)**
>
> Make sure you can actually see the frame. We're going to go for transparency. Right here, simply scale this side. As you can see, and I can add more points to make this more soft. You can also adjust the scale. But, if I go for 1.5,
>
> **[0:34](https://www.youtube.com/watch?v=QczEOaOgab8&t=34s)**
>
> you can see we have a very very soft vignette. And hopefully, uh this helps you. Inside of beta features, you want to make sure you have the upgraded UI gradients on. Okay, hope this helped. Drop a like. Check out my
>
> **[0:50](https://www.youtube.com/watch?v=QczEOaOgab8&t=50s)**
>
> UI assets and icon packs at [creator's store].
