---
title: "Moving holds without twitch"
tags: [research, animation, holds, twitch, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Moving holds without twitch

**Purpose:** reconcile two owner demands that seem to conflict: "no dead holds" (Spider197, 2026-10-11) and "no twitchy movement" (2026-10-16). The answer is a **moving hold**: a pose that keeps living through slow, single-direction drift. It is neither frozen nor jittering.

## Mechanism (own words)

In classic animation a *moving hold* keeps a pose readable while the character stays alive. The animator keys the pose, then keys a slightly pushed version of it 8–24 frames later, so the body drifts slowly in one direction (sinking, settling, leaning further into the attitude). Slow-in/slow-out (Thomas and Johnston's principle 6) places more frames near the extremes, so the drift decelerates into rest.

**Twitch** is the opposite: direction reversals on short intervals with no motivation. On R6 it usually comes from (a) many small keys fighting each other, (b) overshoot interpolation (Elastic or Bounce easing) on held poses, (c) two animation tracks of equal priority blending against each other, or (d) runtime smoothing or procedural layers writing the same Motor6D. The vault's twitch diagnosis notes cover (c) and (d) as pipeline stages. This note covers authoring.

## R6 translation: the moving-hold recipe

| Hold length | Drift design | Amplitude | Easing |
|---|---|---|---|
| 8–15 frames (gesture hold) | One drift direction (the pose "sinks" into itself) | Torso 1–2°, root down 0.02–0.04 studs | Out on the arrival key, In on the departure |
| 15–45 frames (attitude hold) | Primary drift plus one delayed secondary (head settles 3–6 frames after the torso) | Torso 1.5–3°, head 2–4° | Cubic InOut. Never Elastic or Bounce on a hold |
| 45+ frames (listening, menacing) | Breath cycle: torso pitch 1.5–2.5° over 1.2–1.8 s, plus one weight-shift event per 2–3 s | — | Sine-like (Cubic InOut both ways) |

Rules:
1. **One reversal per 0.5 s at most** on any single joint during a hold. Count them.
2. **Different joints, different periods.** Breath on the torso (1.5 s) and head drift (2.3 s) never sync, so the loop does not look mechanical.
3. **Amplitude scales with shot size.** In a close-up, halve the values above. In a wide shot, holds can be nearly frozen because drift is invisible; spend the motion on the camera instead.
4. **Key count:** a hold needs 2 keys (arrive, depart) or 3 (arrive, settle, depart). Five or more keys inside 20 frames is a twitch generator.
5. **Status modifies drift** (see [status](03%20Status%20transactions%20with%20blocky%20bodies.md)). High status gets less drift and low status more.

## Distinguishing a held anime pose from a dead hold

A deliberate anime *graphic hold* (2–8 frames at the peak of an impact) is allowed to be fully frozen *if something else moves*: the camera, the VFX, or the opponent reacting. Sakuga timing uses exactly this contrast (see [sakuga translated](27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md)). A dead hold is a frozen frame where nothing in the shot moves.

## Failure checklist

- [ ] No joint reverses direction more than once per 0.5 s during a hold.
- [ ] No Elastic or Bounce easing arrives at or leaves a held pose.
- [ ] Is anything frozen longer than 8 frames with no camera or VFX motion? That is a dead hold.
- [ ] Do breath and drift periods differ per joint?
- [ ] Hold key count ≤3 per 20 frames.
- [ ] No runtime procedural layer or smoothing writes the same joint during the cutscene (check the pipeline first).

## Sources and what was read

- Wikipedia summary of Thomas and Johnston's twelve principles (slow in/slow out, timing): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation. Fetched.
- Roblox Animation Editor easing styles (Linear, Constant, CubicV2, Elastic, Bounce; In/Out/InOut): https://create.roblox.com/docs/animation/editor. Fetched.
- DevForum, "Tips on smooth animation" (community lead: copy-paste keys for sudden snaps, vary loops): https://devforum.roblox.com/t/tips-on-smooth-animation/1025384. Fetched.

## Evidence limits

The amplitude and period values are original proposals and have not been measured from reference footage. Eclipse's own easing set was not verified in this track; check the installed version's interpolation options against the Roblox list.

## Next exercise

Export joint curves from one cutscene the owner called twitchy. Count direction reversals per joint per 0.5 s window and list every window that breaks rule 1. Fix only those windows by deleting keys (never by adding smoothing), and compare at normal speed.

Related: [Track B index](INDEX.md) · [Twitch diagnosis by first failing stage](../../Directed%20Production/Eclipse%20and%20Animation/07%20Twitch%20diagnosis%20by%20the%20first%20failing%20stage.md) · [Graphic holds without accidental stutter](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/07%20Graphic%20holds%20without%20accidental%20stutter.md) · [Idles that breathe](25%20Idles%20that%20breathe%20without%20visible%20loops.md)
