---
title: ReplicatedStorage — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ReplicatedStorage.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedStorage.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReplicatedStorage

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedStorage.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container service for objects that are replicated to all clients.


[ReplicatedStorage](ReplicatedStorage.md) is a general container service for objects that are
available to both the server and connected clients. It is ideal for
[ModuleScript](ModuleScript.md), [RemoteFunction](RemoteFunction.md), [RemoteEvent](RemoteEvent.md), and other
objects that are useful to both server-side [Scripts](Script.md) and
client-side [LocalScripts](LocalScript.md).

Objects parented to this service are fully replicated to clients, and normal
replication rules apply. Any changes that are made on the client persist but
aren't replicated to the server. Client changes may be overwritten if the
server does something that overwrites those changes.

Certain changes on the client, such as moving an object from the
[Workspace](Workspace.md) to [ReplicatedStorage](ReplicatedStorage.md), can lead to desynchronization
issues (for example, physics updates not being replicated to the object).

[LocalScripts](LocalScript.md) do not run when parented to this service,
even if they are [Enabled](BaseScript.md);
[LocalScripts](LocalScript.md) have various other locations where they
eventually run on a [Player](Player.md) client such as
[StarterPlayerScripts](StarterPlayerScripts.md), [StarterCharacterScripts](StarterCharacterScripts.md), or
[StarterGui](StarterGui.md).

Similarly, [Scripts](Script.md) do not run when parented to this service
unless you change their [RunContext](../enums/RunContext.md) property from the default value of
[Legacy](../enums/RunContext.md). Server [Scripts](Script.md) that run on
their own should be parented to [ServerScriptService](ServerScriptService.md) instead.

If a [ModuleScript](ModuleScript.md) within this service is required by any other script,
it runs as normal. Such modules typically house code that is shared by the
server and client.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
