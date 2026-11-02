---
title: Blender and Eclipse handoff acceptance
date: 2026-10-24
tags: [animation-studio-methods, blender, eclipse, r6, interchange, validation]
status: original-proposed-exercise
implementation: false
---

# Blender and Eclipse handoff acceptance

Related: [Study index](INDEX.md) · [Ownership](01%20Transition%20ownership%20before%20curve%20polishing.md) · [Compatibility](03%20Entry%20and%20exit%20pose%20compatibility.md)

Evidence basis: [Roblox's Animation Editor documentation](https://create.roblox.com/docs/animation/editor), summarized in [SOURCES](SOURCES.md#roblox-animation-editor). The existing [Blender exchange source study](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Blender%20exchange%20and%20source%20limits.md) records an earlier static examination of a particular companion revision. Neither proves the installed bridge's current behavior. The handoff exercise below is original and unexecuted.

## Question this exercise answers

Does the action that arrives in the destination preserve the intention and measurable relationships of the source? A file importing successfully is only a transport result. Duration, joint identity, rest pose, grip, root convention, camera framing and event timing can change while the file still appears superficially correct.

Use Eclipse as the selected animation and camera authoring environment, with Blender where it adds a concrete modeling or interchange benefit. Verify actual installed versions and supported routes before using a companion. Do not invent an import API, assume a generic export format preserves every feature or install additional tools as part of this written research.

## Create a small acceptance witness

Build a deliberately short test scene before moving a complete cutscene. Include a neutral R6 pose, a planted support interval, a torso turn, a prop held at a known grip and a simple perspective camera if the route supports it. Choose three timestamped landmarks and a known displacement. Keep all authored values and file revisions in the handoff record.

The witness should expose common ambiguity rather than merely look attractive. Use an asymmetric prop or stance so an axis reversal is obvious. Include a rotation whose intended direction is unmistakable. Use a duration that makes a frame-rate mismatch easy to detect. The exact values are selected for the actual tools; they are not universal Roblox settings.

## Compare three boundaries

First compare source authoring with exported data or destination preview. If the first divergence appears here, inspect conversion, sampling, naming and rest transforms. Second compare destination preview with published or saved playback appropriate to the route. Third compare isolated playback with the actual game state when authorized. Different failures belong to different owners.

Keep units, axes and time conversion explicit. Do not add a manual quarter-turn or scale factor on top of a bridge that may already convert them. Compare the actual orientation and path, not only Euler-number differences. A rotation crossing a numeric boundary can be continuous, while a multi-turn spin can lose its intended winding even if its endpoints match.

## Worked handoff example

Suppose the source has a planted left foot and a hammer grip that remains stable, but the destination shows both drifting. If the whole scene is scaled differently, inspect conversion before editing the animation. If the foot is stable while the prop drifts, inspect the prop's parent and attachment offset. If both are correct in the destination preview but fail in game, investigate runtime ownership and transitions.

Do not fix an export mismatch by reshaping the source model unless the source itself is wrong. Preserve the original and corrected artifacts so the cause remains auditable. The handoff record should state what changed, which stage changed it and which comparison proved the repair.

## Authoring versus release boundaries

Saving an editable take, exporting it, publishing an animation and integrating it into a live ability are different outcomes. Verify permissions, ownership and the correct target before any future publishing action. A successful editor preview does not prove that the game references the intended published revision or that other players receive the same presentation.

Preserve current BZ1 grounded movement, unchanged fliers and the newest scoped combat exceptions. A handoff test should not silently replace locomotion, restore obsolete control rules or turn a cinematic prop into a new damage source. Keep protected systems listed alongside the witness results.

## Handoff prompt and acceptance

“Verify the installed route, then transfer only the small witness. Compare the three timestamps, support point, grip, root displacement, duration and camera. Identify the first boundary that changes the result. Correct that boundary before transferring the complete scene. Report import success separately from visual review and runtime validation.”

Fail when a tool reports success but the witness was never compared, when mismatches are corrected by unexplained offsets, or when a historical source revision is presented as installed-version evidence. Pass only the checks actually performed. This note includes no plugin operation, transfer, publication or runtime test.

## Useful connections

- [Plugin identity evidence](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Plugin%20identity%20and%20version%20evidence.md)
- [Eclipse cameras and export](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Eclipse%20cameras%20layers%20and%20export.md)
- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
