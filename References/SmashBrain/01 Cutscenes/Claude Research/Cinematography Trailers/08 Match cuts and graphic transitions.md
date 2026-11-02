---
title: "Match cuts and graphic transitions"
tags: [research, cinematography, editing, match-cut, transition, claude-campaign, track-j]
date: 2026-10-25
---

# Match cuts and graphic transitions

**Purpose:** move a SMASH cutscene between places, scales or times (arena to space, Earth to quantum realm, ring to battery) with a cut that feels designed rather than a fade to black.

## Mechanism (own words)

A match cut links two shots through something they share:
- **Graphic match:** the same shape, colour or composition sits in the same screen position in both shots, such as a round eye cut to a round planet, or a flame cut to a sunrise. StudioBinder's examples include a bone cut to a satellite, a drain dissolving to an eye, and a flame cut to a sunrise.
- **Match on action:** a movement starts in shot A and finishes in shot B. Spinning, throwing and falling all work. The bone-to-satellite cut is both a graphic match and an action match, because it lands mid-rotation.
- **Sound bridge:** audio from the next scene begins early, or audio from the last one carries over, and the sound "pulls" the picture across.

The craft is **screen position and size continuity**. The matched element must keep the same place and scale on screen across the cut, or the match is lost. Speed should continue too.

## Application to Smash Universe

This matters directly to the owner's notes. Flash v254 required the Earth zoom on Flash's trail to transition "perfectly" into Flash running. Ant-Man needed a "smooth transition into the quantum realm". Both are match-cut problems.

Recipe (runtime):
1. Pick the anchor: a glowing ring, a fist, an eye, a planet, or a streak of colour.
2. Shot A ends with the anchor at screen point P, size S, moving with velocity v. Log P with `Camera:WorldToViewportPoint()` on the last frame.
3. Shot B starts with its anchor placed so the same call returns P (solve the camera CFrame backwards from the desired screen point), at a matching size and continuing velocity.
4. Optionally hide the seam with a 1 to 2 frame flash or impact frame in the anchor's colour. Don't use a long white-out (owner: no blinding white).
5. Bridge the audio. The next scene's ambience or whoosh starts 4 to 8 frames before the picture cut.

Useful SMASH match pairs:
- Green Lantern ring ECU → Oa or battery glow (colour and shape match).
- Doctor Strange's Eye of Agamotto iris → a clock-face time-freeze circle seen from overhead.
- Hulk's fist raised against the sky → the meteor silhouette at the same screen point.
- Black Panther's claw slash streak → three claw scars appearing on the ground in the overhead shot.

## Failure checklist
- [ ] The anchor jumps position or size across the cut.
- [ ] Motion stops at the cut, so it reads as a slideshow.
- [ ] The transition is covered by a long full-screen white flash (owner-rejected look).
- [ ] The match is "clever" but the geography after it is unexplained, so add an establishing beat.
- [ ] Graphic matches appear in every shot and become a gimmick.

## Sources (what was read)
- StudioBinder "Match cuts: creative transitions" (graphic match, match on action, sound bridge; *Citizen Kane*, *Psycho*, *Lawrence of Arabia*, *2001* examples): https://www.studiobinder.com/blog/match-cuts-creative-transitions-examples/ (secondary).
- Roblox Camera `WorldToViewportPoint` method (listed in the Camera reference): https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- Owner preferences lines on Flash v254 and Ant-Man (vault).

## Evidence limits
The back-solve camera recipe is proposed, not implemented.

## Next exercise
Prototype "ring ECU → planet" in a test place. Log the anchor's viewport position on both sides of the cut and require it to be within 2% of screen width.

Related: [Keep animation in charge of a graphic transition](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/42%20Keep%20animation%20in%20charge%20of%20a%20graphic%20transition.md) · [Whip pans and smash zooms](10%20Whip%20pans%20and%20smash%20zooms%20as%20transitions.md) · [Flash frames and whiteouts](21%20Flash%20frames%20and%20whiteouts%20on%20a%20budget.md) · [INDEX](INDEX.md)
