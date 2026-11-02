---
title: "EP33 Evidence receipts and limits for destination animation"
date: 2026-10-25
tags: [smashbrain, engineering, blender, animation, evidence]
review_state: original-study-with-isolated-blender-execution
---

# EP33 Evidence receipts and limits for destination animation

## Executed evidence has a deliberately narrow claim

The session produced three source blend files, three GLB deliveries and three destination blend files in a disposable background Blender process. Each case includes a source and destination half-frame render and a JSON comparison. The accepted diagnostic run is v3; its twelve assertions include detection of known failures, not twelve approvals of animation quality. The earlier v2 result remains available with eleven of twelve expectations satisfied and the unexpected nonpulse subframe discrepancy exposed.

The [execution receipt](Tools/BlenderEvidence/session004-v3/results.json) records Blender 4.4.3, build 802179c51ccc, the exact executable, fixture hash, relevant installed source hashes, observed times and assertion details. Exported GLBs identify Khronos glTF Blender I/O 4.4.56 and have individual content hashes. This is evidence about a specific run. It cannot certify installed Eclipse behavior because Eclipse was never operated.

## Original comparison design

The fixture compares world-space evaluated vertex sets per named mesh using a symmetric nearest-point distance. This tolerates duplicated vertices introduced by representation changes while still exposing movement of the rigid geometry. A missing named mesh fails correspondence instead of being replaced by an arbitrary nearby object. The method is appropriate for these small rigid blocks and intentionally avoids pretending that source and destination vertex indices must remain identical.

That metric has important limits. It does not prove topology, UVs, materials, normals, skin weights, deformation quality or matching vertex identity. Symmetric shapes can also hide a rotation when their geometry occupies the same positions. A cube alone cannot establish an orientation convention for every axis. The animated hierarchy, asymmetric arrangement and off-center controls improve this fixture, but they do not eliminate every ambiguity. A later orientation-specific fixture should use an unmistakably asymmetric landmark and a separate basis-vector check.

The tolerance is expressed in scene units because this fixture did not establish a Roblox studs conversion. Calling the result a submillimeter error would invent a physical unit contract. A production handoff must document scale and then choose a tolerance relevant to the rig, camera and contact. A large distant effect and a close hand-to-prop interaction need different evidence even when both use rigid parts.

## Retaining failures is part of the method

The initial v1 attempt stopped after saving a source file during render setup. Its console failure was not retained, so the exact exception is not asserted. It has no completed comparison receipt and is not counted as a successful run. The setup was revised to handle an absent world in the empty scene by creating an evidence world only in the disposable scene. The v2 run then completed all cases but rejected the assumption that every nonpulse subframe would match tightly. Its script and results are retained so the change in expectations is inspectable.

The v3 revision does not lower the error tolerance until the baseline passes. It replaces an unsupported prediction with a specific contrast: baseline nonpulse subframe disagreement is present, while the denser control reduces it by more than one thousand times. The baseline remains visibly and numerically imperfect. This distinction matters when an agent writes tests after seeing a result: the revised assertion must describe an honest diagnostic outcome, not disguise a failed delivery as correct.

## Review and production gates

Three stills were actually viewed. They show the baseline magenta pulse displaced from its source position and the dense control matching the intended sampled position. The renders are Workbench diagnostics with a fixed orthographic evidence camera. They are not final lighting, an anime combat showcase or a useful aesthetic target. No continuous viewing, audio review, GPU benchmark or multiplayer check occurred.

A production acceptance packet should add the evidence missing for its claim. Artistic motion needs intended-speed playback, readable silhouette, support behavior and direction. Runtime transfer needs the real destination importer and rig conventions. Performance needs device captures and comparable scenarios. Network fidelity needs attacker and observer evidence. Keeping these gates separate lets a good mathematical test remain useful without being oversold.

For SMASH, preserve BZ1 Movement Pack 322, flying locomotion, Theme089/Inked Steel and rigid R6. The small witness is a diagnostic tool for transfer errors; it is not permission to replace an approved animation or remodel a body. E-RIDE is outside this campaign.

## Claude task prompt

Attach a receipt to every animation-transfer claim: exact source and delivery identities, application/build, exporter settings, time and coordinate contracts, evaluated samples, failed controls and review modes. Distinguish diagnostic success from asset approval. Keep failed artifacts when they explain a corrected assumption. State what was actually rendered, watched and tested, and route unverified artistic or runtime questions to the next bounded evidence task instead of claiming universal compatibility.

Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).

Related: [EP30 Baked constraint motion is not an editable rig transfer](EP30%20Baked%20constraint%20motion%20is%20not%20an%20editable%20rig%20transfer.md), [EP31 Integer frame agreement misses subframe accents](EP31%20Integer%20frame%20agreement%20misses%20subframe%20accents.md), [EP11 Diagnostic traces with honest coverage](EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [Batch index](INDEX.md).
