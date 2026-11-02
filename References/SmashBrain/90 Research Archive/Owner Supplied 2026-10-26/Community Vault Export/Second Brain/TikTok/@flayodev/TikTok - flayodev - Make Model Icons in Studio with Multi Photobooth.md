> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Make Model Icons in Studio with Multi Photobooth"
tags: [source/tiktok, lesson/video, type/tool, art-assets, topic-ui-gui]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7657987173949377825
date: 2026-07-02
duration_seconds: 32
views: 93300
likes: 4844
comments: 155
shares: 449
saves: 3758
video_id: "7657987173949377825"
quality: keep
quality_score: 7.7
stale_risk: false
api_checked: 2026-10-24
---

# Make Model Icons in Studio with Multi Photobooth

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7657987173949377825) · 2026-07-02 · 0:32

**Stats (as reported by TikTok):** 93,300 views · 4,844 likes · 155 comments · 449 shares · 3,758 saves

**Original caption:** Make icons for your models IN STUDIO! #robloxdev #robloxstudiotutorial #robloxstudio

![[flayodev-7657987173949377825-frame_01_002s.jpg|240]]

## Summary

Makes item or shop icons of your own 3D models without leaving Studio, using a community plugin called **Multi Photobooth** (v2.12 in the video). Select the model, open the plugin and pick a camera preset (Front, Side, Iso, 3/4). Fine-tune with the Yaw, Pitch, FOV, Brightness and Pan sliders (his: Yaw 45°, Pitch 25°, FOV 70°). Press **Capture**, check the preview, then **Export All**. The export drops a new object into Explorer, which he right-clicks and saves to his PC. That gives him a PNG, which he uploads and puts in an `ImageLabel`.

## Key points

- A 3/4 angle (about 45° yaw, 20-30° pitch) reads best for item icons. Keep the same angle, FOV and lighting for every icon in a set so the shop looks consistent.
- Capture on a transparent or plain background so the icon drops cleanly onto any UI frame.
- The export/save step is quick in the video and the transcript is garbled there ("save as odj"). Follow the plugin's own instructions for the save format. What you want at the end is a PNG.
- Upload the PNG with the **Asset Manager** (or Bulk Import), then paste its asset ID into `ImageLabel.Image`. Uploaded images go through moderation before they show up.
- Third-party plugin, linked only from his Discord. Find it on the Creator Store and check the author before installing.

## API check and corrections (Creator Docs, 2026-10-24)

- `ImageLabel.Image` takes a content ID such as `rbxassetid://123456789`. Setting `ScaleType = Fit` keeps square icons from stretching.
- The plugin and its export format aren't part of the Roblox API, so they were not checked against the docs. Treat the steps as the creator's workflow.
- For a static icon that should still look 3D in game, a `ViewportFrame` with a camera is the built-in alternative. It costs more to render, so prefer baked PNGs for long lists like inventories.

## Keyframes

**0:02** · Intro
![[flayodev-7657987173949377825-frame_01_002s.jpg]]

**0:11** · Multi Photobooth camera presets and sliders
![[flayodev-7657987173949377825-frame_03_011s.jpg]]

**0:16** · Capture preview
![[flayodev-7657987173949377825-frame_04_016s.jpg]]

**0:20** · Ready to Export All
![[flayodev-7657987173949377825-frame_05_020s.jpg]]

**0:25** · Exported object in Explorer (right-click menu)
![[flayodev-7657987173949377825-frame_06_025s.jpg]]

**0:29** · Result next to the model
![[flayodev-7657987173949377825-frame_07_029s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** Art - Icons Thumbnails and Logos · Icon Best Practices · UI Icon Style Consistency · [[TikTok - dminer_rbx - Plugin Tier List - Emitter2D and Model Photobooth]] · [[TikTok - uglyydev - Finding and Making 3D Icons for UI (Photopea and Asset Manager)]] · Studio Plugins · Extras - Studio Workflow

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- Frame 2 (0:06) carries a large Discord-server plug overlay and was left out. The package cover image was corrupted, so the first keyframe stands in for it.
- Import filter: substantive: 4 dev terms (explorer, mesh, plugin, server), 5 step cues, 116 transcript words
