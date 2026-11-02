---
title: ExternalEditorMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ExternalEditorMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExternalEditorMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ExternalEditorMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ExternalEditorMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether Roblox Studio opens scripts in the operating system's default
editor or in a user-selected external editor.


Controls whether Roblox Studio opens scripts in the operating system's default
editor or in a specific editor chosen by the user. Used by the
`ExternalEditorMode` property of [Studio](../classes/Studio.md). The default value is
[ExternalEditorMode.SystemDefault](ExternalEditorMode.md).

When set to [ExternalEditorMode.UserSelectedEditor](ExternalEditorMode.md), the
[Studio.ExternalEditorSelection](../classes/Studio.md) property becomes active and determines
which editor executable Studio launches.


## Items

### SystemDefault

Studio opens scripts using the operating system's default application for
the file type.


**Value:** 0

### UserSelectedEditor

Studio opens scripts using the external editor executable specified in
[Studio.ExternalEditorSelection](../classes/Studio.md).


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
