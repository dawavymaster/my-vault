> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Shop Toggle UI with a LocalScript"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@killedblox"
platform: tiktok
url: https://www.tiktok.com/@killedblox/video/7684800915152358670
date: 2026-09-12
upload_time_utc: 2026-09-12T23:52:40Z
duration_seconds: 66
views: 39000
likes: 1709
comments: 35
shares: 147
saves: 1243
music: "original sound - killedblox - killedblox"
hashtags: ["roblox", "robloxstudio", "tutorials"]
video_id: "7684800915152358670"
transcript_language: "en"
---

# Shop Toggle UI with a LocalScript

From [[@killedblox Profile]] · [Watch on TikTok](https://www.tiktok.com/@killedblox/video/7684800915152358670) · 2026-09-12 · 1:06

**Stats (as reported by TikTok):** 39,000 views · 1,709 likes · 35 comments · 147 shares · 1,243 saves

![[killedblox-7684800915152358670-cover.jpg|240]]

## Summary

Builds a basic open/close shop menu. In StarterGui, a ScreenGui holds a Frame named Shop and a TextButton named Toggle, both set to AnchorPoint (0.5, 0.5) and sized with Scale instead of Offset so the layout holds up on phones. A LocalScript in the ScreenGui connects the button's MouseButton1Click and flips `shop.Visible = not shop.Visible`.

## Key points

- AnchorPoint 0.5, 0.5 makes the UI position and scale from its centre, not the top-left corner.
- Size with Scale (not Offset) so the menu fits different screen sizes, including mobile.
- One line toggles the menu: `shop.Visible = not shop.Visible`.
- The LocalScript sits inside the ScreenGui and finds the Frame and button through `script.Parent`.

## Steps for a Roblox dev

_Code below is copied from the on-screen editor in the video (lightly condensed)._

1. StarterGui > insert a ScreenGui (name it anything).
2. Insert a Frame named `Shop`; set AnchorPoint to (0.5, 0.5) and use Scale for Size.
3. Insert a TextButton named `Toggle`; same AnchorPoint and Scale sizing. Style both as you like.
4. Insert a LocalScript in the ScreenGui:

   ```lua
   local shop = script.Parent.Shop
   local toggle = script.Parent.Toggle

   toggle.MouseButton1Click:Connect(function()
   	shop.Visible = not shop.Visible
   end)
   ```
5. Set the Shop frame's Visible to false if it should start closed, then Play and click the button.

## Code check

_Checked on import (2026-10-24) for correctness and best practice._

- Correct and fine for a beginner. The code shown matches what is said.
- Better practice: use `toggle.Activated` instead of `MouseButton1Click`. Activated also fires for touch and gamepad, which matters given the video's own mobile point (see GuiButton Activated Event).
- The video doesn't show setting the Shop frame's Visible to false first. If it is left visible, the first click hides it instead of opening it.
- For a real shop, add a close button inside the frame and think about gamepad focus, so the menu isn't toggle-only.

## Caption

How to Make a Shop Toggle UI | ROBLOX #roblox #robloxstudio #tutorials

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "ShopTogger" = Shop Toggle, "Printella world" = print hello world)._

- `[0:00]` How to make a ShopTogger UI in under 1 minute
- `[0:02]` First find starter GUI and insert a screen GUI
- `[0:05]` Name this to whatever you'd like
- `[0:06]` Next insert a frame
- `[0:07]` This is going to be the main UI that opens upon clicking our UI button
- `[0:11]` Make sure to set the anchor point to 0.5
- `[0:13]` So that the UI scale is at the center and not the corner
- `[0:16]` Set the size type of the UI to scale rather than offset
- `[0:20]` Make sure you name this frame Shop
- `[0:22]` After that insert a text button
- `[0:24]` This is what is going to allow us to open the menu
- `[0:26]` Just like the Shop UI itself
- `[0:27]` Set the anchor point to 0.5 and its scale type to size
- `[0:31]` This is so mobile players can view your UI properly with their devices
- `[0:35]` Make sure you name this button Toggle
- `[0:37]` You are free to customize the UI how you'd like
- `[0:43]` Next insert a local script in the screen GUI
- `[0:46]` Remove the print hello world and replace it with the local variables
- `[0:49]` Referencing the Shop UI and the toggle button
- `[0:51]` Then call for a mouse button one click event function for the toggle button
- `[0:54]` In the empty space set the visibility of the Shop UI to the opposite of what it is
- `[0:58]` Finally click play
- `[0:59]` Once we load in we can test to see if it works
- `[1:02]` And it does
- `[1:02]` Let me know if this helped you and let me know what you want to see next
- `[1:05]` But until then this is

## Keyframes

**0:04**

![[killedblox-7684800915152358670-frame_01_004s.jpg]]

**0:12**

![[killedblox-7684800915152358670-frame_02_012s.jpg]]

**0:20**

![[killedblox-7684800915152358670-frame_03_020s.jpg]]

**0:28**

![[killedblox-7684800915152358670-frame_04_028s.jpg]]

**0:37**

![[killedblox-7684800915152358670-frame_05_037s.jpg]]

**0:45**

![[killedblox-7684800915152358670-frame_06_045s.jpg]]

**0:53**

![[killedblox-7684800915152358670-frame_07_053s.jpg]]

**1:01**

![[killedblox-7684800915152358670-frame_08_061s.jpg]]

## Related

- Profile: [[@killedblox Profile]]

**In the vault:**

- GuiButton Activated Event
- AnchorPoint
- UDim2 Scale vs Offset
- ScreenGuis
- UI Menus and Windows Pattern
- Guide - Tweening UI
- Guide - Game Passes and Developer Products Shop
