---
title: Spatial composition over shot composition
tags: [maps, composition, review, art-direction, research, track-n]
date: 2026-10-25
---
# Spatial composition over shot composition

## Purpose
Correct a common reviewing mistake: judging a map from a few beauty screenshots. A good-looking shot doesn't mean the space reads well in play, and Claude's own visual reviews are especially prone to this.

## Mechanism (own words)
The Level Design Book separates two kinds of composition:
- **Spatial composition:** the 3D arrangement of masses, read from many angles.
- **Shot composition:** the 2D frame from one camera position.

It argues spatial composition matters far more in interactive spaces:
- **Screenshots are photography.** The person taking them chose the angle, so the composition was made by the photographer rather than found in the level.
- **Leading lines are unreliable.** Every corridor converges in perspective, and drawing lines on a framed screenshot proves nothing about where players will actually look.
- **Players navigate actively.** They use pattern recognition, prior knowledge and their goals.
- **Sightlines and vistas are the useful version.** A **vista** is a deep view that previews the next area, and an **approach** is a path with a vista. Both are situational tools; they can't control behaviour.

The Smash Ultimate CEDEC notes back this up. Stages had to look natural from multiple camera angles because the camera moves, and detail was concentrated near the fighting area.

## Application to Smash Universe
Several past SMASH map rejections came from approving screenshots that hid problems: clutter, void edges, colour noise. The track F [pre-ship visual checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md) exists partly for this.

**Review rules (proposal):**
1. **Gameplay-camera views first.** Every map review includes at least 8 screenshots from the real over-the-shoulder camera at fighter height (zoom 8 to 11.5): one from each spawn and one from the centre of each pocket facing each exit.
2. **Then high views:** roof views and a top-down plan to check spatial hierarchy (pockets, routes, landmarks).
3. **Only then beauty shots**, for marketing or the owner's enjoyment, labelled as such and never counted as acceptance evidence.
4. **Motion check:** a 20 to 30 s walk or fight capture through each pocket. A still can't show camera pop-in, flicker, or how clutter reads in motion. This matches the project rule that stills alone can't establish fluidity.
5. **Vista placement:** when a spawn exit opens onto a pocket, frame it as a vista: a 2 to 3 s walk with the pocket and its landmark visible before you arrive.
6. **No leading-line arguments.** Arguments in a review should cite sightlines, routes, contrast and playtest behaviour, not arrows drawn on screenshots.

## Failure checklist
- [ ] Acceptance based on hand-framed beauty shots.
- [ ] No views from spawn positions.
- [ ] No top-down plan in the review.
- [ ] No motion capture of a fight in the map.
- [ ] Claims like "the lines guide the eye to X" without playtest evidence.

## Sources (what was read)
- The Level Design Book, [Composition](https://book.leveldesignbook.com/process/blockout/massing/composition): read in full (spatial vs shot composition, sightlines, vistas, the leading-line critique).
- Source Gaming, [Melee stage design](https://sourcegaming.info/2017/07/22/melee_stage_design/): stages must look natural from multiple angles. Translated quotes, a lead.
- Nintendo Everything, [CEDEC 2019 Ultimate art report](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/).
- Vault: [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md).

## Evidence limits
- The book's critique is an opinionated editorial stance. The project still values reference composition for cutscenes (track J), where the camera is authored.

## Next exercise
Re-review one existing map using only the 8 gameplay-camera views plus a top-down plan. Compare the findings with the previous screenshot-based review.

Related: [15 Landmarks callouts and orientation](15%20Landmarks%20callouts%20and%20orientation.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [World acceptance routes before a detailed art sign-off](../../../14%20Studio%20Production/Knowledge/Development/World%20design/World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md) · [INDEX](INDEX.md)
