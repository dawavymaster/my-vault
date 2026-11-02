---
title: Eclipse reference playback is evidence rather than motion capture
tags: [eclipse, blender, reference, timing, provenance]
date: 2026-10-26
---
# Eclipse reference playback is evidence rather than motion capture

## What the creator recording shows

At the sampled reference section, the tutorial displays a video window and directs viewers to the Eclipse Video companion. Later samples show Blender preferences and a return to Studio during the rig-import demonstration. The description links both companion repositories. No companion was installed or operated here. [Tutorial](https://www.youtube.com/watch?v=kBKwmw2hcSk), [samples](Media/Session011/eclipse-reference-bridge011.jpg), [Blender companion](https://github.com/riftkuro/eclipse-blender).

## Original distinction

Putting a video beside a timeline helps comparison, but it does not turn the video into a solved animation. The camera may move, the performer may have a different rig, and important contact points may be hidden. The reference can guide intent and timing while leaving depth, support and destination mechanics uncertain.

Before using a clip, state its role. Is it a silhouette reference, a timing example, a prop-contact example, an effect hierarchy example or a camera transition? Choose a short relevant interval and identify what the assistant should learn from it. Do not ask the assistant to copy every visible feature when some features conflict with rigid R6 or current game rules.

## Keep three clocks distinct

Record source-video time, authored-timeline time and intended gameplay or cinematic time separately. A source interval can be offset or retimed for an original adaptation. The mapping should be explicit so a reviewer knows which source moment corresponds to which authored event. Merely placing two windows beside each other does not establish synchronization.

For a simple offset mapping, identify the source start and authored start. For a retimed interval, additionally record the duration relationship and any nonuniform timing changes. Do not infer exact source frame exposure from nominal seek targets. The current sample sheets use requested times and do not record decoded presentation timestamps.

## Rig transfer needs separate evidence

The companion repository and prior source studies establish a dedicated Eclipse–Blender path worth investigating. They do not prove that an arbitrary glTF export is an equivalent take or that the installed versions match the recorded demonstration. Preserve rig identity, units, axes, timing and supported animation representations in a future transfer packet.

Use a deliberately small test that exposes a meaningful relationship, such as the pivot fixture's interior drift. Compare the source evaluation, transferred representation and destination evaluation at matched times. If the take uses unsupported constraints or modifiers, retain that limitation rather than quietly flattening everything and claiming exact preservation.

## R6 interpretation and character identity

Adapt the action's purpose to the approved rigid body. A flexible reference may use wrist articulation, elbows, knees or cloth that the target does not have. Choose legal pose and camera alternatives while keeping the character's defining intention. Do not change the base body, catalog-hair rule or approved locomotion to make the reference easier to copy.

Reference fidelity is not synonymous with literal copying. A faithful adaptation can preserve the decision, force direction and readable consequence while changing joint-level execution. State those changes so later reviewers can distinguish intentional adaptation from an unnoticed error.

## Evidence record

Save the source URL, exact selected interval, review level, mapping decision and destination constraints with the take. Mark whether audio was listened to and whether continuous playback was reviewed. Here the tutorial was sampled at thirty-six nominal targets; its full thirteen minutes were not watched. The workflow is researched, while actual installed-tool execution and transfer validation remain open.

Related: [Existing companion distinction](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [Fractional frames](43%20A%20contact%20fix%20must%20survive%20fractional%20frames%20and%20transfer.md), [Selection contract](44%20Eclipse%20timeline%20operations%20need%20a%20selection%20contract.md).
