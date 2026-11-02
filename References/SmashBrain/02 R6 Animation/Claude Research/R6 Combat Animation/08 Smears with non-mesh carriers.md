---
title: Smears on rigid limbs with non-mesh carriers
tags: [research, animation, r6, smear, vfx, trails]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Smears on rigid limbs with non-mesh carriers

**Purpose:** give fast R6 strikes the visual connection that smear frames give 2D and 3D film animation, even though R6 parts cannot stretch.

## Mechanism

A **smear** fills the gap between two extreme poses when the motion is too fast for the frame rate. The cg-wire article describes several types:

- **Elongated in-between:** the limb is stretched along its path, typically over one or two frames.
- **Multiples:** copies of the limb along the path.
- **Motion lines and blur:** imitating an open camera shutter.

At 24 fps a single smear frame can bridge an arc too large to read otherwise. In 3D film, animators deform or duplicate meshes, or use motion blur. Jake Parker's post highlights how far 3D features push mesh distortion for single frames.

R6 cannot do the elongated version. Motor6D `Transform` is a CFrame, so a joint can rotate and translate a part but not scale it, and stretching parts violates the approved blocky body. So the smear has to come from **carriers next to the body**, under the owner's rule that VFX are ParticleEmitters, Beams, Trails or flipbooks.

## R6 translation

| Smear type | R6 / Roblox carrier | Set-up | Life |
|---|---|---|---|
| Arc smear (the swept path of a fist or foot) | **Trail** between two Attachments on the limb: one at the hand/foot end (0, −1, 0 on the arm, about 1.5 studs from the shoulder pivot), one 0.6–0.8 studs up the limb | Enable from late startup to contact + 2 f. Lifetime 0.08–0.15 s. Width from the attachment spacing. Transparency 0.3 → 1 | 4–9 frames |
| Multiples (afterimage) | A flipbook ParticleEmitter at the limb end, or 2–3 short-lived Trail segments | Emit 2–3 frames during the fastest frames only | 3–6 frames |
| Speed lines | A Beam pair or ParticleEmitter with directional streaks aligned to the travel vector, spawned at the start of the fastest frames | Lock to the world, not the limb, so the lines stay behind | 4–8 frames |
| Full-body dash smear | A Trail on the torso plus dust at the actual foot contacts | **Owner caution (2026-10-10):** generic afterimage/ring/streak dash looks were rejected; dashes keep each hero's own look | — |

**Arc fidelity:** a Trail draws whatever path the attachment actually takes. With linear interpolation of a rotation the path is a true circular arc, which is good. But with only 2 keys across 180°+, the shortest-path rotation can go the "wrong way", and the Trail exposes it. So smears need [keys every ≤90°](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md).

**Frame placement:** turn the smear on in the 2–4 frames of greatest angular speed (late startup) and let it decay *after* contact. A Trail that starts during anticipation makes the wind-up look like an attack.

**Hitstop interaction:** during the freeze, set the Trail's `Enabled = false` or freeze the particle time, so the smear does not keep sliding while the body is stopped ([note 05](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)).

## Failure checklist

- [ ] Tried to scale or translate R6 parts to fake an elongation (breaks the silhouette rule).
- [ ] Trail enabled during anticipation (telegraphs a fake hit).
- [ ] Trail continues during hitstop.
- [ ] Too few keys, so the trail draws the wrong-way arc.
- [ ] Afterimage clones used as a generic dash (owner rejected).
- [ ] Smear brighter or bigger than the contact accent (inverts the hierarchy).

## Sources and what was read

- [cg-wire, smear frames](https://blog.cg-wire.com/smear-frames/): read the types, the 1–2-frame duration and the 3D techniques.
- [Jake Parker, The Art of the Smear](https://www.mrjakeparker.com/blog/2022/1/12/the-art-of-the-smear): a short post. It gave only a general definition and an example source.
- [Roblox Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D.md): read that Transform is a CFrame offset.
- Owner preferences (vault): non-mesh VFX rule and the dash rejection of 2026-10-10.

## Evidence limits and next exercise

Trail lifetimes are proposals and untested. **Exercise:** on an offline R6 dummy, add the two-attachment Trail to the right arm. Author a 90° punch over 3 frames, then over 6 frames. Record both at normal speed from side and gameplay views, and judge whether the trail clarifies the arc or blurs the contact pose.

Related: [Index](INDEX.md) · [Contact holds and impact frames](07%20Contact%20holds%20and%20impact%20frames.md) · [Whole-arm arcs](16%20Whole-arm%20lever%20arcs%20for%20punches.md) · [Spins](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md) · [Animate the effect across the whole attack](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Animate%20the%20effect%20across%20the%20whole%20attack.md)
