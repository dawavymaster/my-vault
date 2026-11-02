---
title: "Blender operator conversion review"
date: 2026-10-17
tags: [blender-operators, conversion-review]
evidence: conversion-checked-not-execution-tested
implementation: false
---

# Conversion review

Related: [Archive](INDEX.md) · [Method](METHOD.md) · [Audit](Records/audit.json)

This is the converter author's review, not an independent behavioral review of Blender. The automated audit compares every eligible card's identity, description and ordered parameter headings with the pinned raw snapshot, checks evidence fields and local links, and verifies copied Python source hashes. It also exercises eight representative rendering comparisons: action baking, object deletion, cube creation, translation, macro extrusion, glTF export, FBX import and opening a main file. None of these operators was executed or polled.

The author additionally read the resulting action-bake card, macro-extrusion card and object-delete card, then inspected the unresolved enum and source-attribution sections of the glTF card. The action entry correctly distinguishes no exposed keyword properties from no context requirements. The macro entry preserves its two pointer-property records and links to the actual related operator metadata. The delete entry preserves the global-delete and confirmation property defaults without claiming that an arbitrary invocation will display a dialog or be safe. The glTF entry visibly marks its dynamic export-format enum as unresolved rather than recommending the extracted empty value.

The first extraction read scalar defaults for enum flags. This produced native ambiguity warnings; the final extractor instead reads `default_flag` for flag enums and preserves nonmatching or empty-static-set cases as explicit limitations. The final raw snapshot, extractor, warning record and native log correspond to the corrected pass. There are 125 metadata limitations and 108 native warning lines; these are different counts because the structured checks also identify empty static choices without a native warning. Neither count is described as a crash or successful runtime validation.

The glTF provenance check initially rejected the installed file because its raw hash differed from the pinned upstream file. Inspection established that CRLF versus LF was the only difference. The source record retains both raw hashes and names the exact normalization. Original installed source bytes and Apache-2.0 notices are preserved; GPL license copies and the prior API provenance are retained separately. Most other installed Python declarations were not individually fetched upstream, and native C/C++ declarations were not individually mapped during this pass.

The conversion does not establish complete context predicates, undo semantics, valid combinations of arguments, export fidelity, file-system safety or actual visual output. A later authorized task must inspect relevant documentation/source and test its own concrete operation in an appropriate isolated scene. No standalone card is a ready-to-run script, and this archive does not grant permission to use operators on the live project.
