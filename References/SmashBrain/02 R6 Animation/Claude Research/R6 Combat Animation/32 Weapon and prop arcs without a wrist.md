---
title: Weapon and prop arcs without a wrist
tags: [research, animation, r6, weapons, props, arcs]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Weapon and prop arcs without a wrist

**Purpose:** animate swords, maces, axes and other held props on R6, where the hand has no wrist, so blade arcs read cleanly and the weapon never points the wrong way mid-swing.

## Mechanism

A real swordsman's wrist re-angles the blade through the swing, leading with the edge. R6 has no wrist. The prop is attached to the arm by its own grip joint, so the prop's orientation equals the arm's orientation times a grip offset. SMASH's Battle Beast notes show the project's pattern: `MaceGrip135F` is a Motor6D on the arm, with a C0 at the fist end and a C1 aiming the shaft along −Z. A **constant weapon rotation** W = (−140, 0, 0) is used while the mace is held, and the mace angle = arm X + W X.

If the grip joint is itself animatable, it acts as the missing wrist: one extra control per prop. If it is constant, the whole blade arc comes from shoulder plus torso. That limits edge alignment, and the blade may lead with its flat.

The vault's 2026-10-17 research notes that a block-rig sword showcase teaches how a whole arm and torso present a blade arc. The Tactical Combat pack slashes in Animations 323 are the project's licensed examples (in-game use only).

## R6 translation

**Arc plane first.** Decide the swing plane (horizontal, diagonal or vertical). Keep the blade's *edge* in that plane by setting the grip rotation so the blade lies along the arc tangent at contact. With a constant grip, choose the constant that is correct at **contact**; it is acceptable for it to be slightly off during the wind-up.

**Swing recipes (one-handed, right arm):**

| Swing | Shoulder path (pitch / out) | Torso yaw | Grip (if animatable) | Contact frame target |
|---|---|---|---|---|
| Horizontal slash, right → left | pitch 90 held; out 80 → −20 | +45 → −50 | Blade yaw keeps the edge forward; a 10–20° "wrist" lead before contact | Blade perpendicular to the target line |
| Diagonal downward (right high → left low) | pitch 160 → 40; out 40 → −10 | +30 → −35 | Blade pitch leads the arm by 10° | Blade 30–45° from vertical |
| Overhead chop | pitch 170 → 50 | 0 | Blade aligned with the arm (constant) | The torso pitches forward 15–25 |
| Thrust | pitch 70 → 90; root fwd 0.3–0.5 | +15 → −20 | Blade along the arm | Straight line from shoulder to tip |

**Tip speed:** a 2.5-stud blade beyond a 1.5-stud arm puts the tip about 4 studs from the shoulder pivot. A 90° swing over 3 frames moves the tip about 2 studs per frame. Use a Trail between two attachments on the blade (base and tip) for the arc ([smears](08%20Smears%20with%20non-mesh%20carriers.md)). With a long lever, **keys ≤60° apart** keep the tip's Trail arc smooth ([spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)).

**Weight of the prop:** heavy weapons (mace, axe, hammer) need:

- a longer anticipation (1.3–1.6× a fist; see [weight classes](33%20Character%20weight%20classes%20as%20timing%20multipliers.md));
- **follow-through that pulls the body** (the torso continues 10–20° past contact, the root shifts 0.1–0.2 toward the swing);
- 1–2 f of drag where the weapon lags the arm at the start of the swing. With a constant grip, fake it by delaying the arm 1 f behind the torso.

**Two-handed props:** both arms must keep the grip points coincident. On R6, arms pivot at different shoulder points 2 studs apart, so a two-handed grip needs both arms out inward (−20 to −30) and equal pitch. Check at the extremes that the hands do not separate by more than 0.3 studs.

**Props are meshes.** Physical weapons remain meshes (owner rule); only the effects around them are non-mesh.

## Failure checklist

- [ ] The blade leads with its flat at contact.
- [ ] The weapon passes through the wielder's head or torso at an extreme (check with a collision preview).
- [ ] A heavy weapon swung with fist timing (looks weightless).
- [ ] Two-handed grip points separate.
- [ ] Grip rotation keyed and also overwritten by code (two writers).
- [ ] The tip Trail shows wrong-way or jagged arcs (too few keys).

## Sources and what was read

- Vault: [Battle Beast body animation chapter](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Battle%20Beast%20Ultimate%20324/chapters/C2%20Battle%20Beast%20body%20animation.md) (grip Motor6D, constant W), [Animations 323](../../SMASH%20Production/Animations%20323.md) (Tactical pack slashes, licence), [Prop release and handoff without a jump](../../Development%20Studies/Animation%20and%20rigging/Prop%20release%20and%20handoff%20without%20a%20jump.md).
- [DevForum, how to get better at animating](https://devforum.roblox.com/t/how-to-get-better-at-animating/1270068): community lead on welding props to the part that holds them.

## Evidence limits and next exercise

No external weapon-animation source was read in this pass; recipes are original. **Exercise:** for one weapon hero, log the blade's edge normal relative to the swing plane at the contact frame of each slash. Flag any slash whose edge is over 30° off the plane.

Related: [Index](INDEX.md) · [Whole-arm arcs](16%20Whole-arm%20lever%20arcs%20for%20punches.md) · [Smears](08%20Smears%20with%20non-mesh%20carriers.md) · [Weight classes](33%20Character%20weight%20classes%20as%20timing%20multipliers.md) · [Successive breaking](11%20Successive%20breaking%20across%20five%20joints.md)
