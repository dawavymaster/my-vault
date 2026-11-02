---
title: "Capturing trailer footage in Roblox"
tags: [research, trailer, capture, freecam, roblox, claude-campaign, track-j]
date: 2026-10-25
---

# Capturing trailer footage in Roblox

**Purpose:** a capture setup for SMASH trailer footage using Roblox's built-in free camera, the UI-hide shortcuts and a debug-tool wish list taken from a trailer editor's GDC talk.

## Built-in Roblox tools (official, read 2026-10-25)
- **Free camera mode:** `Left Shift + P` during a Studio playtest, or in live servers for the owner and editors. It detaches the camera, hides on-screen UI automatically, and supports WASD movement, E/Q for elevation, RMB-drag to rotate, scroll for FOV, **Z/C for roll (Dutch)**, and Shift for slow precise moves. Gamepad works too.
- **Config menu (↑):** per-control **Speed** and **Stiffness**. Lower stiffness adds damping "for smoother, more cinematic motion". There's also UI visibility (ScreenGuis, leaderboard), **Player Lock** (follow a chosen player) and **custom post-processing** (Depth of Field, Bloom, Blur, Color Correction, Sun Rays, Color Grading). These enhanced options require `Workspace.PlayerScriptsUseInputActionSystem` set to Enabled.
- **UI-hide shortcuts** (owner and editors, live or playtest): `Ctrl+Shift+G` for Core UI, `Ctrl+Shift+C` for ScreenGuis, `Ctrl+Shift+B` for BillboardGuis, `Ctrl+Shift+N` for nameplates.

## Derek Lieu's capture principles (GDC 2018 talk chapters plus blog)
From the chapter list of "Capturing Great Footage for Game Trailers" (vault copy `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/XpMBxfqc67A/`) and his debug-tools post:
- **Game capture is filmmaking:** composition (rule of thirds, a 3×3 grid on the monitor and in the editor), **eye trace**, and readability ("squint at your shots", watch clips at fast speed).
- **Performance:** act *as the character* with the controller, use a metronome for rhythm, controllers for slow moves and mouse and keyboard for sudden ones.
- **Capture higher resolution than the output.**
- **Bare-minimum debug tools:** HUD toggle, object highlights toggle, cursor toggle, **music toggle**, level skip, invincibility, inventory management.
- **For good-looking shots:** NPC control, **time freeze with a freecam**, slow motion in whole-number steps, a camera on a second controller, a freecam that follows positionally.
- **Freecams should look less "digital":** limit speed, add easing, avoid perfect constant orbits (see note 06).

## SMASH capture kit (proposal, Studio test copy only)
1. A staff-only admin panel ([Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md)) adding: spawn a bot with a chosen hero; **bot freeze**; **global time scale** (1, 0.5, 0.25 for capture, then speed up in the edit); invincibility; instant ultimate charge; music mute; hit-number toggle.
2. Capture at 1920×1080 or higher, 60 fps. Keep **a HUD version and a clean version** of each gameplay shot. The Rivals trailer keeps UI in gameplay proof ("TEAM UP ACTIVATED"), because the HUD can explain mechanics (also noted in the Directed Production trailer note).
3. **Shot log:** filename, hero, map, action, clean or HUD, good-take timecode.

## Failure checklist
- [ ] Capturing with nameplates and the leaderboard visible.
- [ ] Freecam at full stiffness and high speed (jerky, "digital").
- [ ] No music toggle, so in-game music is baked into the SFX.
- [ ] Footage from a hidden or held-back hero or map.
- [ ] Changes made to the live game for capture (do it in a test copy; no publishing).

## Sources (what was read)
- Roblox "Free camera mode": https://create.roblox.com/docs/workspace/camera/free-camera (official, full page).
- Roblox "Thumbnails" (freecam recommended for video thumbnails): https://create.roblox.com/docs/production/publishing/thumbnails (official).
- Derek Lieu GDC 2018 talk, vault copy metadata and chapter list (talk audio not reviewed). Slides PDF: https://www.dropbox.com/s/ghinw94vhx230mu/DerekLieu-Creating-Great-Game-Capture.pdf (downloaded; text extraction unfinished).
- Derek Lieu, "The best debug tools for game capture": https://www.derek-lieu.com/blog/2018/5/1/the-best-debug-tools-for-game-trailer-capture (primary practitioner).

## Evidence limits
The talk wasn't watched, so chapter titles stand in for content. The SMASH admin-tool features are proposals and haven't been built.

## Next exercise
In a Studio test copy, capture one 6-second shot with freecam at low stiffness and the UI hidden, and one with the default stiffness. Compare smoothness.

Related: [Trailer capture and the Alyx study](../../Directed%20Production/Direction%20and%20Trailers/07%20Trailer%20capture%20and%20the%20Alyx%20interaction%20study.md) · [Camera moves vocabulary](06%20Camera%20moves%20vocabulary%20in%20Roblox%20terms.md) · [Roblox video thumbnail rules](35%20Roblox%20video%20thumbnail%20rules.md) · [INDEX](INDEX.md)
