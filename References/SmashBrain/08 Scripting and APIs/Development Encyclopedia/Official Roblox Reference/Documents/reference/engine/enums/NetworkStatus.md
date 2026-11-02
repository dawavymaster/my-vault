---
title: NetworkStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/NetworkStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NetworkStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NetworkStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the device's current network reachability state as reported by
`ConnectivityService`.


Describes the device's current network reachability state as tracked by
`ConnectivityService`. The engine's connectivity subsystem monitors
platform-level network availability and updates the `NetworkStatus` property
with one of these values whenever the state changes.


## Items

### Unknown

The network connection state has not yet been determined or is unavailable
on the current platform.


**Value:** 0

### Connected

The device has an active network connection.


**Value:** 1

### Disconnected

The device does not currently have a network connection.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
