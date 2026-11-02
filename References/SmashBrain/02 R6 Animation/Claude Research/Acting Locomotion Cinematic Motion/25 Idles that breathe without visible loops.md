---
title: "Idles that breathe without visible loops"
tags: [research, animation, idle, loop, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Idles that breathe without visible loops

**Purpose:** the idle is the most-watched animation in a fighting game lobby and the default state inside cutscenes between beats. This note covers how to make an idle feel alive and character-specific without twitching or an obvious loop seam.

## Mechanism (own words)

- Roblox's Animation Editor does **not blend the last keyframe into the first** when looping. You duplicate the first keys at the end for a seamless loop (official documentation).
- Community DevForum advice (a lead, not an authority): make idles longer and varied so players cannot see the restart point. One poster suggests very long idles; another notes predictable loops break the illusion.
- Classic practice: an idle is a **moving hold** (see [moving holds](10%20Moving%20holds%20without%20twitch.md)) with breathing plus occasional *events* (a weight shift, a look around, a fidget) that reveal character.

## R6 translation

**Layered-period idle (single clip):**

| Layer | Joint | Amplitude | Period |
|---|---|---|---|
| Breath | Torso pitch, plus a tiny root rise | 1.5–2.5°, +0.02 studs | 1.6 s |
| Arm sway | Shoulders (offset left and right by 6 frames) | 2–3° | 3.2 s (2 breaths) |
| Head drift | Neck yaw | 3–5° | 4.8 s (3 breaths) |
| Weight shift (event) | Root and legs (see [weight shifts](09%20Weight%20shifts%20and%20contrapposto%20on%20R6.md)) | 0.2 studs | Once per clip |

Make the clip length the **least common multiple** of the layer periods, so every layer loops cleanly: 1.6 / 3.2 / 4.8 s → a 9.6 s clip. Inside it the combined motion does not visibly repeat for nearly 10 seconds.

**Idle variants (events):** author 2–3 one-shot "fidget" clips (2–4 s each) per hero: look around, crack the neck, adjust a glove, check a weapon. Play them on top at Action priority on the upper body only, at random intervals of 8–20 s. This uses the Roblox priority override (see [layered correction](16%20Reference%20cleanup%20as%20layered%20correction.md)). Crossfade them in and out over 0.2–0.3 s.

**Character-specific idles** (tie to [psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md)):
- Protector: chest-up, slow breath (2.0 s period), minimal drift.
- Predator: low, nearly still, with long head turns (8 frames per 30°) and very occasional ones.
- Speedster: quick weight shifts every 1–2 s, bouncing on the spot (root ±0.05 at 2 Hz). The owner-approved Flash/A-Train/Reverse-Flash idle twitch clones are a **separate, approved VFX** feature. Do not alter them.
- Brute: heavy breath (3–4° torso), wide stance, arms hanging forward.

## Failure checklist

- [ ] Loop seam: are the first keys duplicated at the end (Roblox does not blend)?
- [ ] Are the layer periods non-equal, and does the clip length equal their LCM?
- [ ] Is there no joint reversal faster than once per 0.5 s?
- [ ] Do fidgets play only on the upper body and avoid fighting locomotion priority?
- [ ] Do feet stay planted through the weight-shift event?
- [ ] Approved idles (including speedster blur clones) left unchanged unless the owner asks.

## Sources and what was read

- Roblox Animation Editor documentation (looping does not blend last to first): https://create.roblox.com/docs/animation/editor. Fetched.
- DevForum, "Tips on smooth animation" (community: longer, varied idles): https://devforum.roblox.com/t/tips-on-smooth-animation/1025384. Fetched.
- DevForum, "Tips on animating" (community; search snippet on long idles): https://devforum.roblox.com/t/tips-on-animating/3091970. Snippet only.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (speedster idle clones, 2026-10-10).

## Evidence limits

The period and amplitude values are original proposals. The idle approach must not override approved existing idles without an owner request. Fidget-layer priority behaviour should be tested in a scratch place.

## Next exercise

Build a 9.6 s layered idle for a test R6 rig. Watch it for 60 seconds and note any moment where the loop is detectable. Then add one fidget at random intervals and repeat.

Related: [Track B index](INDEX.md) · [Moving holds](10%20Moving%20holds%20without%20twitch.md) · [Loop boundaries beyond matching the first pose](../../Development%20Studies/Animation%20and%20rigging/Loop%20boundaries%20beyond%20matching%20the%20first%20pose.md) · [Psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md)
