---
title: NetworkOwnership — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/NetworkOwnership.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NetworkOwnership.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# NetworkOwnership

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/NetworkOwnership.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Defines how simulation authority is determined for the Network Ownership
Unit/Mechanism this part is attached to.


Defines how to determine which client has ownership of a part for a server
(network).


## Items

### Automatic

Network ownership is determined automatically by the server.


**Value:** 0

### Manual

Network ownership is set manually by the developer.


**Value:** 1

### OnContact

The first player to touch a part is given ownership of that part for the
server (network). Ownership will not change if another player touches that
part unless network ownership has been released by the owner.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
