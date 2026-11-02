---
title: CloseReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CloseReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CloseReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CloseReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CloseReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the reason for the experience server shutdown.


Specifies the reason for the experience server shutdown. This enum value is
the first parameter passed to functions bound by
[BindToClose()](../classes/DataModel.md).

The **DeveloperShutdown** value must always be passed to functions bound by
[BindToClose()](../classes/DataModel.md) when they're called in Studio.


## Items

### Unknown

The server shut down for an unknown reason.


**Value:** 0

### RobloxMaintenance

The server shut down for maintenance.


**Value:** 1

### DeveloperShutdown

The experience developer has shut down the server, or functions bound by
[BindToClose()](../classes/DataModel.md) have been called inside
Studio.


**Value:** 2

### DeveloperUpdate

The experience developer has migrated the server to a new place version.


**Value:** 3

### ServerEmpty

The last player has left and the experience is empty.


**Value:** 4

### OutOfMemory

The experience has hit the memory limit for the game server.


**Value:** 5

### Moderation

The server was shut down because the experience or place was taken down
for moderation.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
