---
title: "The twelve principles audited for rigid R6"
tags: [research, animation, principles, r6, claude-campaign, track-b]
date: 2026-10-25
---

# The twelve principles audited for rigid R6

**Purpose:** Claude often quotes the twelve principles generically ("add squash and stretch"). Some cannot be done on R6 and need a substitute. This note gives each principle a verdict and a concrete R6 implementation.

## Mechanism (own words)

Thomas and Johnston's *The Illusion of Life* (1981) codified twelve principles from Disney's hand-drawn practice. They remain the shared vocabulary of animation critique, including in games. They assume flexible drawings. A rigid six-part rig keeps the *goals* of each principle but must change many of the *methods*. The LEGO Movie team explicitly dropped squash and stretch and motion blur for rigid minifigures (see [LEGO and Minecraft](06%20Faceless%20acting%20lessons%20from%20LEGO%20and%20Minecraft.md)).

## Audit

| # | Principle | Verdict on R6 | R6 method |
|---|---|---|---|
| 1 | Squash and stretch | **Not available** (no part scaling; the owner keeps the body proportions) | Substitute *body-level* squash: root drop plus arms and legs tucking toward the torso (squash), then full extension (stretch). Spacing contrast does the rest. Non-mesh VFX trails can suggest stretch on fast travel. |
| 2 | Anticipation | **Full** | Opposite-direction move before the action: 15–40% of the main travel, 0.15–0.3 s for big moves (owner kick rule), 2–4 frames for jabs |
| 3 | Staging | **Full, and more important** | Camera at 3/4, separated silhouettes, one action at a time (see [silhouette](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md)) |
| 4 | Straight-ahead vs pose-to-pose | **Pose-to-pose preferred** | Key poses first in stepped mode, then breakdowns (see [block stepped then spline](17%20Block%20stepped%20then%20spline%20without%20losing%20poses.md)) |
| 5 | Follow-through and overlap | **Partial: timing only** | Peak-time cascade across root, torso, shoulder and head (see [overlap](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md)). Real follow-through on capes and props |
| 6 | Slow in / slow out | **Full** | Easing per key. Cubic In/Out. Avoid Linear on organic arrivals and Elastic on holds |
| 7 | Arcs | **Full, with care** | Rigid arms swing on true arcs automatically. The *root* path and the *hand* path in world space need checking, since linear root interpolation makes straight, mechanical travel. Add a mid key to curve root paths |
| 8 | Secondary action | **Full** | Head looks, the free arm gestures, a cape moves. Never let it compete with the primary action (cut it if it steals focus) |
| 9 | Timing | **Full, and the main tool** | Frame counts decide weight. Heavy = longer anticipation and settle. Snappy = 3–6 frame strikes (owner) |
| 10 | Exaggeration | **Full, through pose and timing** | Push angles to the "stylised max" in the [channel budget](07%20The%20R6%20expressive%20channel%20budget.md). Exaggerate *spacing* (fast-out of anticipation) instead of shape |
| 11 | Solid drawing | **Becomes "solid posing"** | Avoid twinning. Use 3/4 views. Keep the volume of the pose clear. Check block intersections from the shot camera |
| 12 | Appeal | **Full** | Clear silhouette, one signature gesture per hero (see [psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md)), clean holds |

## The substitution for squash and stretch, in detail

For a jump:
- **Squash:** root drops 0.3–0.5 studs (legs pitch to keep the feet planted), torso pitches forward 10–20°, arms swing back 30–60°. Duration 4–8 frames.
- **Stretch:** at takeoff, everything extends: legs straight down (pitch 0 or slightly back), torso upright or arched back 5°, arms swing up past the head (pitch 150–170°). It is held for only 1–3 frames, because the extension is the read.
- Spacing between squash and stretch is very wide (1–2 frames of transition), so the eye fills in the stretch.

## Failure checklist

- [ ] No instruction asks for part scaling or bending on R6.
- [ ] Squash and stretch, if requested, is implemented as a body-level tuck and extension.
- [ ] Root and hand world paths are curved (arcs), not linear zigzags.
- [ ] Secondary actions never compete with the primary in the same 0.3 s.
- [ ] Easing is chosen per key; there is no global easing preset.

## Sources and what was read

- Wikipedia, "Twelve basic principles of animation" (summary of Thomas and Johnston): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation. Fetched.
- The Credits / MPA, LEGO Movie interview (no squash and stretch on rigid bricks): https://www.motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/. Fetched.
- Roblox Animation Editor easing documentation: https://create.roblox.com/docs/animation/editor. Fetched.

## Evidence limits

This is an original audit. The numbers are starting values that need visual testing. *The Illusion of Life* itself was not read in this session; the Wikipedia summary was.

## Next exercise

Score one existing cutscene against all twelve rows (pass / partial / fail), with a timestamp for each failure. Use it as the baseline for the next revision so improvement can be shown row by row.

Related: [Track B index](INDEX.md) · [Overlap](11%20Overlap%20and%20successive%20breaking%20with%20rigid%20limbs.md) · [Channel budget](07%20The%20R6%20expressive%20channel%20budget.md) · [Self-review rubric](39%20Acting%20and%20motion%20self-review%20rubric.md) · [Animation quality workflow](../../Production%20Guides/Animation%20quality%20workflow.md)
