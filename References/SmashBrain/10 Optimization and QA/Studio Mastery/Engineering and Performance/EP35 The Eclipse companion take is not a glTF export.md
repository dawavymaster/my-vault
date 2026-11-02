---
title: "EP35 The Eclipse companion take is not a glTF export"
date: 2026-10-25
tags: [smashbrain, engineering, eclipse, blender, optimization]
review_state: original-study-with-isolated-source-function-execution
---

# EP35 The Eclipse companion take is not a glTF export

## Exact source and executed route

The creator’s release tag v1.5.16 resolves to commit 7a55be9f5cd29d6279c1fd65e05ae5777ee18c41. This is the same commit used by the earlier directed-production investigation; the tag is not evidence of a new implementation. Its README still labels the companion 1.5.15. The current session read selected producer, authored-curve and interpolation bodies, then executed selected functions in a separate background Blender 4.4.3 process. No addon registration, connection server, credential, Studio session or Eclipse destination was used.

The [producer source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) creates a custom take containing sampled frames and curve records. Its sampling time conversion uses effective Blender rate, fps divided by fps_base. This differs from the installed glTF route examined in session004. A glTF finding must therefore not be pasted onto the companion as if both were one exporter.

The isolated witness produced real in-memory take dictionaries from actual Blender curves and evaluated cameras. It did not send them anywhere. Its sixteen assertions include expected detection of sampling and cache limitations, plus positive controls and cleanup checks. The report is a producer-stage result, not an installed-plugin compatibility certificate.

The separately inspected [Blender TakeWriter](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/receiver.py) consumes sampled frames and creates linear keys. That reverse-direction writer does not establish how the Eclipse destination consumes producer curve metadata. Its earlier isolated results belong to the [prior bridge experiment](../../../02%20R6%20Animation/Directed%20Production/Eclipse%20and%20Animation/03%20Measured%20Blender%20bridge%20checks%20and%20limits.md); this session did not rerun it or reinterpret it as an Eclipse-side test.

## Original pipeline decision

Give every handoff a route name and a destination claim. A modeling mesh exported through GLB, an armature description exported as JSON, a paired animation take, and a camera packet can have different rules even when they begin in Blender. Knowing that a file or payload exists is insufficient; the reader must know what consumes it and what behavior is expected there.

For an R6 cutscene, separate the character’s fixed physical structure from authoring controls, evaluated transforms, timing and runtime gameplay authority. A helper or parent can be useful in the editor without becoming a runtime joint. Do not invent knees for the rigid R6 body, replace approved locomotion, or route unrelated props through an animation synchronizer merely because the tool can serialize some transforms.

When comparing routes, retain the same diagnostic intent but adapt the measurement boundary. The glTF witness decodes binary seconds and reimports its own file. The companion witness inspects authored positions, sample frames and raw curve metadata. A later Eclipse-side test must inspect how that actual destination consumes those fields. The two tests are complementary, but neither substitutes for the missing destination operation.

## A useful acceptance packet

Record the source build, companion commit, selected object, explicit pairing, units, source rate/base and destination file rate. Then identify the deliverable: evaluated camera motion, a bone track, curve handles, an armature hierarchy or a mesh. Require a short representative witness before a long cinematic. Include the exact failure feature that matters, such as a held foot, rapid torso turn, parented camera or off-grid accent.

Preserve a positive control and a deliberately difficult case. In this session a midpoint pulse was detected by refinement, whereas an off-grid pulse was absent from sampled transforms. Both came from genuine Blender curves. The latter payload still contained its raw fractional key, so the destination could potentially recover information that the sampled stream omitted. Reporting only one field would overstate the result.

Keep transport and authoring evidence separate. A successful connection would prove reachability, not animation fidelity. A correct take dictionary proves neither that it was delivered nor that the recipient played it correctly. Conversely, an unavailable destination does not make source-function experiments worthless; it limits the claims they can support. Document that limit beside the result.

## Failure signatures and next checks

Stop treating repeated scale or ninety-degree adjustments as evidence of a solved exchange. They may compensate for the wrong route or frame convention. First identify the first boundary where evaluated motion diverges. Preserve the original source and compare a disposable candidate with declared times and coordinates. Do not change a production rig to satisfy an unexplained importer assumption.

The next meaningful integration step is a destination witness using the installed Eclipse interface and a duplicate project. It should verify the same samples, curve consumption, origin, FOV and final saved animation. That operation was not performed here. No live-game changes are needed to understand the current producer findings.

## Claude task prompt

Name the actual exchange route before using its documentation or prior evidence. Reuse the source-function findings only for the tested stage. Prepare a short, purposeful calibration take with current rigid R6 constraints, then require destination evidence before claiming interchange success. Preserve BZ1 Movement Pack 322, flying locomotion and current gameplay exceptions; do not confuse a technical exporter test with approval of animation quality.

Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).

Related: [EP29 Matched roundtrips can conceal encoded time errors](EP29%20Matched%20roundtrips%20can%20conceal%20encoded%20time%20errors.md), [EP36 Adaptive samples and surviving curve metadata](EP36%20Adaptive%20samples%20and%20surviving%20curve%20metadata.md), [EP40 Cooperative bake budgets and failure cleanup](EP40%20Cooperative%20bake%20budgets%20and%20failure%20cleanup.md), [Batch index](INDEX.md).
