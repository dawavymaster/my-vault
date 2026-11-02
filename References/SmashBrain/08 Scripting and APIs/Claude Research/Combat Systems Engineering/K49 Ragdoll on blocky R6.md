---
title: K49 Ragdoll on blocky R6
tags: [research, combat, physics, ragdoll, r6]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K49 Ragdoll on blocky R6

**Purpose:** how to ragdoll an R6 character for G knockdowns and KOs without killing it by accident, and how to get it back up.

## Mechanism

An R6 character is held together by `Motor6D` joints (Neck, shoulders, hips, RootJoint) that animations drive. A ragdoll replaces animated joints with physical ones for a while:
1. For each limb Motor6D, create a `BallSocketConstraint` between attachments at the same joint location (with angle limits so limbs do not spin through the torso), then disable the Motor6D (`Enabled = false`) rather than destroying it.
2. Stop the Humanoid from fighting: `PlatformStand = true`, or the `Physics` state on the owning side (the `Ragdoll` state is marked deprecated in the enum docs; `FallingDown` auto-recovers after a moment; `Physics` never transitions by itself).
3. Make limbs collide (by default only torso and head collide) so the body does not sink into the floor; use a collision group so ragdolled limbs do not hit other fighters ([K50](K50%20Collision%20groups%20for%20fighters.md)).
4. Recover: re-enable Motor6Ds, destroy sockets, restore collisions, `PlatformStand = false`, play get-up.

Death traps: removing or disabling the **Neck** kills the character while `Humanoid.RequiresNeck` is true (default). `BreakJointsOnDeath` (default true) breaks joints on death, which is the engine's own death ragdoll if left on.

## Application to Smash Universe

- Only G moves (and KOs) ragdoll; X/C/V never knock down (owner rule 2026-10-12).
- Keep the Neck Motor6D enabled (or set `RequiresNeck = false` on fighters, deliberately and once in character setup), and ragdoll arms, legs and root only.
- Ownership: ragdolls look best simulated by one machine. For G knockdowns, server-own the victim for the ragdoll duration (see [K47](K47%20Ownership%20during%20knockback.md)), then return it.
- Capes and costume shells: massless, non-colliding, `CanQuery = false`, so the ragdoll does not tangle with cosmetics. Cape spring scripts (`CapePhysics089`) should pause while ragdolled to avoid jitter.
- Get-up uses the existing knockdown duration (export 1.2 s) plus get-up (export 0.25 s).
- A DevForum thread title reports "Humanoid tripping upon getting up from ragdoll" even with fixes (lead): disable `FallingDown` and `Ragdoll` states on the owning client after recovery, then re-enable later if needed (`SetStateEnabled` is not replicated, so it must run where the humanoid is simulated).

## Failure checklist
- Neck disabled with `RequiresNeck` true (instant death).
- Ragdoll limbs colliding with the attacker and launching both.
- Recovery that destroys Motor6Ds instead of re-enabling (animations break).
- Server `SetStateEnabled` on a player character expecting it to apply on the client.

## Sources
- [Humanoid reference: BreakJointsOnDeath, RequiresNeck, SetStateEnabled, ChangeState, PlatformStand, EvaluateStateMachine](https://create.roblox.com/docs/reference/engine/classes/Humanoid) (read).
- [HumanoidStateType enum](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType) (read: Ragdoll deprecated, Physics, FallingDown, GettingUp).
- [BallSocketConstraint reference](https://create.roblox.com/docs/reference/engine/classes/BallSocketConstraint) (fetched; limits fields skimmed).
- Search-result title of DevForum "Humanoid tripping upon getting up from ragdoll" (lead only).

## Evidence limits
Track H records (2026-10-25, to verify) that Roblox's Avatar Joint Upgrade replaces Motor6D with constraint joints and becomes mandatory by the end of 2026; the Motor6D-disabling steps above must be rechecked against it. No ragdoll was built; angle limits and collision setup are standard practice, not tested on Smash rigs with costumes.

## Next exercise
Build a ragdoll toggle on a plain R6 dummy in a throwaway place, then on one costumed hero copy, and record the get-up at normal speed.

Related: [K Combat Systems Engineering](INDEX.md) · [K48 Knockback recipes for finisher and G](K48%20Knockback%20recipes%20for%20finisher%20and%20G.md) · [A20 Knockback knockdown and get-up](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/20%20Knockback%20knockdown%20and%20get-up.md)
