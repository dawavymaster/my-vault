---
title: DefaultScriptSyncFileType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DefaultScriptSyncFileType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DefaultScriptSyncFileType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DefaultScriptSyncFileType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DefaultScriptSyncFileType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the file extension used when Studio's script sync feature saves
script instances to the filesystem.


Specifies whether Studio writes synced script files with a `.lua` or `.luau`
extension when using the file sync (external editor) workflow. The active
value is read from [Studio.DefaultScriptSyncFileType](../classes/Studio.md). Defaults to
[DefaultScriptSyncFileType.Luau](DefaultScriptSyncFileType.md).


## Items

### Lua

Script files are synced to the filesystem with a `.lua` extension.


**Value:** 0

### Luau

Script files are synced to the filesystem with a `.luau` extension.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
