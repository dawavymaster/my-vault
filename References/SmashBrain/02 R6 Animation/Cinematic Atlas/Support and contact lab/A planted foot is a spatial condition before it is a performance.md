---
title: "A planted foot is a spatial condition before it is a performance"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# A planted foot is a spatial condition before it is a performance

The planted variant keeps both ankle targets at fixed world positions while the root advances. The control variant moves both foot targets with the root. At the maximum reach, the control's foot endpoints have translated approximately 0.35 scene unit; the planted endpoints differ from their initial positions by only a tiny numerical residual. Both variants can solve the hand target. The difference is visible against the floor grid: one body moves over its feet, while the other carries its feet across the ground.

This comparison supports a narrow conclusion about foot sliding. It does not establish that the planted version bears weight naturally. The torso remains an upright box, the head has no independent performance, and the feet retain a fixed orientation. There is no heel roll, toe bend, pressure distribution or physical balance calculation. A motion can satisfy a no-slip condition and still look stiff or implausible. The final contact sheets show exactly that limitation.

The first version also exposed a geometry-versus-controller mistake. An ankle target at height 0.12 was used as the center of a foot box only 0.16 units tall. Its sole therefore hovered 0.04 above the floor even though the ankle target was stable. The correction offsets the rendered foot center down by 0.04. A fresh-process check then measures the actual box bounds across all 72 integer frames in each saved variant. Maximum sole-to-floor distance is about 0.000000305 scene unit. This is a geometric floor check, not a force or pressure measurement.

A production contact ledger should name the surface that is planted, its coordinate space and its active interval. 'Foot locked' is ambiguous when the ankle can remain still while the heel rotates or the toe changes support. The simple box here has no such articulation, which makes the experiment easy to inspect but less expressive than a production foot. The next rig should distinguish ankle control, heel contact and toe contact rather than expanding this one-point lock into a universal foot solution.

Before adding secondary motion, plan how the body moves over the support. A controlled reach may redistribute weight within a stance; a committed strike may require a step or a pivot. The appropriate support pattern should follow the performance, not force every action into two permanently planted feet. Locking both feet through a movement that needs a step can create excessive knee bending or an unreachable pelvis position. The experiment tests only its short, deliberately limited root path.

For AI-assisted cleanup, retain a comparison showing the original and corrected foot paths in world space. Review the knees and pelvis after the lock, because reducing visible slip may introduce another defect. Also show the intended camera: the grid reveals movement clearly here, but a low-contrast floor can hide it. A clean numeric result should not depend on concealing the feet or cropping away the support story.

This research does not replace SMASH Universe locomotion. It provides an offline test case for authored cinematic poses. Approved movement remains unchanged, and no player is anchored or denied input. The work improves the questions asked of an animation before any separately authorized integration.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [Autodesk floor-contact properties](https://help.autodesk.com/cloudhelp/2026/ENU/MotionBuilder-Character-Animation/files/Character-Animation/Character-setup/Floor-Contact/GUID-BA4129D7-3A54-45A6-869A-30E161DA6FDE.html) — Primary documentation distinguishes floor-contact behavior and synchronization options for feet, hands, toes and fingers. MotionBuilder was not installed or used; the ledger and experiment above are original work.
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Separating body motion from travel distance](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md)
- [Contact witnesses belong on surfaces rather than object centers](Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md)
- [Support and contact index](INDEX.md)
