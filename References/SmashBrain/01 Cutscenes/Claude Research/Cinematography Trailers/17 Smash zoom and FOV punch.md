---
title: "Smash zoom and FOV punch"
tags: [research, cinematography, zoom, fov, anime, claude-campaign, track-j]
date: 2026-10-25
---

# Smash zoom and FOV punch

**Purpose:** define the fast zoom (crash or smash zoom) and the FOV "punch", which are two of the most common anime and fighting-game emphasis tools, with numbers for Roblox.

## Mechanism (own words)

A **smash zoom** (crash zoom) is a very fast zoom in on a subject, often over a few frames, to slam attention onto a face, a weapon or a reveal. Its comedy sibling is the quick zoom on a reaction. Because it's a zoom (FOV change) rather than a camera move, the image flattens as it tightens, and that flattening is part of the graphic, "TV" feel. StudioBinder's zoom article describes a zoom as changing focal length to magnify without moving the camera.

An **FOV punch** is the reverse accent used in games. At the instant of impact the FOV *widens* briefly (+5 to +15°) and springs back, which makes the world seem to bulge outward from the hit. The sprint FOV widening suggested in Roblox's own FieldOfView docs ("increase FOV when sprinting to give the impression of a lack of control") is the sustained version.

Both work because peripheral expansion and contraction read as acceleration.

## Recipes (60 fps timeline, Roblox)

**Smash zoom in (reveal):**
- From FOV 50 to 18 over 4 to 6 frames, EasingStyle Exponential or Quint, direction Out.
- Hold 8 to 20 frames on the subject, then cut. Don't zoom back out slowly.
- Optional: a 2° to 4° roll kick at the end and a short whoosh sound.

**FOV punch (impact):**
- On contact, add +8° (finisher +14°) in 2 frames, then return with a spring or Back easing over 10 to 14 frames.
- Combine with trauma shake (note 16) at lower amplitude than if used alone.

**Zoom-through transition:** smash zoom into an object (an eye, a portal, a ring gem) until it fills the frame, cut on the fill, and smash zoom *out* of a matching object in the new place. This pairs with note 08.

Implementation note: an FOV punch should be an *additive* offset over the shot's authored FOV (`camera.FieldOfView = authoredFOV(t) + punch(t)`), clamped inside 2 to 118 (see the dolly zoom note on boundaries).

## Application to Smash Universe
- **Activation moment:** a smash zoom on the power source (Lantern ring, Panther's claws extending, Strange's Eye opening, Hulk's fist clench) is a fighting-game cliché because it works. Fighting-game supers use a close activation shot (note 22).
- **Finisher:** FOV punch plus hitstop plus a palette impact frame, all on the same contact, once.
- **Gameplay:** the same FOV punch at a quarter of the strength on heavy M1 enders makes cutscene and gameplay feel related.

## Failure checklist
- [ ] A slow zoom passing for a smash zoom (it just looks like a TV zoom).
- [ ] FOV punch set absolutely, overriding a dolly-zoom shot.
- [ ] A zoom that ends on an empty or blurred subject.
- [ ] Smash zoom, punch, roll and shake on every beat (overload).
- [ ] FOV not restored after handback, leaving gameplay at the wrong FOV.

## Sources (what was read)
- Roblox Camera.FieldOfView entry (sprint widening and binocular narrowing as suggested uses): https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- StudioBinder "What is a zoom shot": https://www.studiobinder.com/blog/what-is-a-zoom-shot-definition/ (secondary; title and definition read).
- Roblox EasingStyle enum (Exponential is the sharpest curve; Back overshoots): https://create.roblox.com/docs/reference/engine/enums/EasingStyle (official).

## Evidence limits
The frame counts and degree values are proposals.

## Next exercise
Add a +8° FOV punch to one heavy M1 ender in a test place and ask a playtester whether the hit feels heavier, with and without it.

Related: [FOV curves](52%20FOV%20curves%20punch%20breathe%20and%20ramp.md) · [Whip pans](10%20Whip%20pans%20and%20smash%20zooms%20as%20transitions.md) · [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [INDEX](INDEX.md)
