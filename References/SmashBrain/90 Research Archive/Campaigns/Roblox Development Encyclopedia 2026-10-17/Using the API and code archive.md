---
title: "Using the API and code archive"
tags: [workflow, api, luau, research]
date: 2026-10-17
status: research-not-live-implementation
---

# Using the API and code archive

## Start with the task and the actual environment

An API archive is most useful when it answers a concrete uncertainty. Begin with the object type, the intended behavior, the current rig or client/server context, and the property or event involved. Find the class or datatype page, then inspect its guide and related examples. A familiar name is insufficient: inherited members, deprecation, security, serialization and thread-safety metadata can change what a script may do. The imported archive preserves these fields so they remain visible beside the description.

The [class index](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Indexes/reference%20-%20engine%20-%20classes.md) is a complete class-file index for this repository snapshot. It is not a list of methods callable by every script. Read-only, not-scriptable, protected and deprecated entries are reference information. Do not generate code that writes a property simply because it appears in an example for a different context. In an authorized implementation task, inspect the actual Studio instance and capabilities before changing it.

## Separate reference, example and production recipe

The imported documents have `reviewed: false` and an upstream commit. Their code blocks were copied under the upstream code license and indexed, not executed. Some snippets intentionally omit setup, cleanup or validation to teach one concept. Others assume services, objects, plugins, paid features, beta flags or a rig family that this project does not use. Convert an example into a task-specific candidate by identifying inputs, ownership, side effects, cancellation, expected outputs and failure behavior.

The original [engineering recipes](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Engineering%20Recipes/INDEX.md) provide a different evidence level. A pure Luau helper can be tested in an offline runner without validating Roblox network replication or rendering. A Studio fixture can test engine semantics without proving artistic quality. A normal-speed visual review can establish motion readability under its recorded conditions without certifying every device. Keep these evidence states separate in delivery reports.

For R6, do not silently transplant current R15 migration guidance onto the classic rig. Read the actual joint types and character setup. Likewise, a screenshot of a convincing volumetric effect does not reveal whether its creator used particles, mesh surfaces or a custom shader. The animation and spatial VFX tracks pair source knowledge with explicit hypotheses and tests.

## Source freshness and reproducibility

The exact commit and source hashes make an old claim recoverable. When an API question depends on current platform behavior, compare the pinned snapshot with the official current page and record the difference. Do not overwrite a project conclusion merely because a new page uses similar terminology. Determine whether the documented change affects the same object, rig, client/server boundary or feature flag. If a forum answer conflicts with current documentation, preserve its date and context as a case study instead of promoting it to a universal rule.

Update the archive from a new pinned commit as a reviewed operation. Compare changed source paths and member metadata; do not append a second complete copy only to increase graph size. Keep original human-authored notes separate from generated reference pages so a refresh cannot overwrite project judgment. A conversion failure should retain the raw source and a clear rendering warning, not silently drop a member.

## Provenance, license and generated code

Each imported page names Roblox and the upstream contributors, links its pinned original and links retained licenses. Prose and code have different upstream licenses; preserve them when redistributing examples. Original helper modules must not be mislabeled as Roblox-authored. Conversely, imported examples must not be counted as new AI-authored implementations. Reference media linked by a guide remains external and unreviewed unless separately acquired and inspected.

When asking Claude to use the archive, request a small evidence packet: the relevant class/member, guide, dated forum case if needed, original project contract and actual test plan. Do not dump millions of words into one prompt or claim that possession of the archive makes every fact learned. Require the agent to identify the exact evidence that supports each implementation-sensitive choice.

Suggested authoring instruction: “Read the relevant imported API and guide, verify security/context/deprecation, and compare with the current project contract. Adapt the smallest example needed into an original candidate with explicit ownership, cleanup and failure behavior. Test only the claims the available environment can establish. Report passed, failed and unrun checks separately. Keep approved behavior unless this task authorizes changing it.”

Related: [Encyclopedia](INDEX.md) · [Reference home](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/INDEX.md) · [Attribution](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Attribution%20and%20licenses.md) · [Forum evaluation](DevForum%20coverage%20and%20evaluation.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

<!-- reference-library-links-20261017 -->
[Video reference routes and evidence](Reference%20Video%20Library/INDEX.md) · [1,492 attributed official code examples](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Code%20Examples/README.md) · [New motion and character expansion](../Motion%20Manga%20and%20Character%20Atlas%202026-10-17/INDEX.md)
<!-- /reference-library-links-20261017 -->
