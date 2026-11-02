---
title: "Undoable authoring patches and stale selections"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "editor-tools"]
status: research-study
implementation_tested: false
---

# Undoable authoring patches and stale selections

## Production failure

A tool previews changing the selected effect's attachments. While the preview is visible, the user selects another character. Clicking Apply edits the new selection using the old preview. Another version edits the correct object but errors after changing half its attachments, then records Undo too late to recover. Neither failure is solved by making the button look more professional.

This exercise treats an authoring action as a reviewable patch against a known scene state. It applies to Studio plugins, Blender export helpers, and AI-driven editor tools, while respecting each application's different undo system. It does not install a plugin or change the live scene.

## Source evidence

[Roblox's plugin documentation](https://create.roblox.com/docs/studio/plugins) demonstrates selection-aware actions and recording changes with ChangeHistoryService. It notes that a plugin can have one active recording and that reloading does not automatically cancel it. The preview binding, conflict detection, and recovery protocol below are original engineering guidance.

## Original SMASH adaptation

Represent a proposed edit as a patch containing target identities, expected prior values, intended values, dependency revision, and scope. The preview should describe the exact targets rather than saying “current selection.” At Apply, re-resolve and compare those targets. If a target has disappeared, been replaced, or changed incompatibly, invalidate the preview and explain the conflict.

Selection is a user interface input, not a durable identity. Name is also insufficient when duplicate objects are legal. Use the tool's appropriate stable reference for the lifetime of the operation, and fail clearly if persistence across file reopening is unsupported. Do not pretend an in-memory instance handle remains meaningful after an unrelated scene load.

Validate the complete patch before starting mutations where possible. Check types, ranges, edit permissions, required descendants, and whether the requested operation is actually supported. Partition genuinely independent targets only when the UI explicitly offers partial application. A single button that claims to apply a coherent rig correction must not quietly leave half the rig on a new convention.

## Concrete exercise

Build an isolated fixture with three fake effect hierarchies: one valid, one missing an attachment, and one with the same display name but a different identity. Generate a preview for the valid hierarchy. Then change selection, rename it, modify an expected value, and delete a required child in separate trials. The tool should distinguish a harmless display rename from an actual conflict and must never redirect the patch to the duplicate by name.

Begin the application's supported change recording immediately before mutations, keep its identifier, and finish or cancel it on every terminal path. Do not assume an undo recording is a database transaction: verify what cancellation and failed operations do in the specific API. Maintain an explicit rollback plan for mutations that the recording does not cover. External files, uploads, and network requests need their own receipts and cannot be recovered by a scene Undo shortcut.

If the tool cannot begin recording, the operation should not proceed as though it were reversible. Report the actual condition and leave the scene intact. A previous unfinished recording needs deliberate recovery, not an endless sequence of new attempts. Plugin reload tests should check this case using isolated fixtures rather than a user's active production scene.

## Evidence and adversarial cases

Inject a failure after each individual mutation. Compare the resulting scene against the known starting state and expected patch state. Require the report to say whether recovery was automatic, undo-mediated, manual, or incomplete. A caught exception is not evidence that nothing changed.

Test re-entrant Apply clicks, a delayed preview computation returning after a newer preview, an object moved under a different parent, and a user edit to one property between preview and apply. For optimistic conflicts, preserve the user's newer edit; do not overwrite it because an older AI suggestion was waiting.

Capture a compact before/after manifest and hash any external outputs. Store the tool version and patch identifier with the receipt. A screenshot can show visual success, but it cannot prove that the correct target was edited or that Undo restores the right state. Conversely, a clean manifest cannot certify artistic quality. Both kinds of evidence have distinct jobs.

## Acceptance and Claude task prompt

A pass requires correct target identity, explicit stale-preview rejection, recoverable failure at every mutation boundary, and no untracked external side effects. The tool should make valid work easier without creating an invisible second editing history.

“Build a preview/apply contract for this authoring operation. State which identifiers survive selection changes and which do not. Demonstrate stale selection, partial failure, duplicate names, repeated Apply, and Undo recovery on isolated fixtures. Keep all live project files untouched until the patch is reviewable and its limitations are stated.”

Related: [Catalog identity](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md) · [Marker contract](08%20Animation%20marker%20contracts%20after%20clip%20revision.md) · [Index](INDEX.md).
