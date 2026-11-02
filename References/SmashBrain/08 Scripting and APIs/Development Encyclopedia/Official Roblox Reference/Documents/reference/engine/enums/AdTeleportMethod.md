---
title: AdTeleportMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AdTeleportMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdTeleportMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdTeleportMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdTeleportMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the method by which a player teleports during an immersive ad portal
flow.


Describes the user-initiated method by which a player teleports during an
immersive ad portal flow, distinguishing forward travel to the advertiser's
experience from a return to the publisher's experience.


## Items

### Undefined

Default uninitialized sentinel value indicating that no teleport method
has been determined yet.


**Value:** 0

### PortalForward

The player teleported forward to the advertiser's destination experience
by walking into an [AdPortal](../classes/AdPortal.md).


**Value:** 1

### InGameMenuBackButton

The player initiated a return teleport to the publisher's experience by
pressing the back button in the in-game menu.


**Value:** 2

### UIBackButton

The player initiated a return teleport to the publisher's experience by
pressing a back button rendered in the ad destination's UI overlay.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
