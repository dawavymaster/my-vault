---
title: LocalScript — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LocalScript.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalScript.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LocalScript

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalScript.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that contains and runs Luau code on the client (player's device)
instead of the server.


A [LocalScript](LocalScript.md) is a Luau source container that runs its contents on the
client (player's device) instead of the server. It is used to access
client-only objects such as the player's [Camera](Camera.md).

For code run through [LocalScripts](LocalScript.md), the
[LocalPlayer](Players.md) property of the [Players](Players.md)
service will return the player whose client is running the script.

See [here](../../../projects/data-model.md#client) for a table of valid
container services from which [LocalScripts](LocalScript.md) will execute.


**Inherits:** [Script](Script.md)

**Memory Category:** Script

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
