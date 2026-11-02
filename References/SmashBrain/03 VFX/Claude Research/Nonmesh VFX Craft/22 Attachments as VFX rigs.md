---
title: Attachments as VFX rigs
tags: [vfx, roblox, attachment, rig, r6]
date: 2026-10-25
---
# Attachments as VFX rigs

## Purpose
Standardise where effects attach on an R6 SMASH character so every effect has a true origin that follows the animation, and so templates can be reused across heroes.

## Mechanism (own words)
Attachments carry ParticleEmitters (with a direction from their orientation), Beams (endpoints and curve axes) and Trails (the two path points). The reference documents Position, Orientation, Axis (default (1,0,0)), SecondaryAxis (default (0,1,0)) and their world versions. An Attachment's X axis defines a Beam's curve handle direction. Its orientation sets emitter direction when EmissionDirection isn't used. Shape-based emitters need a BasePart carrier instead (Sphere and Cylinder fail on Attachments).

## Roblox recipe: the SMASH R6 VFX socket set
Proposed names. Create once per rig in the character template, or add at runtime:
| Socket | Parent part | Offset (studs) | Orientation intent | Used by |
|---|---|---|---|---|
| VFX_RFist / VFX_LFist | Right/Left Arm | (0, −1.0, 0) | +Y down the arm (punch direction when the arm extends) | punch sparks, charge glow |
| VFX_RFistA / VFX_RFistB | Right Arm | (±0.3, −0.9, 0) | n/a | fist trail pair |
| VFX_Chest | Torso | (0, 0.3, −0.5) | −Z forward | beam source (Superman eyes need a head socket) |
| VFX_Eyes | Head | (0, 0.1, −0.5) | +X pointing forward for a beam curve | heat vision |
| VFX_Feet_L/R | Left/Right Leg | (0, −1.0, 0) | +Y up | dash dust, landing |
| VFX_Root | HumanoidRootPart | (0, −2.8, 0) (ground under an R6) | +Y up | ground rings, auras |
| VFX_Back | Torso | (0, 0.5, 0.6) | +Z back | thrusters, wings, cape air |
| VFX_AuraCarrier | invisible welded part 3 x 5.5 x 2 | centred on the torso | n/a | shape-based aura emitters |

Rules:
- Effect templates reference socket names, never hard-coded offsets.
- World-anchored effects (impacts, rings, craters) are cloned to a world attachment at the contact CFrame. They aren't left on the limb, so they don't drift with the body.
- Check offsets on every rig variant (skins can change part sizes).

## Failure checklist
- An impact effect parented to the fist, which slides as the arm recoils.
- A beam source on the HumanoidRootPart instead of the eyes or hands (wrong origin).
- Attachment orientation not tested, so emitters fire sideways.
- Sockets lost when a skin replaces body parts.
- Carrier parts colliding or adding mass.

## Sources
- Roblox Attachment reference, local import `.../reference/engine/classes/Attachment.md` (Axis and SecondaryAxis defaults, world properties). Online: https://create.roblox.com/docs/reference/engine/classes/Attachment
- Roblox Beams guide (attachment X axes define the curve) and particle guide (Attachment orientation replaces EmissionDirection; shape warning), local imports.
- Vault: [Synchronize R6 attachment effects across animation and preview clocks](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md).

## Evidence limits
The offsets assume standard R6 part sizes (arms 1x2x1, torso 2x2x1, root about 3 studs above the ground). Verify on the real rigs.

## Next test
Add the socket set to a test R6 dummy, enable `Visible` on all attachments and screenshot front and side views in an idle and a punch pose.

Related: [Track index](INDEX.md) · [Emission shapes](16%20Emission%20shapes%20and%20spatial%20distribution.md) · [Emit burst and sequencing pattern](23%20Emit%20burst%20and%20sequencing%20pattern.md)
