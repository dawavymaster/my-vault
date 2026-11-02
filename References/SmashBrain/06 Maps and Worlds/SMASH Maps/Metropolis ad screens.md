---
title: Metropolis ad screens
tags: [maps, metropolis, screens, figma]
---
# Metropolis ad screens (rev 188)

## Parts
The screens live in `workspace.CrossroadsCity.Screens`:
- Each screen part is 0.2 thick and sits 0.15 in front of a 0.8-thick Bezel part.
- Each part has the attributes `Screen186=true` and `Group`, plus an optional `Offset`.

| Screen | Group | Position | Size | Faces |
|---|---|---|---|---|
| S1_GBSNews | News | (21.8, 42, -132) | 44 x 22 | -X |
| S1_Ticker | Ticker | (21.8, 28.6, -132) | 44 x 2.4 | -X |
| S1_Wordmark | Wordmark | (21.8, 57.5, -132) | 36 x 9 | -X |
| S2_Superman | Superman | (-120, 60, -99.65) | 40 x 20 | +Z |
| S2_Banner | EarlierToday | (-120, 47.6, -99.8) | 40 x 4 | +Z |
| S3_CornerEast | Ads (offset 0) | (-89.9, 33, 111) | 30 x 15 | +X |
| S3_CornerNorth | Ads (offset 2) | (-108, 33, 92.4) | 30 x 15 | -Z |
| S3_TickerEast | Ticker | (-89.9, 24, 111) | 30 x 2.2 | +X |
| S3_TickerNorth | Ticker | (-108, 24, 92.4) | 30 x 2.2 | -Z |
| S4_StarAds | Ads (offset 4) | (131, 72, 112) | 36 x 18 | -Z |

## Scripts
- `MetroScreens188` is a LocalScript in StarterPlayerScripts. It replaced `MetroScreens186`, which is backed up as `MetroScreens186_pre188` and disabled.
  - It builds the SurfaceGuis in PlayerGui, with Adornee set to each screen part.
- `ReplicatedStorage.SpiderCombat.MetroScreenArt188` is a ModuleScript that maps layer names to texture ids (56 layers).
  - The `fill_art188.lua` command-bar snippet writes it.
  - Any empty id draws a vector fallback instead.

## Animation
- Ads: 8 brands rotate, 7 s each.
  - Each ad has 5 layers: a Ken Burns background, a product entrance, a logo pop at 0.35 s, a headline wipe at 0.7 s and a tagline at 1.3 s.
  - Shine sweeps run at 2.2 s and 5.0 s.
  - Transitions cycle through slide, iris and crossfade.
- News: an anchor that breathes, a story inset that changes every 6 s, a lower third, a blinking LIVE dot and a ticker.
- Superman: 4 frames crossfade every 5 s, with a parallax cloud layer.
- Banner: a shine every 4 s. Ticker: whole-pixel scrolling. Wordmark: a slow breathe and sparkles.

## Performance and crispness
- Canvases are fixed at 1024 wide. Text uses a fixed TextSize with no TextScaled, in Gotham fonts. All sizes are rounded to whole pixels.
- Screens update at 30 fps, only within 520 studs and only when they face the camera. There are no per-frame allocations.
- Tuning knobs: RANGE, BRIGHTNESS, AD_TIME, TRANS, STORY_TIME, SM_TIME, HEADLINES.

## Source files
- Figma file "Metropolis Screens 188 - Animated Ads".
- `Blender/Metro186/Screens188/`: the README, the scripts, and the `src/` pipeline (gen.py, atlas.py, sheet.py, build_fbx.py).
- `Blender/Metro186/import/M188_Ads.fbx`: 56 planes named `M188_AD_*`.

## History
- 2026-10-09: textures stuck "pending review" were re-uploaded.
- Ad text follows the moderation rules. The only price shown is "COMBO $4.99".

Related: [Metropolis](Metropolis.md), [Metropolis buildings](Metropolis%20buildings.md), [Maps](INDEX.md)
