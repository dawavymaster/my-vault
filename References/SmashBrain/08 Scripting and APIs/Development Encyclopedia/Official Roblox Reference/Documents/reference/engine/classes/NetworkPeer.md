---
title: NetworkPeer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/NetworkPeer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkPeer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkPeer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkPeer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The `NetworkPeer` object is the most basic class of the network objects.


The `NetworkPeer` object is the most basic class of the network objects.


**Inherits:** [Instance](Instance.md)

**Descendants:** [NetworkClient](NetworkClient.md), [NetworkServer](NetworkServer.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Methods

### NetworkPeer:SetOutgoingKBPSLimit

Sets the maximum outgoing bandwidth that Roblox can use.


Sets the maximum outgoing bandwidth (in 1,000 bits/second) that Roblox can
use.


**Code Samples:** ["NetworkPeer-SetOutgoingKBPSLimit1"]

**Parameters**

- limit (`int`): The maximum outgoing bandwidth, in kilobits per second (1,000
bits/second). The value is clamped to the range `10`–`10,000`; a value
of `0` or less removes the limit entirely.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#networkpeer) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
