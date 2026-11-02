> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "What Is a CFrame"
tags: [source/tiktok, lesson/video, type/technique, reference]
creator: "@gnomecode"
platform: tiktok
url: https://www.tiktok.com/@gnomecode/video/7620763833002396950
date: 2026-03-24
duration_seconds: 59
views: 2084
likes: 81
comments: 11
shares: 2
saves: 16
video_id: "7620763833002396950"
quality: keep
quality_score: 7.6
stale_risk: true
api_checked: 2026-10-24
---

# What Is a CFrame

From [[@gnomecode Profile]] · [Watch on TikTok](https://www.tiktok.com/@gnomecode/video/7620763833002396950) · 2026-03-24 · 0:59

**Stats (as reported by TikTok):** 2,084 views · 81 likes · 11 comments · 2 shares · 16 saves

**Original caption:** What is a CFrame? #robloxdev

![[gnomecode-7620763833002396950-cover.jpg|240]]

## Summary

A quick visual explainer. A part has a position (X, Y, Z) and a rotation. If you copy only another part's position, the second part lands in the same spot but keeps its own tilt. A **CFrame** stores position and orientation together, so setting one part's `CFrame` to another's (he does it from the Studio command bar) makes them overlap exactly. He also shows where CFrame appears in the Properties window (Position + Orientation under *CFrame*).

## Key points

- Position alone = where. CFrame = where **and** which way it faces.
- `partB.CFrame = partA.CFrame` copies both, so partB ends up exactly on top of partA.
- The Properties window shows CFrame split into Position and Orientation. You can test one-liners in the command bar before writing a script.

## API check and corrections (Creator Docs, 2026-10-24)

> [!warning] stale_risk
> Posted 2026-03-24 (more than 6 months ago). Checked against create.roblox.com/docs on 2026-10-24. Corrections and newer options are below.

- `BasePart.CFrame`, `BasePart.Position`, `BasePart.Orientation` and the `CFrame` datatype (`CFrame.new`, `CFrame.Angles`, `CFrame.lookAt`, `.Position`, `.Rotation`) are all current (checked 2026-10-24). No corrections needed.
- To move a whole **Model**, use `PVInstance:PivotTo()` (Models and parts both have it) rather than setting each part's CFrame.

## Example (original, written for this vault)

_Not the creator's code. A fresh example of the same idea._

```lua
-- Original examples (run in the command bar or a Script)
local a = workspace.PartA
local b = workspace.PartB

b.Position = a.Position                          -- same spot, b keeps its own rotation
b.CFrame = a.CFrame                              -- same spot AND same rotation
b.CFrame = a.CFrame * CFrame.new(0, 5, 0)        -- 5 studs along a's own up axis
b.CFrame = CFrame.lookAt(b.Position, a.Position) -- turn b to face a
b.CFrame *= CFrame.Angles(0, math.rad(90), 0)    -- spin b 90 degrees around its own Y axis
```

## Keyframes

**0:11**

![[gnomecode-7620763833002396950-frame_02_011s.jpg]]

**0:25**

![[gnomecode-7620763833002396950-frame_04_025s.jpg]]

**0:40**

![[gnomecode-7620763833002396950-frame_06_040s.jpg]]

**0:47**

![[gnomecode-7620763833002396950-frame_07_047s.jpg]]

**0:55**

![[gnomecode-7620763833002396950-frame_08_055s.jpg]]

## Related

- Profile: [[@gnomecode Profile]]

**In the vault:**

- CFrame Basics
- CFrame Orientation
- CFrame lookAt and Angles
- CFrame Space
- CFrame ToObjectSpace and ToWorldSpace
- e_cframe_positioning_patterns
- Skill - Scripting (Luau)

## Source notes

- Summary written from the auto-transcript (faster-whisper small, which has some speech-to-text errors) and on-screen keyframes. The full transcript was not copied. Use the TikTok link for the original.
- Package quality_reason: substantive: 3 dev terms (cframe, frame, part), 4 step cues, 208 transcript words
