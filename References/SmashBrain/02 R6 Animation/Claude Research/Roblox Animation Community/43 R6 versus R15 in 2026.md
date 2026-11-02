---
title: "R6 versus R15 in 2026"
tags: [research, animation, roblox, r6, r15, platform, track-h, claude-campaign]
date: 2026-10-25
---

# R6 versus R15 in 2026

**Purpose:** summarise the animation trade-offs between R6 and R15 as the community argues them, plus the 2026 platform changes that affect an R6 game. This informs the owner; it does not change SMASH's R6 decision.

## Animation trade-offs (community, leads)

| Claim | Source | Assessment |
|---|---|---|
| R15's extra joints (knees, elbows) make fluid animation easier | 1046242, 1779706 replies | True for realism; costs far more keys and overlap management |
| R6 is better for its own style; R15 "would be hell" for some anime poses and overlapping parts | 1779706 veteran reply | Matches the owner's blocky style |
| R6 animations must be exaggerated because R6 can't bend | 1046242 reply | Agrees with wave-1 R6 notes |
| R6 animators moving to R15 bend arms the wrong way | 2815403 (reviewer posted correct/incorrect R15 elbow images) | Skills don't transfer automatically |
| R6 IK in Blender is painful to set up | 3091970 | Community R6 IK rigs exist (4410810, 2026) |

## Platform changes in 2026 (official, own words)

1. **US 18+ DevEx rate** (announced 2026-04-30, live 2026-06-08): spend by age-checked 18+ US players earns $0.54 instead of $0.38 per 100 earned Robux in eligible games. Eligibility (2026-05-29 update): avatars always R15; or a custom human rig with 15+ joints/parts spread human-like; or non-human rigs; or no visible characters. Avatar Settings must be **R15 Only** for custom systems too. Roblox says it reviews on an ongoing basis and may remove eligibility, and will later ask for a formal declaration. In-game avatar items don't qualify; passes, products, subscriptions, private servers and (from 2026-09-21) paid access do.
2. **Avatar Joint Upgrade (AJU)**: Phase 2 (2026-05-27) replaces Motor6D with AnimationConstraint/BallSocketConstraint where `StarterPlayer.AvatarJointUpgrade` is Default; opt-out by setting Disabled is temporary; Phase 3 forced migration targeted for end of 2026. Covered in detail by the [Encyclopedia joint audit](../../Development%20Encyclopedia/Animation%20Research/01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md).
3. **Adaptive R6** (community test place, 2026-02): R15 avatars with forced R6 animation packs. Testers report arms too high on jump, climbing sped up, and that it is still 15 limbs, which breaks R6-coded games.

Community responses (leads): R15 Freshener and R6ify make R15 look like R6; 6to15 converts R6 animations to R15; a 2025 list maps Roblox's own R6 defaults to "R15 migrated" ids; and ForceR6/AntiAnthro set the experience to R15 while spawning R6 characters, explicitly to claim the 18+ rate.

## Implications for Smash Universe

- Owner rule: every hero uses the same blocky R6 body. Under the published criteria, an R6 game is not eligible for the 18+ rate.
- **Do not use ForceR6-style workarounds.** They contradict the stated intent of the eligibility rules, which Roblox says it reviews; the risk is the owner's account and revenue. This is an owner/business decision, not an animation one.
- AJU Phase 3 is the real engineering deadline for R6 joint scripts; audit before end of 2026.

## Failure checklist

- [ ] Recommending an R15 switch as an animation fix.
- [ ] Using an eligibility workaround.
- [ ] Ignoring AJU in scripts that look for Motor6D.
- [ ] Treating Adaptive R6 as equivalent to R6.

## Sources and what was read

- Roblox announcement: "Introducing the US 18+ DevEx Rate", https://devforum.roblox.com/t/4607091. First post read in full (with updates).
- Roblox announcement: "AJU Phase 2 Rollout", https://devforum.roblox.com/t/4656414. Read.
- Roblox Humanoid reference (R6/R15 rules): https://create.roblox.com/docs/reference/engine/classes/Humanoid. Read.
- DevForum (leads): 1046242, 1779706, 2815403, 3091970, 4324334, 4523771, 4607425, 4608370, 4615117, 4079574 (https://devforum.roblox.com/t/ID). First posts read.

## Evidence limits

Eligibility details can change; the vault also holds a copy of the official 18+ DevEx doc page in the Encyclopedia reference set.

## Next exercise

Ask the owner whether the 18+ rate matters to him; if yes, cost what a compliant (R15) variant would mean for the roster's animation library.

Related: [Track H index](INDEX.md) · [R6 rig quirks](44%20R6%20rig%20quirks%20HipHeight%20scaling%20and%20floating.md) · [Procedural layers](28%20Procedural%20layers%20on%20top%20of%20clips.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
