---
title: "A 150 millisecond accent delay can split one action into two events"
date: 2026-10-16
tags: [vfx, directional, contact, offline-experiment]
status: offline-tested-runtime-untested
---

# A 150 millisecond accent delay can split one action into two events

The controlled comparison changes one temporal parameter: contactAccentOnset. The aligned variant uses 0.450 seconds, matching the declared arrival of the cyan tip. The delayed variant uses 0.600 seconds. Curve geometry, panel, camera framing, layer colors, widths, seed and fragment schedule remain fixed. This makes the comparison about the relationship between arrival and accent, rather than about a generally more elaborate effect. Both versions are retained, including the less coherent result, because the defect is the evidence the experiment was designed to expose.

An onset timestamp is not an instantly opaque flash. The gold accent has a 0.015-second rise and a 0.20-second lifetime. Its alpha is zero at the exact onset, rises shortly afterward, and then decays. Consequently, the aligned image at 0.450 seconds shows the cyan tip meeting the panel without a fully visible gold mark. At 0.475 the gold star is visible. The delay shifts that same envelope later without changing the star's fixed spatial shape. This detail matters when evaluating whether an authored cue is early or late: the first nonzero value, a recognizable mark and a peak are different events.

The matched samples expose the causal difference. By 0.525 seconds, the aligned variant has both a contact accent and the beginning of orange aftermath. The delayed version already has orange fragments but still lacks its gold accent. At 0.675 seconds the cyan primary has disappeared in both variants, while the delayed gold star remains visible. The parent reviewer independently described this as a second event rather than the immediate consequence of arrival. That judgment comes from direct still comparisons and the known cue table; no continuous playback or perceptual timing benchmark was conducted.

The result is not a universal rule that every impact flash must start at exactly the same time as the leading tip. A delayed secondary response could be intentional for a charging surface, a deferred detonation or a two-stage move. This experiment instead shows that the delayed variant changes the apparent event structure while the rest of the brief still describes one impulse. If two events were the intention, their ownership and gameplay meaning would need to be made explicit. A visual delay should not accidentally suggest a second damage event or another activation.

The light-background rows reveal a separate limitation. Gold and orange marks have weaker separation there, so even the better temporal ordering does not guarantee a clear contact read in all environments. No color correction was mixed into the timing test. The correct conclusion is therefore narrow: under this fixed composition, the aligned schedule better supports the intended single-event reading, while the late schedule visibly separates the response. The experiment provides inspectable timestamps and unchanged controls, not a claim that it established final timing, runtime synchronization or a universally superior impact design.

Evidence: [Matched dark and light rows](Artifacts/timing-comparison.png) · [Cue observations](Artifacts/timeline-evidence.json) · [Delayed parameters](Artifacts/spec-delayed.json)

Related: [Layer-isolated comparisons reveal what a timing revision changed](Layer-isolated%20comparisons%20reveal%20what%20a%20timing%20revision%20changed.md) · [Sparse flipbook cells can miss the event that justified the texture](Sparse%20flipbook%20cells%20can%20miss%20the%20event%20that%20justified%20the%20texture.md) · [Existing production context](../../../01%20Cutscenes/Cinematic%20Atlas/Cutscene%20performance%20exercises/Exercise%20-%20preserve%20contact%20while%20compressing%20a%20cinematic%20beat.md)
