---
title: HumanoidDisplayDistanceType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HumanoidDisplayDistanceType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidDisplayDistanceType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HumanoidDisplayDistanceType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidDisplayDistanceType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

HumanoidDisplayDistanceType determines how
[Humanoid.HealthDisplayDistance](../classes/Humanoid.md), and
[Humanoid.NameDisplayDistance](../classes/Humanoid.md) are used in determining whether a
players's name and health are visible to other players.


HumanoidDisplayDistanceType determines how
[Humanoid.HealthDisplayDistance](../classes/Humanoid.md), and
[Humanoid.NameDisplayDistance](../classes/Humanoid.md) are used in determining whether a
players's name and health are visible to other players.


## Items

### Viewer

A player selecting `Viewer` on their [Humanoid](../classes/Humanoid.md) will see the Name
and healthbar of other players if those other players are within the
distance settings set in the [Humanoid](../classes/Humanoid.md) selecting `Viewer` (this can
be thought of as the lowest priority, and will not be taken into account
if other players are selecting 'Subject' or 'None').


**Value:** 0

### Subject

A player selecting `Subject` on their [Humanoid](../classes/Humanoid.md) will allow other
players to see their Name and healthbar if those other players are within
the distance settings set in the [Humanoid](../classes/Humanoid.md) selecting `Subject`
(this can be thought of as the second highest priority).


**Value:** 1

### None

A player selecting `None` on their [Humanoid](../classes/Humanoid.md) will not have their
Name and healthbar displayed to other players under any circumstance (this
can be thought of as the highest priority).


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
