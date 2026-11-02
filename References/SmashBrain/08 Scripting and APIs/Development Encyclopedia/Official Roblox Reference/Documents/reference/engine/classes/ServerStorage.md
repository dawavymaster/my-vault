---
title: ServerStorage — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ServerStorage.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServerStorage.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ServerStorage

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServerStorage.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container whose contents are only accessible on the server. Objects
descending from ServerStorage will not replicate to the client and will not be
accessible from [LocalScripts](LocalScript.md).


A container whose contents are only accessible on the server. Objects
descending from ServerStorage will not replicate to the client and will not be
accessible from [LocalScripts](LocalScript.md).

As ServerStorage is a service it can only be accessed using the
[DataModel.GetService](DataModel.md) method.

By storing large objects such as maps in ServerStorage until they are needed,
network traffic will not be used up transmitting these objects to the client
when they join the game.

[Scripts](Script.md) will not run when they are parented to ServerStorage,
although [ModuleScripts](ModuleScript.md) contained within can be accessed
and ran. It is recommended developers use [ServerScriptService](ServerScriptService.md) to hold
[Scripts](Script.md) they wish the server to execute.

Note that as the contents of ServerStorage can only be accessed by the server,
its contents will need to be parented elsewhere (such as [Workspace](https://create.roblox.com/docs/reference/engine/classes/Workspace.md%29)
before clients can access them. Developers who require a container that is
accessible by both the server and client are advised to use
[ReplicatedStorage](ReplicatedStorage.md) instead.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["ServerStorage-Maps"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
