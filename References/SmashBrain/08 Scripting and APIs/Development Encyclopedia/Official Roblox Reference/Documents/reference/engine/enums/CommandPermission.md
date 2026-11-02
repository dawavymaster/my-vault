---
title: CommandPermission — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CommandPermission.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CommandPermission.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CommandPermission

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CommandPermission.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the minimum security permission level required to invoke a Studio
command.


Specifies the minimum security permission level a Lua execution context must
hold to invoke a Studio command registered through the plugin command system.
[CommandPermission.Plugin](CommandPermission.md) is the standard permission for plugin scripts;
[CommandPermission.LocalUser](CommandPermission.md) is the higher-privilege level reserved for
IDE-only APIs.


## Items

### Plugin

The command is accessible to scripts running at the standard Plugin
security level.


**Value:** 0

### LocalUser

The command requires the LocalUser security level, granting access to
IDE-only APIs.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
