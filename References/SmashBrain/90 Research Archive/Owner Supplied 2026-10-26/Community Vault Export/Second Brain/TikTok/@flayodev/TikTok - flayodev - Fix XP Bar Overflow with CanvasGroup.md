> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Fix XP Bar Overflow with CanvasGroup"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7652340771894463777
date: 2026-06-17
duration_seconds: 29
views: 32800
likes: 1430
comments: 45
shares: 128
saves: 966
video_id: "7652340771894463777"
quality: keep
quality_score: 8.0
stale_risk: false
api_checked: 2026-10-24
---

# Fix XP Bar Overflow with CanvasGroup

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7652340771894463777) · 2026-06-17 · 0:29

**Stats (as reported by TikTok):** 32,800 views · 1,430 likes · 45 comments · 128 shares · 966 saves

**Original caption:** Fixing overlapping UI in roblox studio. #robloxdev #robloxstudio #robloxstudiotutorial

![[flayodev-7652340771894463777-frame_01_002s.jpg|240]]

## Summary

Fixes the classic progress-bar bug: the bar has rounded corners, but at low values the square **Fill** frame pokes out past them, even with `ClipsDescendants` on. The fix is a **CanvasGroup**. Insert a CanvasGroup inside the bar, size it `{1,0},{1,0}`, set AnchorPoint `0.5, 0.5` and Position `{0.5,0},{0.5,0}`, and set BackgroundTransparency to 1. Give it a **UICorner** with the same radius as the bar (his is `0, 5`). Then move the Fill frame into the CanvasGroup. The fill is now clipped to the rounded shape.

## Key points

- Why it works: normal clipping is rectangular. A CanvasGroup renders its children to one texture, and a UICorner on the group rounds that whole texture.
- Keep the group's UICorner radius identical to the bar's, or you'll see a thin gap or edge at the ends.
- The Fill keeps its own UICorner and UIGradient. Animate the Fill's `Size.X.Scale` from 0 to 1 for progress.
- Use this for health, XP, stamina and loading bars, and for any rounded card whose image should not spill out.

## API check and corrections (Creator Docs, 2026-10-24)

- `GuiObject.ClipsDescendants` does **not** clip to rounded corners from `UICorner`. That is the documented reason the bug happens.
- `CanvasGroup` always clips its descendants, and a `UICorner` or `UIGradient` placed directly under it applies to the whole group. It adds `GroupTransparency` and `GroupColor3` for fading or tinting everything at once.
- Costs: each CanvasGroup uses extra texture memory and re-renders when its contents change, so use it for bars and cards, not for huge or constantly resizing frames. Flattening needs the ScreenGui's `ZIndexBehavior` set to `Sibling` (the default).
- `UICorner.CornerRadius` (UDim) sets all four corners. Studio now also shows per-corner `TopLeftRadius`, `TopRightRadius`, `BottomLeftRadius` and `BottomRightRadius`, which is what his Properties panel shows.

## Example (original, written for this vault)

```lua
-- LocalScript inside the XPBar frame
local TweenService = game:GetService("TweenService")
local fill = script.Parent.CanvasGroup.Fill

local function setProgress(current: number, needed: number)
	local ratio = math.clamp(current / needed, 0, 1)
	TweenService:Create(fill, TweenInfo.new(0.25), {
		Size = UDim2.fromScale(ratio, 1),
	}):Play()
end

setProgress(15, 100) -- small values are where the overflow used to show
```

## Keyframes

**0:02** · The bug: the fill spills past the rounded end
![[flayodev-7652340771894463777-frame_01_002s.jpg]]

**0:07** · Still overflowing with ClipsDescendants
![[flayodev-7652340771894463777-frame_02_007s.jpg]]

**0:12** · XPBar hierarchy in Explorer
![[flayodev-7652340771894463777-frame_03_012s.jpg]]

**0:16** · CanvasGroup properties (BackgroundTransparency 1)
![[flayodev-7652340771894463777-frame_04_016s.jpg]]

**0:21** · UICorner on the CanvasGroup, 0,5 per corner
![[flayodev-7652340771894463777-frame_05_021s.jpg]]

**0:26** · Fixed bar
![[flayodev-7652340771894463777-frame_06_026s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** CanvasGroup · UICorner · d_ui_modifiers_corner_stroke_gradient · [[TikTok - dminer_rbx - Build a Clean Button (CanvasGroup, UICorner, UIStroke)]] · Guide - Tweening UI · Skill - UI and GUI · Art - UI and GUI Design · Extras - UI GUI

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- The package cover image was corrupted, so the first keyframe stands in for it.
- Import filter: substantive: 4 dev terms (scale, server, ui, ui corner), 6 step cues, 100 transcript words
