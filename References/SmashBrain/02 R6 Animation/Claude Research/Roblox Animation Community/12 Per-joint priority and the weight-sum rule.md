---
title: "Per-joint priority and the weight-sum rule"
tags: [research, animation, roblox, priority, blending, track-h, claude-campaign]
date: 2026-10-25
---

# Per-joint priority and the weight-sum rule

**Purpose:** close the open question in [A30](../R6%20Combat%20Animation/30%20Layering%20priorities%20weights%20and%20fades.md) ("per-joint override is community practice to verify"). The current official enum page now states the rule, and it is more precise than community folklore.

## Mechanism (official, own words)

From the `AnimationPriority` reference page:
1. When several tracks on one Animator affect the **same joint**, Roblox evaluates them **per joint**, from highest priority to lowest.
2. It keeps adding lower-priority tracks for that joint **while the summed track weight is below 1.0**.
3. As soon as the weight sum for that joint reaches or exceeds 1.0, it stops; lower priorities do not contribute to that joint.
4. Tracks at the **same** priority blend in proportion to their weights, normalised if their sum exceeds 1.
5. Precedence: Action4 > Action3 > Action2 > Action > Movement > Idle > Core. Roblox default animations and catalog bundles play at Core. Idle through Action4 are for developers.

Consequences (derived):
- A track that **does not key a joint** contributes nothing to that joint, so lower tracks keep driving it. This confirms the community's "upper-body-only clip lets legs keep walking" practice (thread 1283901's advice: disable unused limbs in the plugin).
- A high-priority track at **weight 0.5** on a joint lets the next priority fill the remaining half. Partial weight on a high layer is how to make an additive-feeling overlay (a breathing guard at 0.3-0.5) over locomotion.
- A high-priority track at weight 1.0 fully owns every joint it keys.

## Exact layer values for SMASH (proposal)

| Layer | Priority | Weight | Keys |
|---|---|---|---|
| BZ1 locomotion (approved, untouched) | Movement | 1.0 | All |
| Combat stance overlay while moving | Action | 0.4-0.6 | Torso lean, shoulders, neck |
| M1 strike while moving | Action2 | 1.0 | Shoulders, neck, RootJoint yaw only |
| Hit reaction (moving victim) | Action3 | 1.0 | Torso, neck, shoulders |
| Knockdown, grab, G | Action4 | 1.0 | All |

## Application notes

- If a joint must be **frozen** against locomotion (the off arm in a guard), the clip must key it. A joint with no keys inherits lower layers.
- Several community "my arms mix with the walk" threads (2653489, 1147558) are this rule in action: the clip didn't key the joints, or sat at Core under a Movement walk.
- Check whether SMASH's own pose pipeline layers in code instead of with priorities, as A30 suspects, before applying this table.

## Failure checklist

- [ ] Gameplay clip at Core priority.
- [ ] Joint expected to freeze but not keyed.
- [ ] Partial-weight overlay placed at the **same** priority as locomotion (it blends 50/50 instead of layering).
- [ ] Two weight-1.0 tracks at the same priority on the same joints.

## Sources and what was read

- Roblox reference, AnimationPriority: https://create.roblox.com/docs/reference/engine/enums/AnimationPriority. Read in full (per-joint evaluation and weight-sum rule).
- Roblox reference, AnimationTrack (Priority, AdjustWeight): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.
- DevForum (leads): 1283901 (https://devforum.roblox.com/t/1283901), 2653489 (https://devforum.roblox.com/t/2653489), 1147558 (https://devforum.roblox.com/t/1147558). Read.

## Evidence limits

The rule is official text; the SMASH layer table is a proposal that has not been run.

## Next exercise

A30's witness, extended: walk (Movement, 1.0) plus a right-shoulder-only Action clip at weights 1.0, 0.5 and 0.0. Record the shoulder angle in each case.

Related: [Track H index](INDEX.md) · [A30 layering](../R6%20Combat%20Animation/30%20Layering%20priorities%20weights%20and%20fades.md) · [Same-priority blending](13%20Same-priority%20blending%20after%20the%202022%20weighted-blend%20fix.md) · [Strike over locomotion recipe](R2%20Recipe%20-%20M1%20strike%20over%20moving%20locomotion.md)
