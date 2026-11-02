---
title: Contact holds and impact frames
tags: [research, animation, r6, impact, anime, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Contact holds and impact frames

**Purpose:** separate three tools that are often confused (authored contact holds, anime impact frames and engine hitstop) and say when an R6 strike should use each.

## Mechanism

- **Contact hold (authored):** the animation itself keeps the striking pose for a couple of frames at maximum reach. The owner's kick standard requires a 2-frame contact hold on the struck point. It lives inside the clip and plays whether or not the attack hits.
- **Hitstop (engine):** a runtime freeze of both fighters that happens *only on a confirmed hit*, sized by damage ([note 05](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md)).
- **Impact frame (anime graphic):** Sakugabooru's glossary describes impact frames as usually monochrome or stylised drawings hidden inside a sequence to add punch. They usually flash for a fraction of a second, though some animators hold them longer. In games, Arc System Works' hit effects (per the GDC 2015 talk summary) are a series of 2D images that switch every frame, which is the same idea in effect form.

The three stack in a fixed order on a confirmed hit: contact pose reached → hitstop freeze begins on that pose → impact graphic flashes during the first 1–3 freeze frames → freeze releases into follow-through.

## R6 translation

**Contact hold on R6:** key the contact pose twice, 2 frames apart at 60 fps (e.g. f8 and f10), with Constant or very flat easing between, so the arm stops exactly. Add one micro-move during the hold so it is not a dead freeze: the torso continues 2–3° or the root pushes 0.03 studs forward. The hold must not drift backward; that reads as a recoil before the hit.

**Impact frame on R6 within the owner's non-mesh rule:** impact accents must use ParticleEmitters, Beams, Trails or flipbooks, not meshes (except Green Lantern constructs). An R6-friendly impact frame:

- one flipbook ParticleEmitter burst at the **actual contact attachment** (on the target surface where the fist meets it), lifetime 0.05–0.1 s, 1–3 particles, oriented to camera, high-contrast white/black;
- an optional 2-frame screen-space accent (a monochrome flash) for G moves only. Most M1s must not flash the screen, or repeated strings strobe;
- radial speed lines as a short Beam fan from the contact point, decaying in 4–6 frames.

**Which tool when:**

| Situation | Contact hold | Hitstop | Impact frame |
|---|---|---|---|
| M1 that whiffs | 2 f | none | none |
| M1 hit | 2 f | 3–4 f | small spark flipbook only |
| Finisher hit | 2–3 f | 7–9 f | flipbook + radial lines |
| G / cinematic | 3–6 f (directed) | up to 12 f | full accent, optional 2-frame monochrome |
| Block | 1–2 f | 2–3 f (attacker only) | guard spark, different colour/shape from a hit spark |
| Parry | 0 (the attacker is thrown back) | 6–8 f on both | distinct parry flash ([note 21](21%20Block%20guard%20impact%20and%20parry%20outcomes.md)) |

## Failure checklist

- [ ] The contact hold drifts or recoils during its 2 frames.
- [ ] The impact graphic spawns at the attacker's hand origin instead of the contact location.
- [ ] Screen flashes on every M1 (strobing, accessibility risk).
- [ ] The impact effect covers the contact pose it was meant to emphasise. The vault's non-mesh rules warn against a bright disk erasing the pose.
- [ ] A mesh used for the spark (violates the non-mesh rule).
- [ ] The hold is longer than 3 frames in gameplay ("dead holds" complaint, 2026-10-11).

## Sources and what was read

- [Sakugabooru glossary](https://blog.sakugabooru.com/glossary/): read the impact frame definition. Other terms requested were not on the fetched page.
- [Guilty Gear Xrd GDC 2015 talk summary](https://videohighlight.com/v/yhGjCzxJV3E): third-party summary; it states that hit effects are 2D images switched every frame. The [Motomura handout](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) refused connection.
- Owner kick standard and owner preferences (vault) for the 2-frame hold and the non-mesh rule.

## Evidence limits and next exercise

No anime footage was viewed in this pass. **Exercise:** pick one existing finisher. Render body-only, body plus spark at the hand origin, and body plus spark at the contact attachment, from the gameplay and opponent cameras. Record which reads the contact location correctly.

Related: [Index](INDEX.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Smears](08%20Smears%20with%20non-mesh%20carriers.md) · [Stepped keys](09%20Stepped%20keys%20for%20accents%20only.md) · [Non-mesh 3D effects are spatial assemblies](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Non-mesh%203D%20effects%20are%20spatial%20assemblies.md)
