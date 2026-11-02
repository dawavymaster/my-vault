> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Build a Clean Button (CanvasGroup, UICorner, UIStroke)"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui]
creator: "@dminer_rbx"
platform: tiktok
url: https://www.tiktok.com/@dminer_rbx/video/7666917963462626578
date: 2026-07-26
duration_seconds: 27
views: 366100
likes: 24900
comments: 445
shares: 2863
saves: 17202
video_id: "7666917963462626578"
quality: keep
quality_score: 11.7
stale_risk: false
api_checked: 2026-10-24
---

# Build a Clean Button (CanvasGroup, UICorner, UIStroke)

From [[@dminer_rbx Profile]] · [Watch on TikTok](https://www.tiktok.com/@dminer_rbx/video/7666917963462626578) · 2026-07-26 · 0:27

**Stats (as reported by TikTok):** 366,100 views · 24,900 likes · 445 comments · 2,863 shares · 17,202 saves

**Original caption:** ✨How to make Amazing Clean Button in Roblox Studio Tutorial #robloxdev #robloxstudio #robloxstudiotutorial #robloxdevelopment

![[dminer_rbx-7666917963462626578-cover.jpg|240]]

## Summary

A polished square button built only in the Explorer:
1. An **ImageButton** centred on screen, with its image and background made transparent.
2. A **UIAspectRatioConstraint** to keep it square.
3. A **CanvasGroup** filling the button, with the background colour, a **UICorner** for round corners and a **UIStroke** outline.
4. A slightly shorter, lighter **Frame** at the top for a highlight band, with a copy of the UICorner so it matches.
5. An icon (ImageLabel from the Toolbox) and a TextLabel, with its own UIStroke for an outlined label.

## Key points

- The **CanvasGroup** is the trick. It renders its children as one flattened image, so the UICorner rounds and clips everything inside, including the highlight band.
- A lighter top band plus a stroke gives the glossy "simulator button" look without any images.
- UIStroke on a TextLabel outlines the *text*. On a frame it outlines the *border*.

## API check and corrections (Creator Docs, 2026-10-24)

- `ImageButton`, `CanvasGroup`, `UICorner`, `UIStroke`, `UIAspectRatioConstraint`: current, none deprecated (checked 2026-10-24).
- CanvasGroup caveats from the docs: it **always clips** its children, **uses extra texture memory** (quality drops on low-end devices), and only renders as a flat group when the ScreenGui's **ZIndexBehavior = Sibling**. Fine for a few big buttons, but avoid dozens of CanvasGroups in a scrolling list.
- `UIStroke.ApplyStrokeMode` (Contextual vs Border) picks text outline vs box outline. `StrokeSizingMode` can make thickness scale with size, which keeps outlines consistent across devices.

## Example (original, written for this vault)

_Not the creator's code (his scripts are behind Discord/comment links and weren't copied). A fresh example of the same idea._

```lua
-- ModuleScript: builds the same style of button in code (original example)
local function makeButton(parent, text, color)
	local button = Instance.new("ImageButton")
	button.Size = UDim2.fromScale(0.12, 0.12)
	button.AnchorPoint = Vector2.new(0.5, 0.5)
	button.Position = UDim2.fromScale(0.5, 0.5)
	button.BackgroundTransparency = 1
	button.ImageTransparency = 1
	Instance.new("UIAspectRatioConstraint").Parent = button

	local group = Instance.new("CanvasGroup")
	group.Size = UDim2.fromScale(1, 1)
	group.BackgroundColor3 = color
	group.Parent = button
	Instance.new("UICorner").Parent = group
	local stroke = Instance.new("UIStroke")
	stroke.Thickness = 3
	stroke.Color = color:Lerp(Color3.new(0, 0, 0), 0.5)
	stroke.Parent = button -- on the button so the CanvasGroup doesn't clip it

	local shine = Instance.new("Frame")
	shine.Size = UDim2.fromScale(1, 0.45)
	shine.BackgroundColor3 = color:Lerp(Color3.new(1, 1, 1), 0.35)
	shine.BorderSizePixel = 0
	shine.Parent = group

	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 0.3)
	label.Position = UDim2.fromScale(0, 0.68)
	label.BackgroundTransparency = 1
	label.Text = text
	label.TextScaled = true
	label.TextColor3 = Color3.new(1, 1, 1)
	label.Parent = group
	Instance.new("UIStroke").Parent = label -- outlines the text

	button.Parent = parent
	return button
end

return makeButton
```

The UICorner on the button's outer stroke is left out to keep this short. Add one to `button` if the outline should be rounded too.

## Keyframes

**0:02**

![[dminer_rbx-7666917963462626578-frame_01_002s.jpg]]

**0:06**

![[dminer_rbx-7666917963462626578-frame_02_006s.jpg]]

**0:11**

![[dminer_rbx-7666917963462626578-frame_03_011s.jpg]]

**0:20**

![[dminer_rbx-7666917963462626578-frame_05_020s.jpg]]

**0:24**

![[dminer_rbx-7666917963462626578-frame_06_024s.jpg]]

## Related

- Profile: [[@dminer_rbx Profile]]

**In the vault:**

- d_ui_modifiers_corner_stroke_gradient
- [[TikTok - whyitsjohnny - Make Your GUI Look Better - UICorner, UIStroke, UIGradient and Spacing]]
- [[TikTok - dminer_rbx - Smooth Button Hover and Click Animation]]
- Skill - UI and GUI
- Art - UI and GUI Design
- c_ui_kit_anatomy
- b_genre_ui_style_catalog

## Source notes

- Summary written from the auto-transcript (speech-to-text, with some errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- His scripts and models are shared through Discord or comment links. They weren't fetched or copied.
- Package quality_reason: substantive: 8 dev terms (constraint, frame, text label, toolbox, tutorial, ui), 5 step cues, 124 transcript words
