---
title: "Landing the super back on the fight line"
tags: [research, cinematography, handback, composition, super-move, claude-campaign, track-j]
date: 2026-10-25
---

# Landing the super back on the fight line

**Purpose:** design the *last shot* of a SMASH ultimate so players come out oriented and ready to play. This is the composition side of handback. The scripting side is note 55.

## Mechanism (own words)

All three measured AAA supers end the same way: a gate (white frame, beam ejection or swoosh), then a **wide on the fight line** with both fighters in new, clean positions, held briefly before control resumes.
- Injustice Flash: white frame at about 61.6 s, then the fight line with the opponent on the ground at about 61.9 s.
- Injustice Fate: the beam ejects Superman back to the fight line (about 68.9 s), with a fight-line wide at 69.3 to 69.6 s.
- Tekken Steve: a swoosh arc (108.1 s), then the fight-line wide with the victim landing and lighting restored (108.4 s).

The final shot does four jobs:
1. **Re-establish the arena** after remote or abstract spaces.
2. **Show the result**: the victim down or launched, damage implied.
3. **Re-orient to the player's control frame**: the camera is near where gameplay will resume.
4. **Release attention**: a calmer, wider, steadier frame after the frenzy.

## SMASH design for the last 2 seconds
- **Shot:** WS to FS at FOV 60 to 70, behind and over the hero's shoulder, matching `CityShoulderCamera`'s yaw and pitch (pitch starts at about −8°) and distance (6.5 to 11.5 studs).
- **Axis:** the victim on the same screen side as at activation (note 03).
- **Content:** the victim's landing (the receiver completes the strike), the hero's settle pose (recovery prepares the next intention, Studio Mastery 72), and the debris clearing fast (owner).
- **Hold:** 0.6 to 1.0 s steady, with no shake. Then blend into gameplay (note 55). Letterbox bars retract during the hold (note 57).
- **Honesty:** the double positions must equal the real post-ultimate positions the server will report, or the handback blend will pop.

## A "blend shot" option
If the remote spectacle ends far from the arena, use a **return gate** (element-coloured flash, portal, beam) and cut directly to the gameplay-matched composition. Don't fly the camera back across the map, which wastes time and shows unbuilt areas.

## Failure checklist
- [ ] The last shot is a close-up or remote set, so the player is thrown back into control disoriented.
- [ ] Victim positioned differently from the real server state (pop at handback).
- [ ] Camera yaw 180° from the gameplay camera, so the controls feel inverted for a second.
- [ ] Shake or VFX still running in the final hold.
- [ ] No settle pose, so the hero snaps to idle.

## Sources (what was read)
- Measured notes 23, 24 and 25 (vault official media).
- [Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md) (shoulder camera pitch and zoom range).
- Studio Mastery notes 71 (receiver) and 72 (recovery bridges).

## Evidence limits
The handback composition is proposed and hasn't been tested on SMASH's live camera script.

## Next exercise
Capture the last 2 s of three current SMASH ultimates plus the first 2 s of gameplay after each. Score orientation: can a viewer point to the victim within 0.5 s?

Related: [Handing the camera back](55%20Handing%20the%20camera%20back%20to%20gameplay.md) · [Recovery should prepare the next intention](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/72%20Recovery%20should%20prepare%20the%20next%20intention%20instead%20of%20snapping%20to%20idle.md) · [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [INDEX](INDEX.md)
