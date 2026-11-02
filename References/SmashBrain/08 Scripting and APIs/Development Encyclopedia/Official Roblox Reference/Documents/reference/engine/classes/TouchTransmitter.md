---
title: TouchTransmitter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TouchTransmitter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TouchTransmitter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TouchTransmitter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TouchTransmitter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An internal object used by networking and replication code to transmit
[BasePart.Touched](BasePart.md) and [BasePart.TouchEnded](BasePart.md) events.


An internal object used by networking and replication code to transmit
[BasePart.Touched](BasePart.md) and [BasePart.TouchEnded](BasePart.md) events.

The TouchTransmitter object named 'TouchInterest' is created and parented to a
[BasePart](BasePart.md) when the [BasePart.Touched](BasePart.md) or
[BasePart.TouchEnded](BasePart.md) events are listened (connected) to.

Removing the TouchTransmitter will prevent the touched events from working.
The TouchTransmitter object can also be removed exclusively on the client.
This will prevent collisions from models the client has network ownership of
(such as the player's character) from registering.

Note, in almost all circumstances developers should disconnect the connection
using [RBXScriptConnection:Disconnect()](../datatypes/RBXScriptConnection.md) method rather than removing
the TouchTransmitter. Otherwise the connection will not be cleaned up which
can cause performance issues over time.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
