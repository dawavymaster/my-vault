---
title: "Whip pans and smash zooms as transitions"
tags: [research, cinematography, whip-pan, transition, claude-campaign, track-j]
date: 2026-10-25
---

# Whip pans and smash zooms as transitions

**Purpose:** use very fast camera rotations as energetic transitions, such as hero to victim, place to place, or a "ballistic" impact, the way anime and action directors do.

## Mechanism (own words)

A **whip pan** (swish pan) rotates the camera so fast that the image smears. StudioBinder lists three jobs:
1. **Ballistic.** The camera follows something thrown off-screen and lands on the impact, with the prop already embedded. The pan must go in the same direction the object travelled.
2. **Back-and-forth.** Whip to what a character sees, then whip back for the reaction (their La La Land and Whiplash examples).
3. **Energy.** A general momentum boost between beats.

You can hide a cut inside the blur: whip away from shot A, cut during the smear, and land in shot B. You can also split one whip into A-to-midpoint plus midpoint-to-B. That hidden cut is the most useful version for SMASH, because it allows a jump to a completely different set.

Roblox has no built-in motion blur, so the smear must be faked:
- rotate 60° to 120° over 3 to 6 frames (around 600 to 1500°/s);
- add a BlurEffect pulse (Size 0 → 12 to 20 → 0 across the whip) and/or speed-line beams or particles locked to the camera;
- a brief directional streak flipbook on a camera-attached part is the anime approach.

## Application to Smash Universe
- **Ballistic whip:** Black Panther's dagger or claw throw. The camera whips with the projectile and lands on the victim already recoiling.
- **Location change:** Doctor Strange opens a portal. Whip right into the swirl, hide the cut, and land in the Mirror Dimension set (CineSet remote set) with the whip continuing to decelerate.
- Always **ease out** of the landing (overshoot by 2° to 4° and settle in 6 to 10 frames). That settle is what sells camera weight.
- Keep whips under 2 per cutscene. Owner feedback about things being too fast to grasp suggests landing each whip on a clear held composition of at least 0.6 s.

Smash zooms (FOV punches) are the zoom-axis sibling of the whip; see note 17.

## Failure checklist
- [ ] A whip with no blur or streaks, so it reads as a snap cut with stutter.
- [ ] The whip direction contradicts the projectile's direction.
- [ ] The landing has no settle (a dead stop).
- [ ] Hidden-cut sets lit differently, so the colour jump gives the seam away.
- [ ] Blur left on after the whip (a cleanup bug).

## Sources (what was read)
- StudioBinder "Whip pan / swish pan" (definition, ballistic, back-and-forth and energy uses; one or two whips for a hidden cut): https://www.studiobinder.com/blog/swish-pan-whip-pan-definition-film/ (secondary).
- Roblox post-processing (BlurEffect) is referenced by the free-camera doc's post-processing list: https://create.roblox.com/docs/workspace/camera/free-camera (official).

## Evidence limits
Rotation speeds and blur sizes are proposals and have not been tested on Roblox hardware.

## Next exercise
Prototype a hidden-cut whip between two remote sets. Record whether viewers notice the cut, and tune blur size until they don't.

Related: [Match cuts](08%20Match%20cuts%20and%20graphic%20transitions.md) · [Smash zoom and FOV punch](17%20Smash%20zoom%20and%20FOV%20punch.md) · [Local post-processing without leaking into gameplay](../../Development%20Studies/Cinematography/Local%20post-processing%20without%20leaking%20into%20gameplay.md) · [INDEX](INDEX.md)
