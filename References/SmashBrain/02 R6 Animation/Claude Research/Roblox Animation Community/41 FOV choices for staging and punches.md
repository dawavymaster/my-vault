---
title: "FOV choices for staging and punches"
tags: [research, animation, roblox, camera, fov, track-h, claude-campaign]
date: 2026-10-25
---

# FOV choices for staging and punches

**Purpose:** give exact field-of-view values for Roblox cutscenes and combat camera accents, combining official limits with community practice.

## Mechanism (own words)

Official facts:
- `Camera.FieldOfView` is the **vertical** FOV in degrees, clamped 1-120, default **70**. Horizontal FOV follows the screen's aspect ratio.
- The docs suggest lowering FOV for magnification (binoculars) and raising it while sprinting for a sense of speed, and warn that extreme values disorient players.
- `FieldOfViewMode` chooses which FOV stays constant when the viewport resizes (vertical by default, or diagonal).
- On phones, part of the view can sit under notches or cutouts (see `ViewportSize`).

Community practice:
- The Moon guide (476330) advises a **lower FOV of 20-50 for scenes** (dialogue, slice of life, game cutscenes) unless an impact is happening, to "focus on the staging".
- Blender-to-Roblox camera transfer needs FOV conversion; the vault's bridge experiments found exact-FOV boundary failures ([EP19](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP19%20FOV%20conversion%20must%20preserve%20framing.md)).

Why low FOV helps blocky characters: a narrow lens flattens perspective, so R6 blocks look less distorted and silhouettes read as shapes. A wide lens close to a character exaggerates the nearest limb, which is useful for one impact frame and ugly for dialogue.

## Exact values for SMASH (proposal)

| Situation | FOV | Timing |
|---|---|---|
| Gameplay | 70 (default) | — |
| Dialogue/reaction shot in a cutscene | 30-45 | Hold |
| Hero intro wide | 50-60 | Hold |
| Ultimate wind-up push | 70 → 55 | 0.4-0.6 s, Quad Out (tween meaning) |
| Impact punch-in | 70 → 60 in 0.05 s, back to 70 in 0.25 s | Once per big hit; not on M1 |
| Speed/dash feel | 70 → 78 | While dashing; back in 0.2 s |

Keep FOV changes on a separate track from the camera CFrame so they can be tuned without re-keying the move.

## Failure checklist

- [ ] Wide FOV on a dialogue close-up (distorted heads).
- [ ] FOV punch on every M1 (nausea, noise).
- [ ] FOV not restored after a cutscene.
- [ ] Blender lens value pasted as a Roblox FOV without conversion.
- [ ] Framing checked only on a 16:9 monitor, not a phone.

## Sources and what was read

- Roblox Camera reference (FieldOfView, FieldOfViewMode): https://create.roblox.com/docs/reference/engine/classes/Camera. Read.
- DevForum tutorial (lead): Moon 2 unofficial guide, https://devforum.roblox.com/t/476330. Read (tip 3).
- Vault: [EP19](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP19%20FOV%20conversion%20must%20preserve%20framing.md).

## Evidence limits

Values are proposals; no shot was reviewed.

## Next exercise

Frame one SMASH hero at FOV 35, 55 and 70 from equal screen height; compare silhouettes as stills.

Related: [Track H index](INDEX.md) · [Route C tweened shots](39%20Camera%20route%20C%20-%20tweened%20offset%20shots.md) · [Camera handback](40%20Camera%20handback%20and%20safety%20rules.md) · [B29 shot pacing](../Acting%20Locomotion%20Cinematic%20Motion/29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md)
