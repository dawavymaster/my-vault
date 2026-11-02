> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Click to Respawn GUI with a RemoteEvent"
tags: [source/tiktok, lesson/video, type/technique, guide, topic-ui-gui, topic-scripting-luau]
creator: "@killedblox"
platform: tiktok
url: https://www.tiktok.com/@killedblox/video/7687718069312982286
date: 2026-09-20
upload_time_utc: 2026-09-20T20:32:46Z
duration_seconds: 89
views: 2536
likes: 52
comments: 1
shares: 2
saves: 26
music: "original sound - killedblox - killedblox"
hashtags: ["gui", "roblox", "robloxstudio", "tutorials"]
video_id: "7687718069312982286"
transcript_language: "en"
---

# Click to Respawn GUI with a RemoteEvent

From [[@killedblox Profile]] · [Watch on TikTok](https://www.tiktok.com/@killedblox/video/7687718069312982286) · 2026-09-20 · 1:29

**Stats (as reported by TikTok):** 2,536 views · 52 likes · 1 comments · 2 shares · 26 saves

![[killedblox-7687718069312982286-cover.jpg|240]]

## Summary

A "You died" screen with a Respawn button. A ScreenGui `DeadUI` (IgnoreGuiInset on, kept disabled until death) holds a Main frame, a TextLabel and a TextButton. Players.RespawnTime is set to `inf` so the player stays dead until they click. A LocalScript shows the GUI on `Humanoid.Died` and fires a RemoteEvent `Respawn` in ReplicatedStorage when the button is clicked; a server Script answers with `player:LoadCharacterAsync()`.

## Key points

- IgnoreGuiInset lets a full-screen death overlay cover the top bar area.
- RespawnTime = inf stops automatic respawn while keeping CharacterAutoLoads on, so the first spawn still happens.
- The client can't load characters itself: it asks the server through a RemoteEvent.
- `LoadCharacterAsync` is the current name; `LoadCharacter` was renamed in January 2026 and the old name is deprecated.

## Steps for a Roblox dev

_Code below is copied from the on-screen editor in the video (lightly condensed)._

1. StarterGui > ScreenGui `DeadUI`: enable IgnoreGuiInset and set Enabled to false. Add a Main frame, a TextLabel ("YOU DIED!") and a TextButton `Respawn`.
2. Players service: set RespawnTime to `inf`.
3. ReplicatedStorage: insert a RemoteEvent named `Respawn`.
4. LocalScript `ClientDead` in DeadUI:

   ```lua
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local Event = ReplicatedStorage.Respawn

   local ScreenGUI = script.Parent
   local Main = ScreenGUI.Main
   local Button = Main.Respawn

   local Player = game.Players.LocalPlayer
   local Character = Player.Character or Player.CharacterAdded:Wait()
   local Humanoid = Character:WaitForChild("Humanoid")

   Humanoid.Died:Connect(function()
   	ScreenGUI.Enabled = true
   end)

   Button.MouseButton1Click:Connect(function()
   	Event:FireServer()
   end)
   ```
5. Script `ServerDead` in ServerScriptService:

   ```lua
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local Event = ReplicatedStorage.Respawn

   Event.OnServerEvent:Connect(function(Player)
   	Player:LoadCharacterAsync()
   end)
   ```
6. Playtest: touch a kill brick, the GUI appears, click Respawn.

## Code check

_Checked on import (2026-10-24) for correctness and best practice._

- Works as shown, because DeadUI's ResetOnSpawn is on by default: after a respawn the GUI resets and the LocalScript runs again for the new character. If you turn ResetOnSpawn off, the script keeps watching the old, dead Humanoid and the screen never shows again.
- Security gap: the server respawns whoever fires the remote, dead or alive. An exploiter can fire it at any time to reload their character (escape a trap, reset position, refresh tools). Check on the server first, for example only respawn if `Player.Character` is missing or its Humanoid's Health is 0 (see Never Trust the Client, Server Sanity Checks).
- Add a simple debounce or rate limit on the server so button spam can't queue several reloads; Roblox advises waiting for CharacterAppearanceLoaded before calling LoadCharacterAsync again.
- Use `Button.Activated` for touch and gamepad support, and `game:GetService("Players")` instead of `game.Players`.

## Caption

Click to Respawn GUI in Roblox Studio #roblox #robloxstudio #tutorials #gui

## Transcript

_Auto-transcribed (faster-whisper small), so expect mistakes (e.g. "ShopTogger" = Shop Toggle, "Printella world" = print hello world)._

- `[0:00]` How to make a click to respawn UI in Roblox Studio
- `[0:03]` First, insert a screen GUI and call it Dead UI. Make sure to enable Ignore GUI Inset.
- `[0:09]` Then, insert a frame. Call it main and customize it however you'd like.
- `[0:13]` Then, insert a text label. This is what's going to say, you died.
- `[0:20]` Finally, insert a text button. This is the button that you'll click in order to respawn.
- `[0:25]` You don't need to do this, but I'm going to insert a background frame to make it look
- `[0:29]` Next, go to the player's service and set the respawn time to infinite.
- `[0:33]` Then, go to replicated storage and insert a remote event.
- `[0:37]` Call the event respawn. Next, go to your Dead UI and insert a local script.
- `[0:42]` Name it Client Dead. Remove the print hello world.
- `[0:45]` Firstly, let's reference our event instead of replicated storage.
- `[0:48]` Then, let's reference the Dead UI, the mainframe, and our text button.
- `[0:52]` Then, we must locate our player, the character, and wait for the character's humanoid.
- `[0:57]` We will check to see if the humanoid has died. If so, we need to show the GUI.
- `[1:01]` Finally, let's fire the remote event to the server via the button.
- `[1:05]` Lastly, insert a script. Name it Server Dead.
- `[1:09]` Same thing, remove the print hello world. Let's reference the event instead of replicated storage.
- `[1:13]` And then finally, we're going to listen for a server event.
- `[1:16]` When it's fired, we will load the character. Now, let's play test.
- `[1:20]` And as you can see, when we walk over this kill brick, we die and then we see the UI.
- `[1:25]` Once we click the button, we respon. Follow, subscribe, and like for more.

## Keyframes

**0:05**

![[killedblox-7687718069312982286-frame_01_005s.jpg]]

**0:16**

![[killedblox-7687718069312982286-frame_02_016s.jpg]]

**0:27**

![[killedblox-7687718069312982286-frame_03_027s.jpg]]

**0:38**

![[killedblox-7687718069312982286-frame_04_038s.jpg]]

**0:50**

![[killedblox-7687718069312982286-frame_05_050s.jpg]]

**1:01**

![[killedblox-7687718069312982286-frame_06_061s.jpg]]

**1:12**

![[killedblox-7687718069312982286-frame_07_072s.jpg]]

**1:23**

![[killedblox-7687718069312982286-frame_08_083s.jpg]]

## Related

- Profile: [[@killedblox Profile]]

**In the vault:**

- RemoteEvents
- Never Trust the Client
- Server Sanity Checks
- Guide - RemoteEvent Security and Server Validation
- Character Spawn Order
- Humanoid Health
- GuiInset and Safe Areas
- GuiButton Activated Event
