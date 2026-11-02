---
title: "02 Separate body action lines from speed-line decoration"
date: 2026-10-17
tags: [research, manga, anime, cartoon, r6, claude-workflow]
evidence: primary-text-and-inspected-stills-or-samples
continuous_review: false
audio_review: false
implementation_tested: false
---

# 02 Separate body action lines from speed-line decoration

## Three different directions

An action line inside a pose, the path traveled by a limb, and a graphic streak behind the fighter are different design objects. Claude should not confuse them. A torso can lean backward while a fist travels forward; a streak can reinforce that travel without tracing the torso's gesture. When these directions are mixed indiscriminately, more marks make the action noisier instead of stronger. This study defines a directional grammar for rigid R6 bodies and spatial non-mesh effects.

The proposed exercise is an art-direction method, not a native VFX implementation. It uses a primary artist explanation and sampled creator footage. Neither source proves the correct particle count, engine setting, or animation timing for SMASH. The retained examples are reference material; they are not production textures licensed for direct extraction into the game.

## Bounded source evidence

Artist **Eridey**, writing for Clip Studio Paint's Art Rocket, describes the action line as a unifying guide and discusses balance and opposed forces. The inspected illustration repeats one leaning figure: an unmarked drawing, a curved guide through the body, and arrows indicating relationships around the supporting arm and torso. [Artist explanation](https://www.clipstudio.net/how-to-draw/archives/156164).

In sampled frames from **Whyt Manga's** April 5, 2016 creator tutorial, the artist uses a ruler and pen on manga pages; other samples show directional background lines and preserved character silhouettes. Sixteen widely spaced samples were inspected, without audio or continuous playback. They do not establish every drawing step. [Creator process](https://www.youtube.com/watch?v=FJhFqWZ4Pkw).

## Construct the pose before its graphics

Start with three landmarks: head direction, torso mass, and the intended support contact. Draw an imaginary path connecting the performance idea through those landmarks. This is a critique overlay, not a command to bend the rig along a spline. In R6, a readable curve can emerge from relative placement and orientation of rigid parts, from overlap, and from the camera. No elbow, knee, wrist, ankle, or segmented spine channel should be invented.

A punching pose might contrast a forward arm with a torso that is still finishing its turn. A guarded pose might concentrate the arms near the torso while keeping a gap that separates their shapes. Ask whether the silhouette expresses commitment, caution, or recovery before adding lines. If the answer depends entirely on the streak texture, the body pose needs another pass.

For crouches, use the owner's intended overlap: the upper leg may enter the torso while the body lowers and the leg pitches forward. Do not replace that convention with sideways splay. For kicks, the support, torso counterweight, arm response, and return must participate. These are current owner requirements, not general claims about every R6 project.

## Reserve meaningful negative space

Create a small map of protected gaps in the hero view. Possible gaps include the space between the striking arm and face, the separation between a support leg and the traveling leg, or the channel between a projectile and its target silhouette. The aim is not empty space everywhere. It is to preserve the few separations that identify the action while allowing less important regions to overlap.

Test the gap map with a flat silhouette preview, then restore color. A gap that exists only because two dark surfaces have slightly different materials may disappear against another background. Do not prescribe a universal pixel width: projection, display size, camera distance, and target device all change the result. Save the actual review dimensions and identify which gap collapsed in which view.

## Give each graphic layer one job

Propose three passes. The first is a short path accent near the moving limb, following the authored action history. The second is a sparse field of directional streaks that reinforces overall travel. The third is a contact accent that localizes the result. These passes should peak at different semantic moments instead of all reaching maximum coverage together. Removing one should reveal its specific contribution.

Under the newest owner rule, all such effects use spatial non-mesh carriers: particles, beams, trails, or flipbooks with purposeful world origins and direction. Green Lantern constructs are the stated exception; solid props, weapons, costume pieces, and sets remain physical meshes. An elongated mesh is not a shortcut for a speed line under this rule. Conversely, a solid sword does not become forbidden merely because it moves quickly.

Place the line field relative to the event, not blindly across the screen. A background streak that crosses the face may sabotage expression. A trail that points away from the actual motion can imply a false path. For each layer, name its source space, orientation rule, phase, and disappearance condition. Keep the implementation tentative until the carrier is tested from multiple viewpoints.

## A controlled revision exercise

Imagine a forward dash whose preview contains a strong diagonal body pose but horizontal streaks, a circular burst behind the head, and a long trail over the feet. First isolate the body and confirm its intended direction. Next remove the head burst and shorten or reposition the foot-obscuring trail. Align the dominant streak family with the travel intention, while allowing a smaller counter-directional accent only if it clarifies resistance or contact.

Compare the revised effect with the original using identical animation, camera, and background. Then repeat from a side view. If the effect reads correctly only in the hero view, document that limitation rather than calling it three-dimensional solely because attachments have world coordinates. Spatial placement does not guarantee convincing depth or stable graphic readability.

## Failure and acceptance table

| Symptom | Likely art-direction question | Required comparison |
| --- | --- | --- |
| Pose feels weak without streaks | Is the body gesture communicating the action? | Silhouette-only original and revised pose |
| All lines point somewhere different | Which direction is primary, and what justifies the others? | Direction overlay per layer |
| Face disappears at the accent | Which protected gap was filled? | Same frame with each layer isolated |
| Effect becomes a flat sheet from the side | Does the carrier arrangement provide usable depth? | Front, side, and elevated views |
| Recovery remains visually busy | Which layer failed to release attention? | Post-contact effect-only sequence |

## Claude authoring prompt

“Inspect the artist diagram and sampled creator sheet. Identify body gesture, limb trajectory, and graphic direction separately. For my move, draw a protected-gap map and propose three non-mesh layers with individual jobs. Explain every line that contradicts the main travel direction. Keep the R6 rig rigid, allow the owner-approved torso-leg overlap, and reject split-like crouches. Deliver silhouette, isolated-layer, and combined comparisons before proposing extra detail.”

Finish with a small decision record: which gap matters, which layer carries speed, which layer carries contact, and which test remains unperformed. Preserve Loco190, Theme089/Inked Steel, and G-only opponent control denial. The quality target is a clearer causal action with deliberate graphics, not maximum line density or a numerical resemblance score.

## Local evidence

- [eridey-action-line: inspected still or sampled sheet](Media/eridey-action-line/reference.jpg) · [acquisition receipt](Media/eridey-action-line/receipt.json)
- [FJhFqWZ4Pkw: inspected still or sampled sheet](Media/FJhFqWZ4Pkw/overview.jpg) · [acquisition receipt](Media/FJhFqWZ4Pkw/receipt.json)
- [FJhFqWZ4Pkw: local source video, sampled review only](Media/FJhFqWZ4Pkw/reference.mp4)

[Evidence boundaries and inspection receipts](Records/evidence-receipts.json) record which media were inspected. Downloaded footage was not continuously watched or audio-reviewed, and no native implementation was tested. Reference imagery remains source material, not a production texture license.

## Sources

- [Eridey — Bring Energy and Life to Your Poses](https://www.clipstudio.net/how-to-draw/archives/156164)
- [Whyt Manga — How To Draw Manga Speed and Focus Lines](https://www.youtube.com/watch?v=FJhFqWZ4Pkw)

## Related

- [03 Build impact accents without inventing source timing](03%20Build%20impact%20accents%20without%20inventing%20source%20timing.md)
- [05 Give rigid characters weight personality and scene cohesion](05%20Give%20rigid%20characters%20weight%20personality%20and%20scene%20cohesion.md)
- [Support and silhouette establish the body before graphics](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Pose-to-pose%20support%20and%20silhouette.md)
- [Carrier camera tests expose flatness and occlusion](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Camera%20tests%20for%20beams%20particles%20and%20trails.md)
- [Spatial carrier studies explain engine and view limits](../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md)
- [Current crouch and kick convention is mandatory](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Track index](INDEX.md)
