---
title: "Contact validity does not prove an interaction performance"
tags: [research, cinematography, animation, ai, production]
date: 2026-10-16
evidence: original-experiment-and-production-guidance
implementation_tested: offline-only
---

# Contact validity does not prove an interaction performance

The hand sphere has a radius of0.09 scene unit. The receiving prop's front plane lies at x1.02. At full reach the hand center is x0.93, placing its furthest positive-x surface on that plane. This is a deliberately simple surface witness. It avoids the earlier mistake of treating a hand center coincident with a target surface as a nonpenetrating contact. The object remains passive and the diagnostic does not simulate a finger pressing, a grip or a collision response.

Across the 96 authored integer frames, the analytical segment lengths differ from their requested lengths by at most about 0.0000001744 scene unit. Both foot centers remain fixed. A reaches the plane during frames 64 through 70; B does so during22 through 38. C remains separated, with its closest measured front-plane gap about 0.10980 scene unit. Eight authoring checks pass. These results support a narrow geometric statement about the authored samples, not a general claim that the motion is physically balanced or export-ready.

The current legs remain conspicuously bent in the initial pose. Their planted feet make the ground relation stable in the selected images, but the pose can still feel like a mechanical squat. There is no pressure distribution, heel roll, toe articulation, center-of-mass test or dynamic force model. Fixing a foot point prevents one type of sliding; it does not produce convincing weight transfer by itself. That distinction matters because an AI verifier can otherwise reward an awkward pose merely for staying in place.

The saved Blender files contain keyed mesh-proxy transforms. The analytic solver establishes endpoint relations when the keys are authored, while playback interpolates those transforms. The previous session demonstrated why equality at authored frames cannot be assumed between them. Independent saved-scene probes therefore belong alongside the authoring measurements. Their results are retained in the verification record rather than silently extending integer-frame claims into continuous guarantees.

Interaction quality adds further requirements. A real button press needs a readable approach, contact, force or compression cue, response and release. A hand on a wall may require a wrist orientation and finger spread different from a hand on a lever. A fighter grabbing another character requires an agreed relationship between two moving bodies. The present spherical hand can validate a simple boundary, but it cannot demonstrate those more specific actions.

Use separate acceptance questions. First ask whether the relevant surfaces occupy the intended relation. Then ask whether the surrounding body supports the action. Finally ask whether the camera and timing make the cause and consequence understandable. A failed answer at one layer should produce a focused repair. More particles do not fix a penetrating hand; a tighter contact tolerance does not make a passive prop look activated.

In SMASH Universe, a cinematic contact is also distinct from authority over another player's character. A visually connected hand cannot justify anchoring, dragging or denying control outside the project's G-only rules. This lab creates no gameplay contact system and changes no existing locomotion. Its saved geometry is an offline reasoning aid that must be adapted to the real rig, permitted interaction state and runtime tests before any implementation claim is made.

## Evidence

[Original experiment](Artifacts/experiment.json) · [Controlled hesitation revision](Artifacts/revision.json) · [Reproduction files](Artifacts/README.md)

## Related production notes

[Contact witnesses belong on surfaces rather than object centers](../Support%20and%20contact%20lab/Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md) · [Random animation probes can miss a known brief failure](../Dense%20motion%20bake%20lab/Random%20animation%20probes%20can%20miss%20a%20known%20brief%20failure.md) · [Gate a cinematic handoff by evidence and control ownership](Gate%20a%20cinematic%20handoff%20by%20evidence%20and%20control%20ownership.md) · [Lab index](INDEX.md)
