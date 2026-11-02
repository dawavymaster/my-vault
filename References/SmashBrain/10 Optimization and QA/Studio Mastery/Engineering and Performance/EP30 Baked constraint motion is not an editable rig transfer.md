---
title: "EP30 Baked constraint motion is not an editable rig transfer"
date: 2026-10-25
tags: [smashbrain, engineering, blender, animation, evidence]
review_state: original-study-with-isolated-blender-execution
---

# EP30 Baked constraint motion is not an editable rig transfer

## What the background fixture actually proved

A moving parent and a world-space Copy Location constraint were evaluated in a disposable Blender scene. The constrained block’s raw parent-and-basis location differed from its evaluated location by 10.930691719957416 scene units at the selected check frame. The exported scene used sampling and baking options, and the reimported geometry matched declared integer-frame samples within approximately 0.000001019 units. The destination contained zero Blender constraints.

The installed glTF operator describes baking for object constraints and drivers and scene-mode animation as a baked scene. Those selected property descriptions were read in the installed addon, whose file hash and version are recorded in the [execution receipt](Tools/BlenderEvidence/session004-v3/results.json). This establishes the route’s exposed options. Actual execution supplies the stronger result: the evaluated location transferred at measured samples even though the editable constraint did not survive.

The fixture is a hierarchy of rigid meshes and empties. It is not a production R6 armature, an IK solver comparison, or a complete character rig. Its deliberately large raw/evaluated mismatch makes it useful for detecting an exporter that mistakenly reads authored local channels instead of the final evaluated transform. It does not establish that every constraint type bakes correctly.

## Original adaptation for a combat production pipeline

Separate an authoring rig contract from a delivery motion contract. An animator may use a target, constraint, driver or helper to hold a hand near a prop. A runtime can require only resulting joint transforms. Losing the helper can be acceptable for delivery and unacceptable for an editable source handoff. Asking only whether the file imported cannot distinguish these outcomes.

Before export, label which relationships must remain editable and which are intentionally flattened. A sword grip might be a runtime attachment, while a cinematic hand placement might be baked. A camera aim target may be an authoring convenience, while the destination camera is expected to consume evaluated world transforms. These choices must be explicit. Otherwise a later artist may move a prop and assume the baked hand will still follow it.

For SMASH, use the approved rigid blocky body and preserve its established locomotion. A diagnostic block hierarchy is a minimal witness, not a replacement character skeleton. A later R6-specific fixture should introduce the actual joint names, pivots and local conventions one at a time. First prove the evaluated parent chain. Then introduce the relevant armature or Motor6D mapping. Do not combine a new rig, new exporter, altered scale and changed animation in a single unexplained comparison.

## Practical comparison method

Capture raw channels and evaluated geometry as separate records at a known frame. Include parent motion and a nonidentity root so missing parent transforms cannot hide behind an origin-centered test. Export with an explicit selection and settings receipt. Start the destination from a clean disposable scene, import only the produced file, and compare declared samples without aligning the result to minimize error.

The fixture compares evaluated mesh vertices in world space. It therefore tests the visible consequence of the constraint and parent chain. It does not compare an exported object’s local coordinates with a source world coordinate, which would create a false failure. Conversely, looking only at local coordinates could miss a wrong root transform. Coordinate labels belong beside every captured quantity.

After import, inventory the representation as well as its motion. Zero constraints is a factual result here, not a generic failure. The handoff should say that editable constraint semantics were flattened. If editing the destination is part of the requirement, retain the original blend and a documented authoring route. A baked destination alone is insufficient evidence of an editable handoff.

## Failure signatures and acceptance

Fail a delivery comparison when evaluated world geometry diverges beyond the declared tolerance at relevant samples. Fail an editable-rig handoff when required relationships are absent, even if one preview looks identical. Flag a missing target, renamed object, unexpected scale or changed root as a distinct structural issue instead of silently substituting a nearby object.

The present result approves neither a combat animation nor a rig. It confirms one constrained object’s sampled motion through one installed route. Meaningful next tests include changing the parent, moving the target between samples, and evaluating a real approved pivot arrangement. They require new receipts; this study does not claim them completed.

## Claude task prompt

Describe the requested deliverable as editable source, baked motion, or both. Build a disposable witness with the actual kind of parent and constraint involved. Compare authored and evaluated quantities before export, then measured destination geometry after import. Report which helper relationships were flattened. Preserve the original source and do not call a successful bake a successful transfer of the authoring rig.

Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).

Related: [EP29 Matched roundtrips can conceal encoded time errors](EP29%20Matched%20roundtrips%20can%20conceal%20encoded%20time%20errors.md), [EP33 Evidence receipts and limits for destination animation](EP33%20Evidence%20receipts%20and%20limits%20for%20destination%20animation.md), [Batch index](INDEX.md).
