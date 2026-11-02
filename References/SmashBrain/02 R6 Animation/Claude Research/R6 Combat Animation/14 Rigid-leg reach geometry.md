---
title: Rigid-leg reach geometry for steps, lunges and kicks
tags: [research, animation, r6, footwork, geometry, kicks]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Rigid-leg reach geometry for steps, lunges and kicks

**Purpose:** give exact numbers linking R6 leg angles, stride length and root height, so Claude can author planted feet and kicks that obey the 2-stud rigid leg instead of guessing and sliding.

## Mechanism

An R6 leg is a rigid 2-stud lever hanging from a hip pivot at the torso's bottom edge (see [joint map](01%20R6%20joint%20map%20and%20rotation%20axes.md)). If it pitches by θ from vertical:

- the foot moves **horizontally by 2 sin θ**;
- the foot rises relative to the hip line by **2(1 − cos θ)**.

So when legs splay to step or lunge, the hips must come down or a foot leaves the floor. No knee can absorb the difference. Where a fixed stance and a moving root are incompatible, the R6 production directive calls for redesigning the root path or the support instead of stretching limbs.

## Tables (standard 2-stud leg)

**Single-leg pitch:**

| θ | Foot fwd/back (2 sin θ) | Foot rise (2(1−cos θ)) |
|---|---|---|
| 10° | 0.35 | 0.03 |
| 15° | 0.52 | 0.07 |
| 20° | 0.68 | 0.12 |
| 25° | 0.85 | 0.19 |
| 30° | 1.00 | 0.27 |
| 35° | 1.15 | 0.36 |
| 45° | 1.41 | 0.59 |
| 60° | 1.73 | 1.00 |
| 90° (horizontal kick) | 2.00 | 2.00 |

**Symmetric stance (front leg +θ, rear leg −θ):** stride = 4 sin θ, and the root must drop 2(1 − cos θ) to keep both feet down.

- A fighting stance with a 1.0-stud stride needs θ ≈ 14.5° and a 0.064 drop.
- A lunge with a 2.0-stud stride needs θ = 30° and a 0.27 drop.
- A deep lunge with a 2.8-stud stride needs θ ≈ 44.4° and a 0.57 drop.

**Kick height.** With the torso upright, a horizontal leg (θ = 90°) puts the foot at hip height: 2 studs above the floor in a standing R6. Hitting a standing R6 opponent's head (top at about 5 studs over the floor, counting torso 2 + head 1) needs the hip raised or the leg past horizontal:

- θ = 120° puts the foot about 3 studs above the hips. That requires a torso lean back of 25–40° to read as balanced (owner standard: torso leans back as counterweight).
- A spinning or jumping kick gains height from the root (jump) rather than from the hip angle.

**Crouch (owner standard):** drop the root by h and pitch the legs forward/back, not sideways. For a crouch depth h with one leg vertical and the other pitched, the pitched leg needs cos θ = 1 − h/2:

- h = 0.6 gives θ ≈ 45.6°;
- h = 1.0 gives θ = 60°.

The torso-leg overlap that results is intended (it reads as a bent knee). Hip roll stays ≤20°.

## Steps as authored events

A step is: lift (foot rises ≥0.05 studs to clear), travel, plant. At 60 fps:

- a quick combat step is lift 2 f, travel 4–6 f, plant 1 f, settle 3 f;
- foot clearance comes from extra pitch (about 3–5° beyond the geometric angle) or a 0.05-stud root rise.

In the [contact ledger](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md) a planted foot's bottom centre must stay fixed in world space within 0.02 studs. **Check the leading bottom edge too:** a leg pitched forward 20° puts its front-bottom corner 0.5 × sin 20° = 0.17 studs *lower* than the centre. Raise the root by about 0.08 or accept slight clipping into the floor.

## Failure checklist

- [ ] Stance stride without a matching root drop (one foot floats or sinks).
- [ ] Kick reaching head height with an upright torso (impossible; reads as a hip-joint-only leg raise).
- [ ] Crouch by leg roll (the splits; owner rule).
- [ ] A planted foot whose angle changes without the root compensating (foot centre slides).
- [ ] No clearance on steps (shuffling).

## Sources and what was read

- Geometry derived from the standard R6 leg and hip pivot ([note 01](01%20R6%20joint%20map%20and%20rotation%20axes.md)).
- Owner rules: [R6 crouches and kicks owner standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md).
- [Claude R6 animation production directive](../../R6%20Production/Prompts/Claude%20R6%20animation%20production%20directive.md) (vault) on incompatible fixed supports.

## Evidence limits and next exercise

These numbers assume the standard R6 leg length and hip pivot. Some SMASH heroes use scaled bodies (for example Battle Beast's sB 1.18), so multiply by the scale. **Exercise:** for one hero, compute the stance angle for a 1.2-stud stride. Key it, and measure both foot bottoms against the floor in Studio (gap under 0.03 studs).

Related: [Index](INDEX.md) · [Hip-shoulder separation](12%20Faking%20hip-shoulder%20separation.md) · [Weight shift](13%20Weight%20shift%20over%20the%20support%20foot.md) · [Dash-strike ledger](L6%20Pose%20ledger%20-%20dash-strike.md) · [Scale variants without stretching contact logic](../../Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md)
