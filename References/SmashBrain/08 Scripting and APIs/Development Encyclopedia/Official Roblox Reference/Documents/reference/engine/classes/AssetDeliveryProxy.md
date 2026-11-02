---
title: AssetDeliveryProxy — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AssetDeliveryProxy.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetDeliveryProxy.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetDeliveryProxy

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetDeliveryProxy.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Runs a local HTTP server that serves assets to real devices.


Internal service for remote asset delivery; not intended for game scripts. It
backs the remote hot-reload workflow: [IncrementalPatchBuilder](IncrementalPatchBuilder.md) builds a
signed patch and this proxy serves it, along with any overridden assets, over
HTTP to the connected device. The server runs on its own thread and is
controlled through [AssetDeliveryProxy.StartServer](AssetDeliveryProxy.md),
[AssetDeliveryProxy.Interface](AssetDeliveryProxy.md), and [AssetDeliveryProxy.Port](AssetDeliveryProxy.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### AssetDeliveryProxy.Interface

The network interface address that the asset-delivery HTTP server binds
to.


Sets the local network interface (address) that the proxy's HTTP server
binds to when it starts. Defaults to an empty string. Assigning a value
schedules the server to restart, but a new interface only takes effect
while the server is running — that is, once
[AssetDeliveryProxy.StartServer](AssetDeliveryProxy.md) is `true` (it defaults to `false`).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### AssetDeliveryProxy.Port

The TCP port that the asset-delivery HTTP server listens on.


The TCP port the proxy's HTTP server listens on. Defaults to `0`, which
tells the server to pick an available port automatically. While the server
is running, reading this property returns the port actually in use rather
than the configured value. A new port only takes effect when the server
(re)starts via [AssetDeliveryProxy.StartServer](AssetDeliveryProxy.md) (defaults to
`false`).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

### AssetDeliveryProxy.StartServer

Controls whether the asset-delivery HTTP server is running.


Controls whether the proxy's HTTP server is running. Setting it to `true`
schedules the server to start; setting it to `false` stops it. Defaults to
`false`, so the server is off until you enable it. Because the server only
(re)starts while this is `true`, changes to
[AssetDeliveryProxy.Interface](AssetDeliveryProxy.md) and [AssetDeliveryProxy.Port](AssetDeliveryProxy.md)
take effect only when this property is `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#assetdeliveryproxy) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
