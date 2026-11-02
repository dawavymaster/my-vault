---
title: Prop scale on a blocky R6 body
tags: [research, claude-campaign, track-o, modeling, proportion, r6, weapons]
date: 2026-10-25
---
# Prop scale on a blocky R6 body

## Purpose
Size held props and costume gear against the R6 body rather than real-world measurements, so weapons read clearly from the gameplay camera without looking toy-like or absurd.

## Mechanism
Stylised games enlarge what the player must read. Valorant's team enlarged hands so weapons read clearly. Fortnite's characters are commonly described as having exaggerated features (a hobbyist source; Epic's own talk was not readable). Valve keeps Dota items readable from a high, far camera and prioritises that view over the close-up loadout view.

R6 makes this more extreme: the arm is a 1 x 2 x 1 stud box with no hand. A hammer modelled at "real" proportion relative to a 5-stud hero is small and disappears into the arm. Props must be scaled so their identifying part is clearly separate from the limb silhouette.

Useful ratios to start from (original guidelines, to be confirmed against references and in-game captures):
| Prop | Overall length vs hero height (5 studs) | Notes |
|---|---|---|
| One-handed hammer (Mjolnir) | 0.35 to 0.45 (about 1.8 to 2.2 studs) | Head about 1.0 to 1.3 studs long, 0.6 to 0.8 tall; handle grip about 0.35 thick so it reads thicker than a line |
| Round shield (Cap) | Diameter 0.45 to 0.55 (about 2.3 to 2.7 studs) | Covers the torso when blocking; check it doesn't hide the face in idle |
| Heater shield | Height about 0.5 (2.5 studs), width about 1.7 to 1.9 studs | Mounted on the forearm |
| Sword or katana | 0.6 to 0.8 (3 to 4 studs) | Blade width at least 0.2 stud so it survives distance |
| Batarang | 0.15 to 0.25 (0.8 to 1.2 studs wide) | Thrown: oversize slightly for readability |
| Ring (GL) | Band about 0.3 to 0.4 stud across | Must be seen on a 1-stud-wide arm end |
| Belt | 0.25 to 0.35 stud tall ring around the 2 x 1 torso | Track E guideline |

Reference the Roblox classic accessory boxes as outer limits for worn pieces: a back item no larger than 10 x 7 x 4.5 studs, shoulder items within 3 x 3 x 3 ([Rigid accessory specs for skin pieces](08%20Rigid%20accessory%20specs%20for%20skin%20pieces.md)).

## Application to Smash Universe
- Always size in a scene with the R6 proxy posed in idle and in the hero's main attack pose.
- Check three cameras: gameplay (about 15 studs), shop preview (close, front), and cutscene close-up. The gameplay camera wins conflicts, as in Valve's approach.
- Match existing shipped props first. The current MjolnirHeld133 and VibraniumShield116Held define what players already know; a new skin variant should be within about 10% of their size unless the owner asks otherwise.
- Thrown props need clearance from walls in tight arenas; oversized shields clip.

## Failure checklist
- [ ] Prop sized by real-world measurements.
- [ ] Handle thinner than about 0.2 stud, so it vanishes at range.
- [ ] Shield hides the face in idle.
- [ ] A skin's weapon noticeably smaller or larger than the base weapon without a request.
- [ ] Sized only in the close shop view.

## Sources
- [secondary] Inverse, Valorant interview, https://inverse.com/gaming/valorant-art-style-interview-moby-francke. Read via fetch: enlarged hands for weapon clarity.
- [official] Valve, Dota 2 Character Art Guide (game and loadout readability), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full.
- [official] Roblox, Rigid accessory specifications (classic bounds), https://create.roblox.com/docs/avatar/rigid-accessories/specifications. Read.
- [vault] E 18 What earns a 3D piece (belt sizes). Read.

## Evidence limits
All ratios are starting points derived from R6 dimensions, not measured from shipped SMASH props. The existing base props were not measured in Studio for this note.

## Next exercise
Measure MjolnirHeld133 and VibraniumShield116Held in a read-only Studio pass and replace the ranges above with actual values.

Related: [Track O index](INDEX.md) · [Units scale and stud anchors](15%20Units%20scale%20and%20stud%20anchors.md) · [Proportion ratio checks](60%20Proportion%20ratio%20checks.md) · [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md)
