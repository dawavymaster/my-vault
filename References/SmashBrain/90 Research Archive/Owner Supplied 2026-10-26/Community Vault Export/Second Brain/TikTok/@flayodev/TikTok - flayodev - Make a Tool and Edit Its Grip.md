> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Make a Tool and Edit Its Grip"
tags: [source/tiktok, lesson/video, type/tool, guide, topic-studio-workflow]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7648986592819825953
date: 2026-06-08
duration_seconds: 30
views: 96300
likes: 5396
comments: 81
shares: 617
saves: 4163
video_id: "7648986592819825953"
quality: keep
quality_score: 6.5
stale_risk: false
api_checked: 2026-10-24
---

# Make a Tool and Edit Its Grip

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7648986592819825953) · 2026-06-08 · 0:30

**Stats (as reported by TikTok):** 96,300 views · 5,396 likes · 81 comments · 617 shares · 4,163 saves

**Original caption:** How to make a tool and change the grip in Roblox Studio? #robloxdev #robloxstudio #robloxstudiotutorial

![[flayodev-7648986592819825953-frame_01_002s.jpg|240]]

## Summary

Turns any model into a holdable tool with two community plugins. Select your model, open the **Plugins** tab and run a "Tool maker" plugin. It wraps the model in a `Tool`, then you drag that Tool into **StarterPack** so every player spawns with it. If the hold looks wrong, open a "Tool Grip Editor" plugin with the tool selected, drag the in-hand preview until it sits right, close the editor, and drag the tool back into StarterPack.

## Key points

- You can do the same thing by hand: insert a `Tool`, put your parts in it, and name the part the hand should hold **`Handle`**. Weld every other part to the Handle (WeldConstraint) and unanchor them all.
- Anything in **StarterPack** is copied into each player's Backpack when they spawn. For testing, press Play and the tool shows up in the hotbar.
- A grip editor only changes one property, `Tool.Grip` (a CFrame). If you don't want a plugin, nudge that value in the Properties window and re-test.
- Both plugins are third-party and only linked from his Discord. Install plugins from the Creator Store, check the author and reviews, and be wary of anything that asks for script injection permission.

## API check and corrections (Creator Docs, 2026-10-24)

- `Tool.Grip` is a **CFrame** that sets how the tool is positioned and rotated relative to the hand. The older `GripPos`, `GripForward`, `GripRight` and `GripUp` properties are hidden components of the same value, so set `Grip` instead.
- A tool needs exactly **one** part named `Handle` (a direct child of the Tool). If there are several, one is picked at random and the character may hold the wrong end. Set `Tool.RequiresHandle = false` for "handle-less" tools like spells or menus.
- The Handle attaches to `RightHand` (R15) or `Right Arm` (R6).
- `StarterPack` puts copies of its tools into each player's Backpack on spawn. `Tool.CanBeDropped` controls whether Backspace drops it.

## Example (original, written for this vault)

```lua
-- Command Bar: tilt a selected tool so it is held upright, 0.4 studs lower
local tool = game.Selection:Get()[1]
if tool and tool:IsA("Tool") then
	tool.Grip = CFrame.new(0, -0.4, 0) * CFrame.Angles(math.rad(90), 0, 0)
end
```
Tweak the offset and angles, test, and repeat. This is exactly what a grip editor does visually.

## Keyframes

**0:02** · Finished tool in hand
![[flayodev-7648986592819825953-frame_01_002s.jpg]]

**0:06** · Model selected, Plugins tab
![[flayodev-7648986592819825953-frame_02_006s.jpg]]

**0:10** · Tool created from the model
![[flayodev-7648986592819825953-frame_03_010s.jpg]]

**0:19** · Grip editor preview
![[flayodev-7648986592819825953-frame_05_019s.jpg]]

**0:23** · Tool dragged into StarterPack
![[flayodev-7648986592819825953-frame_06_023s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** Tools · Guide - Tools and Combat Hitboxes · e_tools_and_leaderboards · [[TikTok - dminer_rbx - Give a Tool from a ProximityPrompt]] · Studio Plugins · Plugin Security and Permissions · Extras - Studio Workflow

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- Frame 7 (0:27) is a third-party QR-code ad for a Discord server and was left out. The package cover image was corrupted, so the first keyframe stands in for it.
- Import filter: substantive: 2 dev terms (plugin, server), 7 step cues, 103 transcript words
