---
title: Stepped keys and limited animation, for accents only
tags: [research, animation, r6, anime, limited-animation, timing]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Stepped keys and limited animation, for accents only

**Purpose:** decide when R6 combat should use held, un-interpolated poses (the Guilty Gear and Dragon Ball FighterZ anime look) and when that would violate the owner's demand for smooth motion.

## Mechanism

Arc System Works' GDC 2015 talk on Guilty Gear Xrd (Junya C. Motomura) is the main professional source. Its third-party summary says:

- the team tried full animation first and rejected it as looking too 3D;
- they adopted Japanese **limited animation**, where every displayed frame is a hand-placed pose without automatic in-betweens, like stop-motion;
- characters had about 500 bones, with scale keyed by hand and the mesh deformed per keyframe to break 3D perfection.

Search-surfaced reports on Dragon Ball FighterZ add (secondary):

- Edge magazine reported character models animated at **15 fps** inside a 60 fps game;
- a fan analysis noted that world movement and the camera run at the full rate while poses change in steps.

A Blender Nation commenter's summary of limited animation is useful: timing is chosen per character and per action, and an algorithm that drops frames automatically cannot reproduce it.

## Why this mostly does NOT transfer to SMASH gameplay

- Owner rule 2026-10-11: other fighters should move "very smoothly, without snappy/laggy animation".
- On Roblox, players already see network-induced stutter. Stepped poses at 12–15 fps look like lag, not style, especially at gameplay distance.
- ASW's look depends on per-frame deformation, 500-bone rigs, custom shading and a fixed 2.5D camera. R6 has five joints and a free 3D camera, so stepped R6 poses read as missing frames.

## Where stepped keys DO help R6

| Use | How | Length |
|---|---|---|
| A single pose "pop" into a contact or super pose | One Constant-eased key, so the previous pose jumps to the contact pose, then normal easing resumes | 1 transition |
| Cinematic super-move freeze-frames (G ultimates) | 2–4 held poses on twos (each held 2 frames at 60 fps, i.e. 30 fps poses) during a camera hold | 0.1–0.3 s |
| Impact accent on the victim | First-frame flinch held for the hitstop duration, a natural step | 3–9 f |
| Anime "tame" hold before release | The anticipation pose held with only a 1–2° breathing drift | 6–20 f, cinematic only |

Roblox's Animation Editor offers a **Constant** easing style. The editor page says Constant removes interpolation so the animation snaps between keyframes. That is the native stepped key. Moon Animator 2 also exposes a constant/snap style; a DevForum reply calls it the snappiest option.

**Mixing rates is legitimate.** A DevForum contributor notes that animating on 1s, 2s, 3s or 4s within a piece is a valid technique. Keep the *root path and camera at full rate* (the DBFZ principle) and step only the body poses inside the accent window.

## Failure checklist

- [ ] Stepped keys in locomotion, M1 strings or normal abilities (reads as lag; violates the 2026-10-11 rule).
- [ ] The root moving in steps (the whole character teleports).
- [ ] A step that reverses direction for one frame (a defect, not a style; see the directive's distinction between authored holds and accidental reversals).
- [ ] Stepped accent longer than about 0.3 s in gameplay-adjacent moments.
- [ ] Trails attached to stepped limbs (they draw jagged polylines).

## Sources and what was read

- [Videohighlight summary of the GDC 2015 Guilty Gear Xrd talk](https://videohighlight.com/v/yhGjCzxJV3E): a third-party timestamped summary, read in full. The [ASW announcement](https://www.arcsystemworks.com/guilty-gear-xrd-art-talk-at-game-developers-conference-2015/) has only the session description. The handout PDF host refused connection.
- [Kotaku on the New Frame Plus breakdown](https://kotaku.com/breaking-down-the-animation-of-guilty-gear-and-dragonba-1836849279): read; it gives a general limited-animation summary with no numbers.
- [Blender Nation post](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/): the article plus reader comments. The comments are opinions, not ASW methods.
- DBFZ 15 fps (Edge) and the stepped-animation fan claim: search snippets only.
- [Roblox Animation Editor](https://create.roblox.com/docs/animation/editor): read the Constant easing behaviour.
- [DevForum, how to get better at animating](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068): community leads on mixed rates and constant easing.

## Evidence limits and next exercise

The GDC talk video was not watched. **Exercise:** take one G ultimate's super pose. Make three versions of the final 0.3 s: fully interpolated, a single Constant pop into the pose, and 3 poses on twos. Review at normal speed in the actual cinematic camera, and only propose a change if the owner approves the look.

Related: [Index](INDEX.md) · [Easing and spacing](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md) · [Contact holds](07%20Contact%20holds%20and%20impact%20frames.md) · [Anime rhythm on a rigid R6 body](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Anime%20rhythm%20on%20a%20rigid%20R6%20body.md)
