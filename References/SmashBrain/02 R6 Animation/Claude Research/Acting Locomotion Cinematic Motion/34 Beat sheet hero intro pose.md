---
title: "Beat sheet: hero intro pose"
tags: [research, animation, beat-sheet, cutscene, intro, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Beat sheet: hero intro pose

**Purpose:** a worked, second-by-second R6 plan for the opening identity beat of a hero cutscene. It shows how the acting notes in this track turn into keys. It is a **template to adapt** after inspecting the specific hero's reference footage, not a finished animation.

## Pose notation used in all four beat sheets

- **Root**: HRP world offset from the start mark in studs: x = right, y = up, z = forward toward the camera side of the stage. Facing yaw in degrees.
- **Torso** (RootJoint): pitch + = lean forward; yaw + = turn to the hero's left; roll + = left shoulder down.
- **Head** (Neck): yaw + = look left; pitch + = look down.
- **Arm** (shoulder): pitch 0 = hanging, 90 = forward horizontal, 180 = straight up, −40 = swung back; abd = out to the side.
- **Leg** (hip): pitch + = forward, − = back; feet planted unless marked *air*.
- Times in seconds; frames at 30 fps in brackets. Every planted frame is compensated (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)).

## Scenario A: protector lands and rises (5.0 s)

**Objective:** declare "I am here to protect" to the opponent. **Obstacle:** the opponent is watching and unimpressed (seen in shot 2). **Gesture:** lifting/opening (see [psychological gesture](04%20Psychological%20gesture%20and%20character%20rhythm.md)).

| Time | Root | Torso | Head | Arms (L / R) | Legs (L / R) | Camera / note |
|---|---|---|---|---|---|---|
| 0.00 [0] | y = +25 (air), dive pose, facing 0 | pitch 100 (head-first) | pitch −20 (looking ahead) | R fist forward 175 / L 10 at side | together, pitch −5 | Wide low angle, sky. Shot 1 |
| 0.40 [12] | y = +6 (air), body righting | pitch 100 → 20 (flip to feet-first) | level | arms flare out, abd 60 (brake) | swing forward to pitch +10 | Accelerating down; no ease-in at contact |
| 0.60 [18] | y = 0, **contact**. The root keeps dropping | pitch 35 | pitch +15 | R fist down to the ground (pitch 60, abd 10) / L back −30, abd 40 | L pitch +55 (tucked, owner rule) / R pitch −35 (kneeling line) | Non-mesh dust ring and ground crack flipbook on contact +1 frame |
| 0.70 [21] | y = −1.05 (superhero landing, deepest) | pitch 40 | pitch +20 | R fist on the ground / L out back | tuck holds | Hit-stop: 3 frames frozen, ring expanding |
| 0.70–1.60 [21–48] | Hold: drift y −1.05 → −1.00 | pitch 40 → 37 | pitch +20 → +12 (head slowly lifts) | — | — | Moving hold. The camera pushes in slowly |
| 1.60 [48] | — | — | **Head snaps up** to level (pitch 0) in 4 frames | — | — | *Decision beat*: he sees the opponent |
| 1.75–2.60 [53–78] | Rise: y −1.0 → 0 (ease out) | pitch 37 → −4 (chest up) | level, locked on the opponent | R arm lifts off the ground and swings to 10; L swings to 10 | L foot steps beside R as they straighten (step authored on frames 60–70) | Overlap: torso leads, head holds, arms lag 3 frames |
| 2.60 [78] | y = +0.03 overshoot then 0 | −4 | level | — | stance width 1.4 | Settle 6 frames |
| 2.80 [84] | — | — | — | Cut to shot 2 (opponent unimpressed, 1.2 s) | — | Cut on the settle end, not mid-rise |
| 4.00 [120] | Back on the hero, medium-full, low 3/4 | — | yaw +10 (slight cock toward the opponent) | **Signature open pose**: both arms abd 35–40, pitch 10 / 20 (offset, no twinning) | weight 60% on R (root x +0.15) | Hold to 5.0 s with breath (torso 2°, 1.6 s period) and a slow push-in |

**Character fit:** the impact landing above suits an Iron Man-type ("takes off slow, lands fast") or a brute. For a Superman-type, Favreau's reported "lands slow" contrast applies. Replace 0.40–0.70 s with a 20–25-frame deceleration to a hover about 0.5 studs up. Then make a soft touchdown (root dip 0.1, no crater), skip the hit-stop, and run the rise from a standing crouch. The signature pose and the decision beat stay the same.

## Scenario B variant: predator walk-in (4.0 s, summary)

- 0.0–2.4: walk out of shadow at a sneaky gait (see [walk personality](19%20Walk%20and%20run%20personality%20on%20the%20BZ1%20base.md)). Torso +10, head down 10, travel 2.3 studs/s, matched stride (±20°, T = 1.2 s).
- 2.4: stop on the right foot (see [starts and stops](21%20Starts%20stops%20and%20pivots%20in%20cutscene%20locomotion.md)). The torso overshoots +4 and settles.
- 2.8: the head lifts slowly to level over 10 frames (status: high, unhurried).
- 3.2–4.0: closing gesture: arms come in close to the torso (pitch 20, abd 5), with a near-frozen hold (drift ≤0.5°). The camera holds still, because stillness *is* the threat.

## Acceptance checks

- [ ] Landing contact has no deceleration; hit-stop 2–4 frames; dust starts at contact +1.
- [ ] Superhero landing obeys the owner tuck rule (hip roll ≤20°, root drop matches leg pitch).
- [ ] The decision beat (head snap) precedes the rise.
- [ ] No twinning in the signature pose.
- [ ] Feet planted from 0.6 s on except the authored step (drift <0.02 studs/frame).
- [ ] Exported take reviewed at normal speed, then at 0.25× around 0.4–0.8 s and 1.6–2.6 s.

## Sources and what was read

This beat sheet is an original synthesis of this track's notes. Primary inputs: Favreau's "Superman takes off fast, lands slow" reported in Game Anim's ILM notes (https://www.gameanim.com/2008/12/31/ilm-on-building-iron-man/, fetched); the owner crouch/kick standard (vault); Thomas and Johnston principles (https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation, fetched).

## Evidence limits

This has not been animated or tested. All numbers are proposals. Before use, inspect the specific hero's reference footage and the owner's dated rules, and author it in Eclipse with exported-take review.

## Next exercise

Implement Scenario A in a scratch place on a plain R6 rig (not the live game). Export it, record foot drift and the root height curve, and note which proposed numbers needed changing.

Related: [Track B index](INDEX.md) · [Taunt and victory](35%20Beat%20sheet%20taunt%20and%20victory.md) · [Flight and hover](23%20Flight%20and%20hover%20poses%20for%20flying%20heroes.md) · [Authored entrances turn captured motion into character](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/46%20Authored%20entrances%20turn%20captured%20motion%20into%20character.md)
