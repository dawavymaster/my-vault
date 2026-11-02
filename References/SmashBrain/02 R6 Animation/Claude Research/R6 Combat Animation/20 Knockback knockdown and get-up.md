---
title: Knockback, knockdown and get-up on R6
tags: [research, animation, r6, knockdown, knockback, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Knockback, knockdown and get-up on R6

**Purpose:** animate being launched, landing and getting up so it reads clearly and stays on screen, while respecting SMASH's rule that only G abilities knock down and that knockback values are not touched by animation work.

## Mechanism (sources)

- **God of War combat talk (summary):**
  - big backward reaction translation pushed enemies off-screen and frustrated players, so the team cut translation while keeping the impact;
  - a float-height limit capped how high juggled enemies rise;
  - **falls are hand-animated rather than fully physics-driven**;
  - air reactions extend the attacker's advantage window.
- **Smash (SSBWiki Hitstun):** in Ultimate, hitstun is knockback × 0.4 − 1 frame, with a tumble speed-up at high knockback. Flinch attacks always give at least 4 frames. The broader principle: launch state, tumble, landing and tech/get-up are separate states with separate timing.
- **SMASH current state (Animations 323):**
  - ground knockdown uses `Downed`, time-fitted to `KnockdownUntil` plus a **0.25 s get-up**;
  - an airborne knockdown plays `Getting Hit Downed` then `Getting Up`, compressed into the get-up window;
  - physical KO ragdolls at once (owner choice 2026-10-12).

## R6 translation: state poses

| State | R6 pose | Notes |
|---|---|---|
| Launch (first 4–6 f) | Torso pitch back −30 to −45, head back 30, arms flung forward/up 60–100, legs trail 20–30 forward | Reads "hit hard"; hold it while rising |
| Airborne tumble (if the arc exceeds about 0.4 s) | Slow body rotation about the lateral axis, ≤360°/s; limbs loose but *stable* (no per-frame noise) | Rotate the visual torso, not the HRP; keep keys ≤90° apart ([spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md)) |
| Apex / fall | Arms reach toward the ground 2–4 f before landing (anticipating impact) | Gives the landing a cause |
| Impact on ground | Torso flat (pitch ±80–90), root height about 0.5 (torso lying), one bounce of 0.15–0.3 studs over 6–8 f | Dust at the actual body contact points (non-mesh) |
| Downed hold | Still, with a 1–2° breath on the torso only | Must last exactly to `KnockdownUntil` |
| Get-up (0.25 s = 15 f at 60 fps) | f0–4: arms push (pitch 120 → 160 under the body), torso pitch 80 → 40; f5–10: legs swing under, root rises 0.5 → 2.2 (approximately standing); f11–14: settle to guard | 15 frames is short. Use a **quick kip-up or roll-up**, not a slow stand. The existing get-up window is approved; do not lengthen it |
| Non-G heavy hit | Stagger only: a 1–2 step back-step and re-balance within hitstun | **Never** a fall, per the G-only rule |

**Matching physics:** the server applies the approved knockback impulse. The animation must not add its own large translation. If the visual torso flips while the HRP stays upright, keep the torso offset so that the lying body's centre sits over the HRP's ground position. That avoids a snap when the get-up returns the torso to standing.

**Readability:** launched characters should be shown from the side or three-quarter view. God of War's strike assist rotated hit enemies toward the camera's facing. For SMASH, consider rotating only the *visual* reaction so the victim's front faces the attacker. That keeps the impact readable without changing physics.

## Failure checklist

- [ ] Knockdown on an X/C/V or M1 (rule violation).
- [ ] Animation translation stacked on server knockback (double distance).
- [ ] Get-up longer than the approved window (the victim regains control while still lying), or shorter (the victim stands before control).
- [ ] Limbs vibrating during the tumble.
- [ ] Landing with no arm brace and no ground dust at the real contact.
- [ ] Ragdoll and keyframed fall fighting over the same joints (two writers).

## Sources and what was read

- [God of War Evolving Combat summary](https://videohighlight.com/v/hE5tWF-Ou2k): third-party summary on translation, float height and hand-animated falls.
- [SSBWiki Hitstun](https://www.ssbwiki.com/Hitstun): read the Ultimate formulas.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (G-only knockdown 2026-10-12, physical KO ragdoll), [Destruction continuity as an actor support map](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/21%20Destruction%20continuity%20as%20an%20actor%20support%20map.md).

## Evidence limits and next exercise

The R6 lying root height (about 0.5) is an estimate that depends on how the project lays the torso. **Exercise:** play the existing `Downed` → `Getting Up` sequence in an offline copy and capture 15 frames of the get-up at 60 fps. Check that no frame has the torso intersecting the ground by more than 0.1 studs and that the final pose equals the guard frame 0.

Related: [Index](INDEX.md) · [Hit reactions](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md) · [Hit reaction and knockdown ledger](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md) · [Root motion](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md) · [Aerial slam ledger](L4%20Pose%20ledger%20-%20aerial%20slam.md)
