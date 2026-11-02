---
title: "Roblox camera system showcases measured"
tags: [research, roblox, camera, gameplay-camera, showcase, claude-campaign, track-j]
date: 2026-10-25
---

# Roblox camera system showcases measured

**Purpose:** record what community Roblox camera systems offer (from sampled frames of two showcases in the vault) and which features matter for keeping SMASH's gameplay camera and cutscene camera consistent.

## Evidence
1. **"Camera System Showcase" by Starless Studios** (`90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/Media/5ykNGNBptaI/reference.mp4`, 94 s). Frames every 3.75 s were read. The description lists: smooth follow and interpolation, cutscene support, custom shift lock, custom first person, target lock, adaptive zoom, wind effect, multi-platform support.
   - *Smooth follow* (1 to 8.5 s): the camera lags slightly behind a running avatar and settles.
   - *Cutscene support* (12 to 16 s): a desaturated low-angle MS of the avatar, then a cut to a high overhead wide (avatar tiny). That's a simple two-shot cutscene with a palette change.
   - *Target lock* (42 to 50 s): the camera keeps the player and a locked dummy both in frame, with a red marker on the target.
   - *Adaptive zoom* (53 to 65 s): the camera pulls in when entering a ship's interior and corridor, and out again in open space.
   - *Wind effect* (68 to 72 s): speed streak lines and a speed-gauge UI while driving fast.
   - *Multi-platform* (76 to 87 s): mobile buttons for First Person, Shift Lock and Lock-in.
   - *Shake effect* at the end.
2. **"Roblox Studio Cinematic Camera Showcase | Inspired by Twenty One" by ORBİ** (`…/Media/7-CZQ5xoX3M/reference.mp4`, 205 s, flash warning). Frames every 8.25 s were read. The whole piece is a **two-tone red-on-black** thresholded look (posters, the word "DEATH" in block letters, a spiky sculpture, a playing card) with slow camera drifts. Scene detection found no hard cuts at threshold 0.3, so it's a continuous-camera music-video style. It shows that an extreme palette via post-processing can carry mood without new assets, and that long single takes are possible.

## What matters for SMASH
- **Target lock** is a battlegrounds staple. SMASH's shoulder camera doesn't list one ([Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md)). It's out of scope here (a gameplay change needs owner approval), but if it's ever added, the cutscene *handback* should restore lock state too (note 55).
- **Adaptive zoom** mirrors SMASH's occlusion settings. Remote sets and arena interiors can cause the gameplay camera to snap in at handback if the hero ends near a wall. Choose return positions in open space (note 30).
- **Speed lines tied to speed** ("wind effect") are a gameplay-side echo of the cutscene speed-line patterns. That's useful for speedsters (Flash, A-Train) so the cinematic and gameplay looks match.
- **The two-shot "cutscene support"** shows that even a minimal camera system can switch palette plus angle for drama. SMASH's stage dim (note 18) is the richer version.
- **The two-tone look** is a possible *signature* for villain ultimates (Atrocitus red, Darkseid). Mind the owner's no-blinding-white rule and photosensitivity.

## Failure checklist
- [ ] Copying a community camera system wholesale without checking licence and ownership.
- [ ] Handback ignoring gameplay camera modes (lock, first person, shift lock).
- [ ] Returning the hero next to a wall, so adaptive zoom snaps.
- [ ] An extreme palette look applied to gameplay (cutscene only).

## Sources
Vault media (community showcases, leads for genre practice), sampled locally: frames every 3.75 s and 8.25 s respectively. Video descriptions were read from `reference.info.json`. Sheets: [Starless frames](Media/Starless%20camera%20system%20showcase%20frames.jpg), [ORBI frames](Media/ORBI%20cinematic%20camera%20showcase%20frames.jpg).

## Evidence limits
Stills only. The smoothness of "smooth follow" can't be judged from stills, and no code was available.

## Next exercise
Read SMASH's CityShoulderCamera (read-only) and list which of these features exist (follow lag, occlusion behaviour, lock). Record them in Camera and controls.

Related: [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [Stage dim](18%20Stage%20dim%20and%20abstract%20space%20during%20supers.md) · [Readability from the gameplay camera](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/27%20Readability%20from%20the%20gameplay%20camera.md) · [INDEX](INDEX.md)
