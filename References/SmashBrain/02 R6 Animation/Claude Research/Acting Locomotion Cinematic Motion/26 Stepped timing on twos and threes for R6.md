---
title: "Stepped timing on twos and threes for R6"
tags: [research, animation, anime, spider-verse, stepped, timing, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Stepped timing on twos and threes for R6

**Purpose:** decide when the Spider-Verse / LEGO / anime "on twos" look helps a SMASH cutscene, how to build it in Roblox, and where it is forbidden.

## Mechanism (own words)

- **Definitions** (iD Tech and others): at 24 fps, "on ones" means a new pose every frame (24/s), "on twos" every other frame (12/s), "on threes" 8/s. Anime commonly mixes rates, with lower-budget work using threes or slower.
- **Spider-Verse** (CG Spectrum interview): mostly on twos. Supervising animator Jeff Panko animated on ones, baked, then deleted every second key and stepped it, because poses authored directly on twos looked choppy. Hair and cloth simulations had to stay on ones or they jumped. Motion blur was removed, and the stepped echo was described as reading sharper. Publish checks flagged mixed stepped and spline keys.
- **Rates as character:** reported (secondary sources) that Miles was often on twos to feel less experienced or "sticky" next to Peter on ones. A VFX Voice quote cautions that "on twos" is not literal every-other-frame; shots shift between twos, ones and holds. In *Across the Spider-Verse*, Alan Hawkins put **Hobie's jacket on fours, his body sometimes on threes and his guitar slower**, to express an anarchic personality (Screen Global Production citing The Credits).
- **LEGO Movie:** twos and threes, no motion blur, to fake stop motion with rigid figures (The Credits interview).
- **Kanada style** (Animetudes): irregular modulation between ones, twos, threes and fours, with very wide or very narrow spacing. A hold can jump straight into a new pose with no in-between.

## R6 translation

**Building it.** The Roblox Animation Editor timeline is 30 fps. Stepped keys use **Constant** easing (no interpolation). At 30 fps:
- "Twos" = a new pose every 2 frames (15 poses/s).
- "Threes" = every 3 frames (10/s).
- "Ones" = normal interpolation.
Use Panko's method: author smoothly, then bake to keys every N frames and set them to Constant. Do not author directly in steps.

**What transfers to R6:**
1. **Accent stepping in cutscenes.** Use twos on a stylised action burst (an anime flurry, a power-up stance) and ones for travel and big arcs. Switch per *action*, not per frame at random.
2. **Rate as character contrast** (Miles vs Peter idea). An inexperienced or rattled hero on twos for one beat, the veteran on ones. Use it only where the contrast is the story point.
3. **Holds into poses with no in-between** (Kanada). An anticipation hold of 6–12 frames, then a 1–2 frame jump to the strike pose. This already fits the owner's 3–6 frame strike rule.
4. **No motion blur.** Roblox does not apply character motion blur anyway. Fast travel uses non-mesh trails (keep each to 1–2 frames per Beveridge's smear rule; see [sakuga](27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md)).

**What does not transfer or is risky:**
- **Gameplay locomotion and combat must stay smooth.** The owner wants fighters that "move very smoothly, without snappy/laggy animation" (2026-10-11), and BZ1 plays exactly. Never step gameplay animations.
- **The world runs at the client frame rate.** Props, VFX, physics and the camera interpolate every rendered frame. A stepped body against a smooth camera gives the Spider-Verse "comic" judder, but it can also read as **lag** to Roblox players. Test stepped shots with the camera **locked or moving slowly**. Avoid stepping during fast camera moves.
- **Secondary physical parts** (capes) must not step out of sync in a way that tears from the body. Like Spider-Verse sim cloth, keep them on ones or step them in sync with the body.
- **Mixed Constant and spline keys** must be deliberate and documented (Spider-Verse treated accidental mixing as an error).
- The owner has rejected "laggy" feel and twitches. **Any stepped shot needs an explicit owner-facing note** saying it is a deliberate style, and a smooth alternative ready to swap in.

## Failure checklist

- [ ] Stepping used only in cutscenes, never in gameplay.
- [ ] Authored smoothly, then baked to steps (not authored directly in steps).
- [ ] Step rate chosen per action with a stated reason.
- [ ] The camera is static or slow during stepped intervals.
- [ ] Capes and props are not tearing from the body.
- [ ] A smooth alternative exists, and the shot is flagged for owner review.

## Sources and what was read

- CG Spectrum, Spider-Verse look (Panko, Basantani, Beveridge): https://cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look. Fetched.
- Screen Global Production, Hobie mixed frame rates (Hawkins via The Credits): https://screenglobalproduction.com/news/2023/06/16/how-spider-man-into-the-spider-verse-animators-made-hobie-stand-out. Fetched.
- VFX Voice on Spider-Verse (twos not literal; shots shift): https://vfxvoice.com/?p=5908138. Search snippet.
- Marila Jane Substack on Miles twos vs Peter ones (fan analysis): https://marilajane.substack.com/p/into-the-spider-verse-animation-techniques. Search snippet; labelled secondary.
- iD Tech, ones/twos/threes: https://www.idtech.com/blog/what-does-animating-on-ones-twos-and-threes-mean. Search summary.
- The Credits / MPA, LEGO Movie: https://www.motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/. Fetched.
- Animetudes, "The Kanada style in context": https://animetudes.com/2021/03/06/the-kanada-style-in-context/. Fetched.
- Roblox Animation Editor (30 fps timeline, Constant easing): https://create.roblox.com/docs/animation/editor. Fetched.

## Evidence limits

No Spider-Verse or anime footage was watched in this session. Per-character frame-rate claims for Miles and Peter are fan analysis that partly conflicts with other reports. The judder-as-lag risk is a hypothesis to test with real players or with the owner.

## Next exercise

Make two versions of a 3-second power-up shot, one smooth and one baked to twos with a static camera. Present both to the owner as an A/B with the style note, and record the choice in Owner preferences.

Related: [Track B index](INDEX.md) · [Sakuga translated](27%20Sakuga%20holds%20impact%20frames%20and%20smears%20translated.md) · [Block stepped then spline](17%20Block%20stepped%20then%20spline%20without%20losing%20poses.md) · [Anime accents without R6 twitching](../../Directed%20Production/Eclipse%20and%20Animation/06%20Anime%20accents%20without%20R6%20twitching.md)
