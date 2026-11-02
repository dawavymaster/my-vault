---
title: "Hitstop freeze and held camera frames"
tags: [research, cinematography, hitstop, freeze-frame, camera, claude-campaign, track-j]
date: 2026-10-25
---

# Hitstop freeze and held camera frames

**Purpose:** decide what the **camera** does while the fighters are frozen in hitstop or a dramatic freeze. Track A note 05 covers the body-side freeze and Track D note 14 the VFX spacing. This note covers only the camera choice.

## Mechanism (own words)

When the action freezes on contact, the camera has three options, and each says something different:

1. **Camera freezes too (true freeze-frame).** The whole image stops. It reads as a graphic punctuation, like a comic panel. The Tekken 8 Rage Art finisher (sampled 106.9 to 107.8 s) holds the punch nearly static for about 0.9 s with radial streaks, then snaps back into motion with a wide swoosh. Use it for the single biggest hit.
2. **Camera keeps moving while the bodies are frozen (a "bullet-time" drift).** A slow push or 10° to 30° orbit around frozen actors reveals the contact in 3D. It feels like time stopped *for the world* but not for the viewer. It's perfect for Doctor Strange's time freeze, where the fiction *is* stopped time.
3. **Camera jolts on the freeze start.** Bodies freeze, and the camera receives a 2 to 3 frame kick (roll 3° to 6°, FOV punch +6° to +10°, a slight push), then holds still for the rest of the freeze. This is the most common game-feel version.

**Held camera frames (camera "on twos").** Anime often updates camera moves on twos or threes, like the drawings, so pans and shakes step instead of gliding. Guilty Gear Xrd and Strive are widely discussed for keeping held, limited-animation timing even in 3D (community discussion on BlenderNation, Arc System Works interviews read here only for art philosophy). For Roblox, a stepped camera means updating the camera CFrame only every 2nd or 3rd rendered 60 fps frame during stylised sections and holding in between. That's simple to do and very recognisable. Use it for accents, not whole cutscenes. Smooth camera moves under stepped bodies look like a mismatch, and stepped cameras on smooth bodies look like lag.

## Application to Smash Universe

| Moment | Freeze length (60 fps) | Camera choice |
|---|---|---|
| Normal cutscene contact | 3 to 5 frames | option 3 (jolt, then hold) |
| Heavy contact in the exchange | 6 to 9 frames | option 3 plus palette impact frame (note 15) |
| Finisher | 10 to 20 frames | option 1 (graphic hold), *but no slow motion afterwards* (owner) |
| Fiction-driven stop (Strange time freeze, Flash speed-time) | 0.6 to 2.0 s | option 2 (drift or orbit among frozen bodies) |

- During a freeze, keep trauma shake *paused* and resume it on release. Shaking a frozen image reads as a bug.
- Stepped camera accents: a 2-frame step on a short pan into the activation pose, for an anime flavour.

## Failure checklist
- [ ] Freeze-frames longer than about 0.4 s on ordinary hits (owner: "no dead holds").
- [ ] The camera keeps shaking during a freeze-frame.
- [ ] A bullet-time orbit with VFX still animating at full speed (freeze the emitters or make it deliberate).
- [ ] Stepped camera with smooth body animation for long stretches, which looks like lag.
- [ ] The freeze hides the contact pose (the fist must be touching).

## Sources (what was read)
- Vault official media: Tekken 8 Steve reveal trailer, sampled every 0.3 s across 97 to 109 s ([sheet](Media/Tekken8%20Steve%20Rage%20Art%20frames%2097-109s.jpg)).
- BlenderNation post on Motomura's GDC 2015 talk, plus its comment thread on limited animation as chosen poses (community lead): https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/
- Invenglobal interview with GGST director Akira Katano (art philosophy; no camera specifics): https://www.invenglobal.com/lol/articles/14229/exclusive-a-glance-into-guilty-gear-strives-art-with-director-akira-katano
- Track A note 05 (hitstop numbers) and the Studio Mastery note on graphic holds without stutter.

## Evidence limits
The GDC talk and the Strive Unreal interview couldn't be read (the PDF host refused connections, and the Unreal page returned 403). Claims about Arc System Works' camera stepping are not verified from primary sources.

## Next exercise
On one finisher, A/B the camera options 1 and 3 and log which the owner picks. Try a 2-frame stepped camera on one pan and ask whether it reads as "anime" or as "lag".

Related: [Track A hitstop](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Track D hit-stop spacing](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/14%20Hit-stop%20and%20impact%20spacing.md) · [Graphic holds without stutter](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/07%20Graphic%20holds%20without%20accidental%20stutter.md) · [Speed ramps](09%20Speed%20ramps%20and%20time%20remapping%20at%20runtime.md) · [INDEX](INDEX.md)
