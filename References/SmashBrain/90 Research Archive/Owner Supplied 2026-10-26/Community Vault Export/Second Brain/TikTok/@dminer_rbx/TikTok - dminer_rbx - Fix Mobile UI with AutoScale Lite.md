> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Fix Mobile UI with AutoScale Lite"
tags: [source/tiktok, lesson/video, type/technique, topic-ui-gui, topic-studio-workflow]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7656520801583222023
date: 2026-06-28
duration_seconds: 11
views: 86100
likes: 3773
comments: 101
shares: 380
saves: 2780
video_id: "7656520801583222023"
quality: keep
quality_score: 8.9
stale_risk: false
api_checked: 2026-10-24
---

# Fix Mobile UI with AutoScale Lite

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7656520801583222023) · 2026-06-28 · 0:11

**Stats (as reported by TikTok):** 86,100 views · 3,773 likes · 101 comments · 380 shares · 2,780 saves

**Original caption:** 🤩 Fixing Roblox Game UI is that easy?! | How to fix UI in your Roblox game tutorial #robloxstudio #robloxdevelopment #robloxdev #robloxstudiotutorial

![[dminer_rbx-7656520801583222023-cover.jpg|240]]

## Summary

Why UI looks broken on phones (a trade window spilling off an iPhone screen) and the quick fix. Install the **AutoScale Lite** plugin from the Creator Store, select your frame and all its UI elements, open **Unit Conversion** and click **Size → Scale**. The window now resizes with the screen.

## Key points

- Offset sizes are fixed pixels, so they look tiny on big screens and overflow on phones. Scale sizes are a fraction of the parent.
- Convert Size (and usually Position) to Scale, then add a **UIAspectRatioConstraint** so the shape doesn't stretch.
- Test with Studio's **Device emulator** (iPhone or tablet) before publishing.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] Plugin check (2026-10-24)
> **AutoScale Lite still exists.** It's by **@ZacBytes**: free, about 92% rating, store asset 1496745047, updated October 2026. Its docs list **Unit Conversion** (Size/Position → Scale or Offset) and **Add Constraint** (adds a UIAspectRatioConstraint with the ratio worked out for you). **Watch out:** another Creator Store listing called "AutoScale Lite" from a different account copies the same description. Install the ZacBytes one.

- `UIAspectRatioConstraint`, `UDim2` Scale vs Offset, `ScreenGui.ScreenInsets` (default `CoreUISafeInsets` keeps UI clear of the top bar and notches): current.
- AutoScale only converts. Text still needs `TextScaled` plus a `UITextSizeConstraint`, or it will be unreadable on small screens.

## Keyframes

**0:01**

![[dminer_rbx-7656520801583222023-frame_01_001s.jpg]]

**0:05**

![[dminer_rbx-7656520801583222023-frame_02_005s.jpg]]

**0:09**

![[dminer_rbx-7656520801583222023-frame_03_009s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- [[TikTok - whyitsjohnny - Fix Your GUI - Corners, Gradient, Stroke and AutoScale]]
- [[TikTok - whyitsjohnny - Copying Fortnite UI - Strokes, Corners and AutoScale Lite]]
- Skill - UI and GUI
- Art - UI and GUI Design
- d_ui_layouts_flex_scroll
- Extras - UI GUI

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 6 dev terms (conversion, frame, plugin, scale, tutorial, ui), 5 step cues, 42 transcript words
