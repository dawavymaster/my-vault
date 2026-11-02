---
title: DraftsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DraftsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraftsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DraftsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DraftsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A Studio service that manages script drafts in a Team Create session with
collaborative editing enabled.


`DraftsService` backs the collaborative editing "drafts" workflow in a Team
Create session. When collaborative editing is enabled, a collaborator's
changes to a [Script](Script.md), [LocalScript](LocalScript.md), or [ModuleScript](ModuleScript.md) are
kept as a local _draft_ rather than being applied to the shared session copy
immediately, and a draft must be committed before other collaborators receive
it.

The service exposes the operations behind Studio's Drafts interface.
`GetDrafts()` enumerates the current drafts, `GetDraftStatus()` reports a
draft's status, and `GetEditors()` lists the collaborators editing a given
script. `CommitEdits()` and `DiscardEdits()` publish or drop changes;
`RestoreScripts()` and `UpdateToLatestVersion()` reconcile local drafts with
the server; and `ShowDiffsAgainstBase()` and `ShowDiffsAgainstServer()` open
diff views. Events including `DraftAdded`, `DraftRemoved`,
`DraftStatusChanged`, and `EditorsListChanged` fire as drafts and their
editors change.

`DraftsService` is a Studio-only service; retrieve it with
`game:GetService("DraftsService")`.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
