---
title: DraftStatusCode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DraftStatusCode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DraftStatusCode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DraftStatusCode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DraftStatusCode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the state of a script draft tracked by [DraftsService](../classes/DraftsService.md).


State of a script draft from `GetDraftStatus` and from `CommitStatusChanged` /
`UpdateStatusChanged`. See individual items for in-sync, outdated, committed,
and removed-script outcomes.


## Items

### OK

The draft is in sync with the server's base version and has no blocking
conflicts.


**Value:** 0

### DraftOutdated

The server version of the script has advanced beyond the base version used
when the draft was created, so the draft must be updated before it can be
committed.


**Value:** 1

### ScriptRemoved

The script referenced by the draft no longer exists in the data model.


**Value:** 2

### DraftCommitted

The draft was successfully committed to the server and removed from the
local sandbox.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
