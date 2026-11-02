---
title: "Focus streaming and remote sets"
tags: [research, roblox, camera, performance, streaming, claude-campaign, track-j]
date: 2026-10-25
---

# Focus streaming and remote sets

**Purpose:** make sure SMASH's far-away cinematic sets (CineSet132) render with full lighting and detail when the camera visits them, by managing `Camera.Focus` and streaming or preloading.

## Mechanism (own words)
- **Focus drives render priority.** The engine prioritises costly graphics work, such as lighting updates, around `Camera.Focus`. Dynamic lights like PointLights "may not render at distances far from the focus". The default camera keeps Focus on the subject. **In Scriptable mode Focus doesn't update**, so the docs say to set it every frame at RenderPriority.Camera (official Camera doc). The Customize-the-camera guide repeats that visual detail depends on distance to the focus point.
- **Remote sets** sit far from the arena on purpose (CineSet132 "builds remote sets far from the live map and owns lighting while on screen"). The camera is far from the player's character, so Focus must follow the *camera's subject on the set*.
- **Streaming:** if the place uses StreamingEnabled, parts near the player stream in first. A remote set may not be present when the camera arrives unless it's created client-side, persistent, or explicitly requested. This vault doesn't say whether SMASH uses streaming, so check before relying on it.
- **Distant staging:** the Knowledge note "Distant cinematic staging and streamed content" covers the streaming side, and this note adds the Focus rule.

## Rules for SMASH
1. Every cinematic frame: `camera.Focus = CFrame.new(currentSubjectPositionOnSet)`, usually the hero double's chest or the shot's look-at target.
2. **Preload** the set and assets before the first frame of the trip: build the set during the activation and connect beats (phases 1 to 3, about 2 to 4 s), and use `ContentProvider:PreloadAsync` for textures, meshes and animations used by the remote shots.
3. **Lights:** keep the number of dynamic lights on a set small (key, rim, one accent), because they're the first things to fade with distance from Focus.
4. **Teardown:** destroy the set in finish() (note 56). Leaving it costs memory and may leak light.

## Failure checklist
- [ ] Focus left at the player during remote shots, so set lights are missing or popping.
- [ ] The set builds on the same frame the camera arrives (visible pop-in).
- [ ] Assets not preloaded (grey textures on the first viewing).
- [ ] Sets never destroyed.

## Sources (what was read)
- Roblox `Camera.yaml` (Focus description) and "Customize the camera" guide (Focus detail note): https://create.roblox.com/docs/reference/engine/classes/Camera, https://create.roblox.com/docs/workspace/camera (official).
- Vault: [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Distant cinematic staging and streamed content](../../Development%20Studies/Cinematography/Distant%20cinematic%20staging%20and%20streamed%20content.md).
- `ContentProvider:PreloadAsync` is named from prior knowledge. Its page wasn't re-read this session.

## Evidence limits
The visual effect of a wrong Focus wasn't measured. See the exercise in note 47.

## Next exercise
Run note 47's PointLight-on-a-remote-set test and record whether the light disappears without a Focus update.

Related: [Roblox camera control fundamentals](47%20Roblox%20camera%20control%20fundamentals.md) · [Stage dim and abstract space](18%20Stage%20dim%20and%20abstract%20space%20during%20supers.md) · [Track D performance budget](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/25%20Performance%20budget%20and%20mobile%20limits.md) · [INDEX](INDEX.md)
