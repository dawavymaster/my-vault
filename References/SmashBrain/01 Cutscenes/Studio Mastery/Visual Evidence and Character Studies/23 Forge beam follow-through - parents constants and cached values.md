---
title: Forge beam follow-through - parents constants and cached values
date: 2026-10-25
tags: [Forge, VFX, static-analysis, authoring, diagnosis]
evidence: pinned-public-source-reading
runtime_tested: false
---
# Forge beam follow-through - parents constants and cached values

## Extend the earlier question without claiming a live defect

The [previous beam trace](20%20Trace%20Forge%20beam%20parameters%20before%20correcting%20the%20preview.md) identified a constant-length branch and an attachment-space question in public Forge source. This pass read the upstream emitter dispatch, attribute access, schema and initialization files at the same pinned runtime commit. It also reopened the beam implementation and read the public documentation source. This narrows the research question; it does not reproduce a defect in the owner's installed plugin.

The public [emitter function](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/emitters.luau) clones attachments when a length-scale range differs from the default and parents those clones under the original attachment parents. The shown wrapper does not move both clones into one common coordinate frame. Its particle path also treats objects already in Workspace differently from objects requiring cloned ancestry. These are facts about the inspected functions, not a complete trace of every earlier authoring transformation.

The [attribute accessor](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/attributes.luau) consults an attribute cache before the instance's ordinary attributes. In its non-soft server path, a retrieved/default value can be written back. A direct Properties-panel inspection may therefore be incomplete evidence about which value the runtime used. No cached values or live instances were inspected in this campaign.

## Original diagnostic matrix

Start with the actual artistic failure: a constant-sized arc appears too short, a beam stretches after an actor turn, or a release trail follows the wrong parent. Write one sentence describing the expected visible relationship. Then select the smallest matrix that can distinguish likely explanations. Do not begin by changing several curves and calling the best-looking result a fix.

For the constant-size question, compare equal geometry-scale endpoints against a slightly varying range, with the texture inputs held stable. Compare again after changing only the texture-length start input. Preserve all inputs and the runtime identity in the receipt. This isolates the branch identified in the earlier source review without assuming that the editor produces those values in the same way.

For the parent-space question, compare two attachments under one transformed parent with two attachments under different transformed parents. The desired world endpoints should be equivalent before the effect begins. If the resulting shape differs, inspect the conversion path, clone ancestry and captured local transforms. A symmetric origin-centered test is a poor witness because incompatible spaces can accidentally yield matching numbers.

For the value-source question, compare the declared authoring values, the serialized values and the values retrieved during an authorized runtime observation. Keep cache state explicit. A screenshot showing an absent attribute does not establish that a default was used if a separate cache supplies it. Conversely, the existence of a cache mechanism does not prove it was active for the particular effect.

## Constant curves deserve their own witness

The inspected [beam implementation](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/effects/beam.luau) has different branches for changing and equal curve-size endpoints; the equal branches shown assign width fields. This is another static lead. A useful fixture would compare an authored constant curve-size override with a changing curve-size interval while recording the Beam's initial base curve values. If the base object already holds the intended constant, the visible result may differ from the simple suspicion suggested by the branch alone.

Treat this as a reason to obtain a controlled witness, not a reason to patch the public file immediately. The installed module may differ, the authoring path may prepopulate properties, or the effect may rely on a different path entirely. Keep the original reference and observed failure so any later correction can be evaluated against the actual goal.

## Inspection must not initialize the system

Static file reading is sufficient to inspect these questions. Loading a runtime only to list its exports can initialize caches, services or effect behavior depending on the module's contract and caller. The pinned [initialization file](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau) exposes explicit initialization and teardown paths and context checks. This study did not invoke them. Future implementation should inspect the installed source and approved test environment first.

Keep runtime version, plugin version and documentation identity separate. A web page describing a capability does not prove that an older local module implements it. A source file at public HEAD does not establish that the plugin's export button emits the same representation. Save exact file identities and observed runtime values so a future assistant can continue the investigation without guessing which generation of the tool is in use.

## Preserve the intended image during repair

Once a problem is reproduced in an authorized fixture, evaluate the correction from the intended shot and an oblique view. Check that the repaired endpoint relationship also preserves texture direction, curve silhouette and the source-to-target narrative. A geometry fix that creates a visible seam or wrong release direction still needs artistic review. A prettier result that only works at the world origin is not a robust correction.

For cutscenes, include actor recovery and cancellation. A beam that remains correct during the charge can reveal the parenting error only when the hand withdraws. The return to ordinary gameplay must leave no stale layer or value override. Those are proposed acceptance cases; this campaign has not executed the installed Forge effect or altered the live game.

## Compact Claude instruction

Report the visible failure, exact runtime identity, parent hierarchy and effective inputs before proposing a fix. Use the three matrices above to separate constant-branch behavior, coordinate conversion and cached-value ambiguity. Change one cause at a time in a disposable authorized test. Report source reading, numerical reasoning, runtime reproduction and final artistic approval as different evidence states. Do not claim that a static suspicion repairs the plugin or that a public implementation proves the owner's current behavior.

Related: [Visual index](INDEX.md), [Earlier source trace](20%20Trace%20Forge%20beam%20parameters%20before%20correcting%20the%20preview.md), [Source receipt](session005-forge-source-review.json), [Installed-runtime history](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20installed-runtime%20compatibility.md), [Geometry proposal](22%20Four%20cubic%20beams%20-%20a%20measured%20nonmesh%20ring%20proposal.md)
