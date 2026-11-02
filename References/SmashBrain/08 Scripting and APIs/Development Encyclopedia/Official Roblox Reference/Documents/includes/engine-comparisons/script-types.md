---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/engine-comparisons/script-types.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/script-types.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/engine-comparisons/script-types.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Roblox games support three different types of Luau scripts:

- **Client scripts**

  These scripts run on the client, and the server has no visibility into their behavior. For legacy reasons, these scripts can take the form of [LocalScripts](../../reference/engine/classes/LocalScript.md) or [Scripts](../../reference/engine/classes/Script.md) with a [RunContext](../../reference/engine/classes/BaseScript.md) value of [Client](../../reference/engine/enums/RunContext.md). Client scripts typically live in [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md), [StarterPlayerScripts](../../reference/engine/classes/StarterPlayerScripts.md), or [StarterCharacterScripts](../../reference/engine/classes/StarterCharacterScripts.md).

- **Server scripts**

  These scripts run on the server, and the client has no visibility into their behavior. Server scripts have a [RunContext](../../reference/engine/classes/BaseScript.md) value of [Server](../../reference/engine/enums/RunContext.md) and typically live in [ServerScriptService](../../reference/engine/classes/ServerScriptService.md), the contents of which are not replicated to the client.

- **Module scripts**

  These scripts are reusable pieces of code that return exactly one value, typically a function or table (or a table of functions). Rather than duplicating code in client and server scripts, use module scripts to share code and data between the two. Module scripts often live in [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md), but can live elsewhere if you want to share code between scripts on the same side of the client-server boundary.

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
