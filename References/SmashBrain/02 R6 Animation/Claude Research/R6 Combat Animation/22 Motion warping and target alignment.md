---
title: Motion warping and target alignment for melee
tags: [research, animation, r6, warping, targeting, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Motion warping and target alignment for melee

**Purpose:** make R6 strikes connect visually with a moving opponent by adjusting facing and distance during startup, the way AAA melee games do, without breaking SMASH's server-authoritative hit rules.

## Mechanism (sources)

The God of War combat talk summary describes:

- attacks **auto-orient toward the selected target**;
- **suck to target** pulls Kratos toward targets within set ranges, and the pull range **shrinks as the angle to the target widens**, so off-axis enemies are not grabbed unnaturally;
- difficulty tuning of side-enemy suction;
- **strike assist** rotates hit enemies toward the camera facing;
- successive attacks pull targets closer into view.

Insomniac's Spider-Man (GDC 2019 report) closes the distance to an enemy almost instantly with a web action. Finishers vary with relative position (ground-to-ground, air-to-ground, air-to-air), and enemy reactions change near walls. The finisher animation is chosen by the actual geometry rather than one clip forced everywhere.

The common idea is to **warp the root during the startup** so the authored contact pose lands on the real target, then let the authored motion play untouched through contact.

## R6 / Roblox translation

| Parameter | Proposal for SMASH |
|---|---|
| Warp window | Startup only: from input to 1 frame before contact. Never during active frames |
| Orientation | Rotate the HRP toward the target at up to 720°/s (12° per frame at 60 fps), capped at 60° total per strike |
| Distance | Translate up to 1.5 studs for M1s and up to 3 for lunging abilities, using the same eased curve as the body's intended travel ([root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md)) |
| Angle-scaled range | Range × max(0, cos(angle to target)): full at 0°, half at 60°, none at 90°+ (follows GoW's "range shrinks with angle") |
| Authority | The server decides the target and validates the final distance and hit. The client may predict the warp for responsiveness, and the server reconciles |
| Contact spacing | Stop the warp so the fist ends ≤0.2 studs from the target's surface from the gameplay camera, not at the target's centre |

**Paired moves (grabs, finishers):** choose the variant by relative height and situation (ground vs air, wall behind), as Spider-Man does, instead of warping one clip through impossible geometry. For SMASH: one ground and one air variant per grab-type move, chosen at grab confirm.

**Victim side:** warping the victim (strike assist) is presentation. Only rotate the victim's *visual reaction* toward the attacker; do not move the victim's HRP beyond the approved knockback.

## Failure checklist

- [ ] Warping during active frames (the target appears magnetised mid-hit).
- [ ] Turn rate so fast the character spins visibly on the spot (over about 20°/frame).
- [ ] Warp range ignores angle (characters slide sideways onto targets behind them).
- [ ] Client-only warp with no server validation (exploitable).
- [ ] The fist stops at the target's centre (intersecting) instead of its surface.
- [ ] Warp distance changes stack with knockback on the victim.

## Sources and what was read

- [God of War Evolving Combat summary](https://videohighlight.com/v/hE5tWF-Ou2k): third-party timestamped summary (26:04–36:20 on orientation, suction and strike assist). The talk itself was not watched; the [GDC Vault page](https://gdcvault.com/play/1026085/Evolving-Combat-in-God-of) is login-gated.
- [Game Watch report on Insomniac's GDC 2019 Spider-Man animation talk](https://game.watch.impress.co.jp/docs/news/1175860.html): read via a translated summary.
- Vault: [Two-actor contact as a shared spatial solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md).

## Evidence limits and next exercise

The rates and ranges are proposals. Server-authority details must be checked against SMASH's current combat code before any implementation. **Exercise:** in an offline duel, script a dummy target moving sideways at walk speed. Compare M1 contact distance with and without the startup-only warp (logged fist-to-surface gap at the contact frame) across 20 attempts.

Related: [Index](INDEX.md) · [Root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md) · [Dash-strike ledger](L6%20Pose%20ledger%20-%20dash-strike.md) · [Grab and throw ledger](L5%20Pose%20ledger%20-%20grab%20and%20throw.md) · [Startup active recovery](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)
