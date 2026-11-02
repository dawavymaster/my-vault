---
title: "Reference cleanup as layered correction"
tags: [research, animation, mocap, layers, cleanup, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Reference cleanup as layered correction

**Purpose:** SMASH does not use mocap, but Claude often derives motion from a reference clip or a purchased pack (BZ1). The pro mocap workflow, *keep the base intact and correct it on separate layers*, is the safest way to adapt any source motion without destroying it.

## Mechanism (own words)

- **Override vs additive layers** (Ohio State's MotionBuilder course notes): an *additive* layer adjusts expressiveness, reach or contact while **preserving the base timing**. An *override* layer replaces the motion entirely for the affected channels.
- **Pinning a contact** (Autodesk Maya help): raw capture often has a hand or foot that should stay planted but drifts. The fix adds an IK handle on an override layer, keys it at the contact frame, and **ramps the IK blend** from 0 to 1 over the frames leading into contact (the example ramps over frames 20 → 27), using linear tangents. Then the layer is merged or baked once approved.
- Typical cleanup targets per Autodesk: body interpenetration, shaky feet or hands, unstable floor contact.
- Naughty Dog's TLOU pipeline talk (per 80.lv) covered cleaning raw data, converting to curves and retargeting.
- The Blender Animation Layers add-on can extract only the *marked* key poses to a new layer. This is close to the "push poses" practice of exaggerating key poses on top of captured motion.

## R6 translation

Roblox has its own layering: **AnimationTrack priority** (Core < Idle < Movement < Action < Action2 < Action3 < Action4) and **weight** (`Play(fadeTime=0.1, weight=1, speed=1)`, `AdjustWeight`). Per-joint, a higher-priority track that animates a joint overrides lower ones. That makes Roblox priority an **override** system. There is no true additive layer in the default Animator.

Practical consequences:
1. **Authoring-time layering (preferred):** keep the source animation as an untouched base file. Make corrections in the authoring tool (Eclipse, Blender NLA layers) and export a *new* baked take. Never edit the only copy of the BZ1 pack data. The 322 revision stores the pack's exact 40 keys and must stay exact.
2. **Runtime override layering:** a stylised hero's carriage (arms, head) can play at a higher priority *only on joints the base does not need*, as the 322 setup does for prop heroes' arms. Do not override the legs of the locomotion base. That breaks foot contact against the root speed.
3. **Contact pinning on R6:** there is no IK in a raw R6 animation. "Pinning" means solving the hip angles per frame so the foot's world position holds (see [R6 joint geometry](13%20R6%20joint%20geometry%20for%20planting%20and%20pivots.md)). Ramp the correction in over 3–7 frames, as in the IK-blend example, so it does not pop.
4. **Push poses:** after retargeting a reference onto R6, find the 4–8 storytelling key frames. Exaggerate them by 10–25% in angle (more lean, wider arms) on a correction layer, and let the in-betweens follow. This counteracts the "floaty, average" look that traced reference produces.

## Failure checklist

- [ ] Is the base source preserved unmodified, with a version recorded?
- [ ] Are corrections on a separate layer or file, so they can be muted for comparison?
- [ ] Are contact pins ramped in (3–7 frames) rather than snapped?
- [ ] Are runtime override tracks touching only joints the base does not need?
- [ ] Were key poses pushed after the trace, or is the result floaty?
- [ ] After baking, was the exported take re-reviewed at normal speed?

## Sources and what was read

- Autodesk Maya help, "Use animation layers to enhance motion capture data": https://help.autodesk.com/cloudhelp/ENU/MayaCRE-Animation/files/GUID-C97668C6-6D9C-49E2-BF3F-FC88BE9269D1.htm. Fetched (override-layer IK pin procedure).
- Ohio State MotionBuilder course page on additive vs override layers: https://www.asc.ohio-state.edu/berezina-blackburn.1/classes/mocap/FCurvesAndControlRigsMobu.html. Search summary only.
- Blender Animation Layers add-on listing: https://superhivemarket.com/products/animation-layers. Search summary only.
- Roblox AnimationTrack reference: https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Fetched. Animation Editor priorities: https://create.roblox.com/docs/animation/editor. Fetched.
- Vault: [Movement pack 322](../../Development%20Studies/Animation%20and%20rigging/Movement%20pack%20322.md). Read.

## Evidence limits

No mocap was handled. The R6 mapping is original. The claim that Roblox priority behaves as a per-joint override reflects documented priority semantics; partial-weight blending between tracks of equal priority was not tested here.

## Next exercise

In a scratch Blender file (not the live game), retarget a short vault reference clip onto an R6 proxy as the base action. Add a correction layer that pins one foot and pushes two key poses. Export both versions and compare them side by side at normal speed.

Related: [Track B index](INDEX.md) · [Walk and run personality on BZ1](19%20Walk%20and%20run%20personality%20on%20the%20BZ1%20base.md) · [Preserving snap when smoothing noisy motion](../../Development%20Studies/Animation%20and%20rigging/Preserving%20snap%20when%20smoothing%20noisy%20motion.md) · [Real reference to R6 force and recovery](../../Directed%20Production/Eclipse%20and%20Animation/12%20Real%20reference%20to%20R6%20force%20and%20recovery.md)
