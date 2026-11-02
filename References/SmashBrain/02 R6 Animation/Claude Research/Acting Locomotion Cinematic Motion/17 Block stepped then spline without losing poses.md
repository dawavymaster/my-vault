---
title: "Block stepped then spline without losing poses"
tags: [research, animation, blocking, workflow, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Block stepped then spline without losing poses

**Purpose:** Claude tends to author final-looking interpolated keys in one pass, so timing problems hide inside smooth curves. Pros block in **stepped** (held) keys first, judge the poses and timing as a slideshow, and only then convert to splines. This note gives the procedure and the specific traps when converting.

## Mechanism (own words)

- **Pose-to-pose** (Thomas and Johnston): key poses first, then in-betweens. Computer animation keeps pose-to-pose for composition, but software in-betweens still need oversight (Wikipedia summary).
- The University of Washington posing assignment keys **stepped tangents** every 10 frames while posing. The pose is judged alone, without interpolation.
- Spider-Verse supervising animator Jeff Panko (CG Spectrum) found that poses authored directly on twos looked choppy. So he **animated on ones, baked, then deleted every second key and stepped the result.** This is a reverse workflow: author smooth, then decimate to stepped with control.
- Spider-Verse publish checks flagged shots mixing stepped and spline keys. Mixed interpolation was treated as an error unless deliberate.

## R6 procedure

**Phase A: stepped blocking.** In Roblox terms this means Constant easing; in Eclipse, use its equivalent stepped/constant interpolation (verify in the installed build).
1. Key only **storytelling poses**: start, anticipation, contact/extreme, recoil, settle. That is about 1 key per 0.3–0.6 s on average.
2. Set every key to Constant. Play back at normal speed. The animation should *read as a slideshow*, the way an animatic does.
3. Adjust timing by moving whole keys. Most timing decisions happen here, because every frame shift is visible.
4. Add **breakdowns** (still stepped): the in-between pose that defines *how* you get from A to B. Examples: the arc's highest point, the leading part ahead, or the overlap. At least 1 breakdown per move longer than 6 frames.

**Phase B: convert to spline.**
5. Switch to Cubic easing (In/Out chosen per key; see the table below).
6. **Expect three regressions and fix them:**
   - *Floatiness:* splines ease out of every key, so held poses become drifting mush. Fix: add a **hold key** (a copy of the pose 3–8 frames later) to hold strong poses, then turn it into a moving hold (see [moving holds](10%20Moving%20holds%20without%20twitch.md)).
   - *Foot slide:* interpolating root and hips separately breaks contact between keys. Fix: re-solve the contact frames, keying each planted frame if necessary (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)).
   - *Path errors:* rotations interpolating the "short way" flip through the body, or root paths go straight. Fix: add a mid key on the arc.
7. Review at normal speed, then examine the failure intervals frame by frame.

**Easing choice per key (Roblox names):**

| Arriving at | Easing |
|---|---|
| A held or settle pose | Cubic Out (decelerate into it) |
| An impact/contact | Linear or Cubic In (arrive fast, no deceleration) |
| Leaving an anticipation | Cubic In (explode out); for very snappy moves, a 1–2 frame transition |
| A mechanical action | Linear |
| A deliberate snap | Constant (stays stepped) |
| Never on holds | Elastic, Bounce |

**Deliberate stepping in final** (anime accents): if a held graphic pose should pop, keep *that* key Constant on purpose and record it in the shot notes, so a reviewer does not "fix" it (see [stepped timing](26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md)).

## Failure checklist

- [ ] Did the stepped pass read as a story before splining?
- [ ] After splining, are strong poses still held (hold keys present)?
- [ ] Do impacts arrive without deceleration?
- [ ] Is there no unintended mix of Constant and spline keys? Intended ones are documented.
- [ ] Foot drift re-measured after conversion?
- [ ] Rotation flips checked (any joint passing through the body)?

## Sources and what was read

- CG Spectrum, Spider-Verse look article (Panko's ones-bake-then-step workflow; mixed-key publish checks): https://cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look. Fetched.
- UW CSE 458 posing project (stepped tangents every 10 frames): https://courses.cs.washington.edu/courses/cse458/20au/content/projects/project6_animation_a/index.html. Fetched.
- Wikipedia twelve principles (pose-to-pose in computer animation): https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation. Fetched.
- Roblox Animation Editor easing (Constant = snap, no interpolation): https://create.roblox.com/docs/animation/editor. Fetched.

## Evidence limits

The procedure is standard animation practice adapted to R6. Eclipse's interpolation menu and its export behaviour for Constant keys were not verified in this track. The vault's Eclipse bridge notes say exact interchange remains unverified.

## Next exercise

For one 6-second fight shot, save three exports: stepped blocking, raw spline conversion, and fixed spline. Compare all three at normal speed and list each regression found in the raw conversion.

Related: [Track B index](INDEX.md) · [AAA pipelines adapted](14%20AAA%20cinematic%20pipelines%20adapted%20for%20Claude.md) · [Eclipse-only production with deliberate blocking](../../Directed%20Production/Eclipse%20and%20Animation/01%20Eclipse-only%20production%20with%20deliberate%20blocking.md) · [Blend windows that preserve contact poses](../../Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md)
