---
title: Forge gallery ghosty - track the hand through the release
tags: [cutscene, VFX, Forge, R6, visual-study]
date: 2026-10-25
---
# Forge gallery ghosty - track the hand through the release

## Source and inspected interval

The [Forge gallery](https://zili.dev/forge#creations) credits ghosty and links [this February 2026 post](https://x.com/ghostydontsolo/status/2025594406410346696). The public gallery video was downloaded through the browser; original-post retrieval failed. The file is 8.63 seconds, 960×540, 24 fps and has no audio track. Thirty-six sample slots across an overview, 1.6–2.15 second sequence and 3.0–3.55 second sequence represent 34 distinct nominal time targets. Sampling is not continuous viewing, exact decoded timestamp confirmation or verification of the creator's underlying scene.

## Observed visual structure

The overview contains a white-and-purple opening pattern, a small elevated subject surrounded by cyan and magenta strands, a low view of a plain blocky figure, and several very bright releases. At 2.8 seconds the figure's smiling head sits close to the camera while a bright cluster occupies the forward hand area. At 4.9 seconds the view opens onto the gray test plane and a narrow violet connection with a distant figure; later samples return to a closer blocky body with small cyan remnants. These observations establish a variety of scales and concentrations. They do not establish a complete uninterrupted causal chain.

The 1.6–2.15 selection makes the changing spatial emphasis clearer. The first two samples show a low view of the blocky body and bright activity above it. From 1.7 onward, broad cyan curved bands with magenta edges dominate the left and center while a much smaller body is visible against the sky. At 2.05 a pale central burst occupies much of the image; the following samples contain sharp magenta accents and a more varied cyan/purple cluster. The camera angle and horizon change, so screen-space movement should not be read directly as world-space velocity.

The 3.0–3.55 selection is a different kind of emphasis. Concentric cyan rings on a dark field give way to an almost white image with a dark edge and small silhouette details. The last sample returns to blue/cyan structure. It is tempting to call every bright image an impact frame, but the inspected source alone does not establish a gameplay hit, damage event or exact contact time.

![Overview](Media/Session004/forge-ghosty-overview.jpg)
![Changing body and strand relationships](Media/Session004/forge-ghosty-hand.jpg)
![Ring and white release selection](Media/Session004/forge-ghosty-release.jpg)

## Original hand-to-release exercise

The useful authoring question is what the audience follows when the source of energy changes apparent scale. Begin with a hand, a target and a route that can be understood with effects disabled. Let the arm and torso show the intended action. Then decide which effect stays bound to the hand, which travels independently and which remains at the destination. Those three ownership choices prevent a common error: an explosion that continues following a recovering fist because all layers share one moving parent.

Use a compact charge cluster as one proposed layer, a moving connection or trail as another, and a destination accent as a third. Keep their timing and coordinate spaces explicit in the cue sheet. An attachment may be appropriate for the charge; a separately controlled endpoint may be necessary for the route; a world-space position may suit the aftermath. These are design proposals to test with the installed toolchain, not deductions that the reference used those exact objects.

The current Roblox documentation describes particles as images emitted into the world and beams as textured connections between attachments. It also explains that a beam is a two-dimensional projection in three-dimensional space and that facing and attachment orientation affect its appearance. These capabilities support possible nonmesh adaptations, but they do not prove volumetric behavior from every view. [Particle documentation](https://create.roblox.com/docs/effects/particle-emitters), [beam documentation](https://create.roblox.com/docs/effects/beams).

## Preserve the performance beneath the effect

Review the forward hand's route, the torso's response and the recovery separately from the camera. A view that moves rapidly with the hand can make a weak body action appear energetic. Conversely, an awkward neutral-camera test might simply expose a pose that was designed only for one cinematic view. Decide what the actual task requires: an authored shot or a move seen freely in gameplay. A production prompt must not silently substitute one for the other.

For a freely viewed attack, test front, side, rear and gameplay-distance views of the same candidate. The attack's source and direction should survive without a single forced perspective. For a fixed cinematic, the authored camera can carry more of the staging, but the actor still needs a coherent world path and a safe return to the authorized state. A full-screen release cannot excuse an unexplained teleport or changed combat rule.

## Original comparison procedure

Create two versions of a small candidate using the same animation and total effect duration. In the first, allow every layer to remain attached to the hand. In the second, separate charge, travel and aftermath ownership. Compare the moment after release, when the actor begins to recover. The intended question is whether the world retains a clear consequence or whether the whole effect is dragged backward. This experiment is proposed, not executed in Roblox here.

Then remove the broadest bright layer and inspect whether the hand, target and action still make sense. If not, repair the underlying staging before restoring the layer. This does not mean every frame must expose every object. It means the sequence needs enough trustworthy evidence around its concealment to preserve causality. The same principle applies to a kick, a repulsor discharge or a magic release, with different character-specific preparation.

Claude prompt: Use these selected images to study changing concentration and scale, not to invent exact timings. Declare the hand-bound, independently traveling and world-retained portions of a new nonmesh effect. Build and review the body action without effects. Compare two ownership variants, then inspect the recovery and next playable state. Preserve approved movement and combat exceptions. Report visual source evidence, authored assumptions and actual tests as separate categories.

Related: [Visual index](INDEX.md), [Mug framing study](17%20Forge%20gallery%20mug%20-%20alternate%20spectacle%20with%20a%20readable%20performer.md), [Bright-area measurement](19%20Measure%20bright%20coverage%20without%20calling%20it%20quality.md), [Forge playbook](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md), [Sample receipt](session004-samples.json)
