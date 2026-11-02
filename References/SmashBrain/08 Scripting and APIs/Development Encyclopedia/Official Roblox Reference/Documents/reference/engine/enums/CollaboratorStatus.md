---
title: CollaboratorStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CollaboratorStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CollaboratorStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CollaboratorStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CollaboratorStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current editing activity of a collaborator in a Team Create
session.


Describes the current editing activity of a collaborator in a Team Create
session. Stored on `Collaborator.Status` (defaults to
[CollaboratorStatus.None](https://create.roblox.com/docs/reference/engine/enums/CollaboratorStatus.md%29) and updated server-side via
`CollaboratorsService`. Do not set `Collaborator.Status` from client code;
call through `CollaboratorsService` so server-side access checks apply.


## Items

### None

The collaborator has no active editing context; this is the default
status.


**Value:** 0

### Editing3D

The collaborator is actively working in the 3D viewport.


**Value:** 1

### Scripting

The collaborator is editing a script that is replicated to the server.


**Value:** 2

### PrivateScripting

The collaborator is editing a script that is not replicated to the server
(a local or module script not visible server-side).


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
