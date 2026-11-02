---
title: "05 Give rigid characters weight personality and scene cohesion"
date: 2026-10-17
tags: [research, manga, anime, cartoon, r6, claude-workflow]
evidence: primary-text-and-inspected-stills-or-samples
continuous_review: false
audio_review: false
implementation_tested: false
---

# 05 Give rigid characters weight personality and scene cohesion

## Weight is part of a performance

A heavy character does not become convincing simply by moving slowly, and a fast character does not become appealing by changing pose constantly. The audience reads intention through preparation, resistance, direction, and the resulting settle. This study proposes a scene-key and performance exercise that gives Claude a specific way to design weight and personality before adding elaborate motion. It applies cartoon craft to R6 while keeping the rig's actual limits visible.

The exercise is an original adaptation. The inspected evidence consists of a studio scene-key image and sixteen samples from a short official animation process clip. It does not establish the exact timing of the source, the physical mass of a character, or the joints available in SMASH. No continuous viewing, audio review, or native animation test was performed.

## Bounded source evidence

In Erin Hynes's July 28, 2022 interview, **Megan Ferguson** of Mercury Filmworks describes *Hilda* pursuing cohesion between characters and backgrounds, deliberate contrast, and controlled lighting during posing. The inspected scene-key sheet juxtaposes cool cave images with warmer interior and glowing-object compositions. [Primary production interview](https://www.toonboom.com/mercury-filmworks-on-the-magic-behind-hilda).

Disney's animation department frames timing, staging, movement, and appeal as tools for character performance. In the inspected *Moana 2* process samples, Maui holds a large hook, changes its orientation, and shifts facial and torso expression; a cut shows a small drawn figure on his chest. These samples demonstrate varied performance information, not precise timing. [Studio process page](https://www.disneyanimation.com/process/animation/).

## Design a scene key before a movement curve

Make one representative image for the intended emotional state. Specify the main silhouette, the environmental value behind it, the important prop relationship, and the one detail that should attract attention first. A scene key is a target for cooperation between character, camera, lighting, and effects. It should not become an excuse to change the approved UI or global lighting without authorization.

For a proposed Bane study, the key might emphasize a compact loaded torso and a deliberate hand position. For a proposed Flash study, it might emphasize a clear directional lean and a settled destination after rapid travel. These are performance exercises, not claims about canon fighting technique or additions to the roster. Confirm the current character brief before turning either into a move.

## Give each character a decision vocabulary

Write three verbs that describe how the character approaches action. A deliberate heavy fighter could assess, load, and commit. An impatient agile fighter could notice, redirect, and recover. The exact verbs depend on the approved brief. Their purpose is to keep repeated moves from sharing an anonymous procedural bounce. Claude should connect each verb to a visible pose relationship and a timing question, rather than decorating the same motion with a different aura.

Contrast can occur within one character. A large fighter can make a small precise adjustment before a broad action. A fast fighter can hold a confident destination after a rapid transition. Do not flatten personality into one speed multiplier. The useful comparison is whether the audience can distinguish intention when costume colors and effects are temporarily hidden.

## Show resistance without adding a physical simulation

For an offline prop-handling exercise, use a simple solid prop whose contact relationship is visible. Prepare the body before changing the prop's position. Let the body settle into the destination with a clear support plan. Compare a version where everything starts together with a version where preparation leads the larger movement. Evaluate the perceived difference rather than claiming a realistic mass from the animation alone.

A prop's authored motion and its physical simulation are separate responsibilities. Do not activate physics or alter collision behavior merely to make an animation feel heavy. In a live game, the permitted owner of the prop transform must be inspected. This research authorizes a plan and a critique, not a controller replacement. Physical props and weapons remain meshes under the owner rule; their accompanying energy, dust, sparks, or trails are non-mesh VFX.

## Adapt appeal to a rigid R6 body

R6 can communicate through head angle, torso orientation, arm placement, leg pitch, whole-body position, and silhouette overlap. It cannot reproduce the facial deformation, curved spine, or articulated hands visible in a feature-animation rig without additional authorized systems. Choose the information that the available rig can express. A readable head-and-torso disagreement may communicate hesitation more effectively than an impossible hand gesture described in a prompt.

When lowering the body, follow the owner-approved leg overlap into the torso and avoid side splits. When kicking, make anticipation, support, torso counterweight, arm response, and recovery explicit. The owner's numeric checks require stated authoring FPS and scene units. Do not convert a stylized body compression into a hidden scaling change that alters character geometry or hitboxes.

## Keep secondary action subordinate

Choose a small set of secondary changes that reveal the main decision. An accessory may trail a turn; a head may finish looking toward the destination; a sparse residual effect may settle after commitment. These are proposals to test, not mandatory oscillations. If every secondary element reverses repeatedly, the figure can seem nervous even when the main pose intends confidence.

The scene key should reveal whether secondary motion competes with the face or striking limb. Evaluate it against at least one bright and one dark background representative of the game. Do not compensate for poor separation solely by increasing glow. A better pose angle, a clearer gap, or a quieter local effect may preserve both character identity and environmental cohesion.

## A practical critique matrix

| Symptom | Direction question | Controlled revision |
| --- | --- | --- |
| Heavy fighter feels sluggish | Is there a clear decision and committed destination? | Keep duration, strengthen preparation-to-action contrast |
| Agile fighter feels twitchy | Which reversals express intention? | Remove unexplained reversals while retaining the main accent |
| Character looks pasted onto the scene | Do value and edge priorities agree with the environment? | Revise the scene key before adding detail |
| Prop feels weightless | Does the body prepare for and resolve its movement? | Adjust body/prop relationship with effects hidden |
| Secondary motion steals attention | Which detail should the viewer read first? | Isolate and reduce the competing channel |

## Claude direction prompt

“Read the character brief and inspect the two source sheets. Produce a scene key and three performance verbs for this R6 character. Explain which information transfers from cartoon craft and which cannot transfer to this rig. Build a simple prop or stance exercise that demonstrates preparation, commitment, and settle. Compare one controlled revision at a time. Keep the owner crouch/kick convention, non-mesh VFX rule, Loco190, Theme089/Inked Steel, and G-only control denial intact.”

The final response should identify a recognizable performance choice, its supporting body relationship, and the test that supports the critique. It must not promise perfect appeal from a source name or a large reference library. The library is useful when Claude retrieves the right example, states its limits, and makes a clearer, inspectable decision in the current scene.

## Local evidence

- [hilda-scene-keys: inspected still or sampled sheet](Media/hilda-scene-keys/reference.jpg) · [acquisition receipt](Media/hilda-scene-keys/receipt.json)
- [disney-moana-animation: inspected still or sampled sheet](Media/disney-moana-animation/overview.jpg) · [acquisition receipt](Media/disney-moana-animation/receipt.json)
- [disney-moana-animation: local source video, sampled review only](Media/disney-moana-animation/reference.mp4)

[Evidence boundaries and inspection receipts](Records/evidence-receipts.json) record which media were inspected. Downloaded footage was not continuously watched or audio-reviewed, and no native implementation was tested. Reference imagery remains source material, not a production texture license.

## Sources

- [Erin Hynes with Mercury Filmworks — Hilda production interview, July 28 2022](https://www.toonboom.com/mercury-filmworks-on-the-magic-behind-hilda)
- [Walt Disney Animation Studios — Animation](https://www.disneyanimation.com/process/animation/)

## Related

- [06 Choreograph effects as part of the body performance](06%20Choreograph%20effects%20as%20part%20of%20the%20body%20performance.md)
- [02 Separate body action lines from speed-line decoration](02%20Separate%20body%20action%20lines%20from%20speed-line%20decoration.md)
- [Combat vocabulary extends personality into repeated actions](../../Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/02%20Give%20compact%20R6%20punch%20combinations%20a%20clear%20vocabulary.md)
- [Kick critique connects body weight to support and recovery](../../Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md)
- [Current owner convention takes precedence over generic rig advice](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Quality workflow turns a performance judgment into review evidence](../../Production%20Guides/Animation%20quality%20workflow.md)
- [Track index](INDEX.md)
