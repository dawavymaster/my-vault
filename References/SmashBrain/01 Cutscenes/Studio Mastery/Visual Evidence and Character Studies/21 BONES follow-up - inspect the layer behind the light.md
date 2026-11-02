---
title: BONES follow-up - inspect the layer behind the light
date: 2026-10-25
tags: [vfx, nonmesh, visual-study, lighting, cinematic]
evidence: sampled-reference-and-primary-documentation
implementation_tested: false
---
# BONES follow-up - inspect the layer behind the light

## What this pass adds

The [earlier BONES study](../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Sampled%20Showcase%20Studies/BONES%20-%20light%20presentation%20and%20beam%20inspection.md) identified the tutorial's categories using sixteen overview images. This pass revisits the same creator video with thirty-three distinct nominal time targets and a full-resolution inspection at 440 seconds. The new information is a readable selected Beam and its local hierarchy, plus a closer sequence of authoring states. It is not a new source acquisition, a complete tutorial viewing or a listening session.

At 440 seconds, the visible Explorer shows Bottom and Top attachments and a selected Beam under one Part. The property panel shows a texture, a texture-mode control and transparency. The preview contains repeated bright curved marks along a vertical span. Later sampled states show a softer tapered band; at 505 seconds, a separate spotlight guide is visible. These observations support separating the visible ribbon from the illumination component. They do not reconstruct every change between sampled images or prove that all effects elsewhere in the video are nonmesh. [Creator video](https://www.youtube.com/watch?v=NFFs16r5qYw).

Roblox documents a Beam as a textured projection between attachments, with texture repetition and geometric width controlled separately. Local lights have their own illumination properties. Those API distinctions support the layer review below; the tutorial's exact transient values are not a production preset. [Beam guide](https://create.roblox.com/docs/effects/beams) · [Local lights](https://create.roblox.com/docs/effects/light-sources).

## Original application: name the job of each layer

For a cutscene light effect, begin with three questions. What object appears bright? What shape makes the energy or light direction visible in the air? What changes on the environment? Give each answer a separate entry in the authoring packet. A luminous object can be convincing without a broad cone. A directional ribbon can establish a beam without illuminating every nearby surface. A local light can help integrate the effect with an actor while leaving the visible beam shape to another layer.

Do not let these roles collapse into a single brightness slider. When the actor disappears against the glow, the useful correction might be reducing the ribbon's apparent width, moving the flare away from the face, shortening the exposure interval or changing the shot. Increasing environmental darkness to accommodate an overpowering effect changes the entire scene and may damage the approved presentation. Diagnose the particular layer and view first.

The authoring screenshot is valuable because the relationship can be inspected. A finished render often permits several plausible implementations. Here, one shown ribbon is visibly associated with a Beam. Preserve that limited conclusion. Claude should say what is evidenced and then propose the additional layers needed for the new task, rather than retroactively claiming that the entire reference used the proposed method.

## A useful isolation sequence

Prepare a future comparison using the same actor pose, camera, background and exposure settings. The first image contains the physical prop and ordinary scene lighting. The second adds the visible ribbon. The third adds the local illumination. The fourth adds the small source accent. Each step should answer a specific question about shape, integration or attention. Keep a final all-layers image, but do not approve it without retaining the isolated views.

Inspect a front view, an oblique view and the intended camera move. A still that shows the effect clearly from one side can conceal a weak orientation choice. If the beam is intended to remain on a world-space target after the hand withdraws, the isolation sequence must include that withdrawal. Otherwise a visually successful charge may reveal a false attachment relationship during recovery.

For an environmental light, a stable broad treatment may be acceptable. For a fast combat release, the same width and persistence can hide the opponent. Transfer the useful construction idea while reauthoring its duration, placement and hierarchy around the current gameplay camera. This is an original adaptation exercise; the source is a lighting tutorial, not evidence that its settings work in SMASH combat.

## Read the edit without inventing a cause

The 440-second image captures a property control during the demonstration. It cannot establish whether the preview has already responded to that interaction. Comparing it with a later image shows a changed appearance, but not a controlled one-variable experiment. Do not derive an exact settings recipe by guessing the missing steps. A reliable reproduction would need a continuous relevant passage, the saved object or an independently executed parameter test.

This distinction matters when training Claude's workflow. The model should collect enough evidence to justify the instruction it gives. A plausible explanation is a hypothesis until the authoring state and result can be connected. If the state remains ambiguous, preserve the observation and ask for a bounded reproduction later; do not fill the gap with confident property values.

## Acceptance exercise

For a proposed R6 cinematic, deliver a layer table with source attachment, visible primitive, environmental light, temporal envelope and cleanup owner. Include one shot where the performer remains readable beside the effect and one oblique check where the ribbon's spatial placement is exposed. Keep physical costume/prop modeling separate from ordinary nonmesh energy. Preserve the approved movement, hair rules and Theme089 interface.

Reject the candidate if its source drifts away from the intended hand, its illumination persists after the authored release, or its visual clarity depends on a single frozen camera. Reject a research report that calls a screenshot an executed implementation. This session adds a more precise reference analysis and an evaluation plan; it does not change the live game.

Related: [Visual index](INDEX.md), [Prior Forge gallery study](18%20Forge%20gallery%20ghosty%20-%20track%20the%20hand%20through%20the%20release.md), [Samples](session005-samples.json), [Readable hierarchy frame](Media/Session005/bones-440-full.png), [Reuse receipt](Records/bones-reuse005.json), [Engineering beam history](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP14%20Beam%20endpoint%20axes%20and%20trail%20history.md)
