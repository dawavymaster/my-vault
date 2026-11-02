---
title: "Weapon and prop rigging with Motor6D"
tags: [research, animation, roblox, rigging, props, weapons, track-h, claude-campaign]
date: 2026-10-25
---

# Weapon and prop rigging with Motor6D

**Purpose:** record the Roblox community's standard way to make a held prop animatable, and the mistakes that make props float, fly away or clip.

## Mechanism (own words)

Community consensus across several threads:
- **WeldConstraints cannot be animated**; they have no C0/C1. Animated props need a **Motor6D** (2036627).
- The name "Handle" only matters for Tools with `RequiresHandle`. Nothing requires a part named "BodyAttach"; that's a convention (2036627).
- **BodyAttach pattern** (708728 reply): make an invisible part (BodyAttach) at the grip, weld all prop parts to it, and connect it to the character with a Motor6D (Part0 = Torso or arm, Part1 = BodyAttach). The Motor6D appears as an animatable track. Parenting it to the Torso lets the prop live on a sheath or back and be drawn by animation.
- Moon Animator's **Easy Weld** welds a prop to the rig for animating (476330, 708728).
- Manually inserted Motor6Ds often break; use a rigging plugin (RigEdit Lite is named repeatedly) and an AnimationController or Humanoid so the editor can see the joint (2080035).
- Changing a Motor6D's C0 in script while an animation plays it makes the weapon fly around (763800): two writers on one joint, or the wrong CFrame order.
- **Clipping** through a blocky R6 arm (2460670): grip the prop at the side of the arm, not through its middle.
- The most-viewed community tutorial on this topic, "How to animate Tool Parts (Guns, Knifes etc.)" (359484, 357k views), was seen in listings but not opened.

## Application to Smash Universe

| Prop | Pattern |
|---|---|
| Captain America shields (round, OG heater) | Motor6D from the arm to a ShieldAttach; owner wants the heater shield held on the arm for OG Cap |
| Thor's hammer, lightsaber | Motor6D Right Arm → grip part; grip offset to the arm's side face |
| Batman cape-to-wings morph | Not a prop swap; needs authored cape parts (owner: no instant pop) |
| Green Lantern constructs | Mesh constructs are the one allowed mesh VFX; animate with their own Motor6D or tweens |

Under AJU (2026), character joints become AnimationConstraints where enabled. Whether prop Motor6Ds added by game scripts are converted needs checking before relying on `IsA("Motor6D")`.

## Failure checklist

- [ ] Prop attached with a WeldConstraint and expected to animate.
- [ ] Motor6D created by hand with wrong Part0/Part1 order.
- [ ] Script edits the same Motor6D's C0 during animation.
- [ ] Grip through the centre of the arm block (visible clipping).
- [ ] Prop swap done in one frame where the owner asked for a smooth morph.

## Sources and what was read

- DevForum (leads): 2036627, 708728, 2080035, 763800, 2460670, 476330 (https://devforum.roblox.com/t/ID). First posts and replies read.
- DevForum listing (lead): https://devforum.roblox.com/t/359484. Title and stats only.
- Roblox AJU Phase 2 announcement: https://devforum.roblox.com/t/4656414. Read.

## Evidence limits

No prop was rigged; AJU interaction with prop Motor6Ds is unknown.

## Next exercise

Rig a test shield with the BodyAttach pattern on an R6 copy and check, with AJU on and off, which joint class appears.

Related: [Track H index](INDEX.md) · [A32 weapon arcs without a wrist](../R6%20Combat%20Animation/32%20Weapon%20and%20prop%20arcs%20without%20a%20wrist.md) · [Editor-versus-game triage](18%20Editor-versus-game%20mismatch%20triage.md) · [Critique library](C1%20Critique%20patterns%20library.md)
