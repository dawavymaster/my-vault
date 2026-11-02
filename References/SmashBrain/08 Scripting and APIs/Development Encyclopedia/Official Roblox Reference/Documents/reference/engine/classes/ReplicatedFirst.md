---
title: ReplicatedFirst — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ReplicatedFirst.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedFirst.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ReplicatedFirst

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReplicatedFirst.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container whose contents are replicated to all clients (but not back to the
server) first before anything else.


`ReplicatedFirst` is a container whose contents are replicated to all clients
(but not back to the server) before anything else. It's most commonly used to
store [LocalScripts](LocalScript.md) and other elements that are essential
for the experience's start such as
[loading screens](../../../players/loading-screens.md).

For objects that do **not** need to be replicated before anything else, use
the [ReplicatedStorage](ReplicatedStorage.md) container instead.

There are some key considerations for running [LocalScripts](LocalScript.md)
in `ReplicatedFirst`:

- Since its contents replicate before anything else in the experience,
  [LocalScripts](LocalScript.md) running in `ReplicatedFirst` will need to
  wait for any objects they require to replicate using
  [Instance:WaitForChild()](Instance.md)
- Any objects that are to be used by a [LocalScript](LocalScript.md) in
  `ReplicatedFirst` should also be parented to `ReplicatedFirst`. Otherwise,
  they may replicate to the client late, yielding the script and negating the
  benefit of initial replication.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### ReplicatedFirst:RemoveDefaultLoadingScreen

Immediately removes the default Roblox loading screen.


Immediately removes the default Roblox loading screen. Note that if any
object has been placed in `ReplicatedFirst`, the default loading screen
will be removed after a few seconds regardless if this method has been
called or not.

You should **not** remove the default loading screen unless you want to
display your own. If you remove the default screen without a replacement,
players will be able to see geometry loading in the background.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#replicatedfirst) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
