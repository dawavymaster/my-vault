---
title: StatsItem — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StatsItem.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StatsItem.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StatsItem

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StatsItem.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A single performance metric.


A StatsItem is an internal measurement item that is created by the engine to
benchmark many of the backend components of Roblox. It cannot be created using
[Instance.new()](../datatypes/Instance.md), but its value can be read by plugins. They can be
found stored inside of the [Stats](Stats.md) service.


**Inherits:** [Instance](Instance.md)

**Descendants:** [RunningAverageItemDouble](RunningAverageItemDouble.md), [RunningAverageItemInt](RunningAverageItemInt.md), [RunningAverageTimeIntervalItem](RunningAverageTimeIntervalItem.md), [TotalCountTimeIntervalItem](TotalCountTimeIntervalItem.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Methods

### StatsItem:GetValue

Returns the StatsItem's value.


Returns the StatsItem's value.


**Returns**

- result (`double`): The numeric value of the stats item.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### StatsItem:GetValueString

Returns the StatsItem's value as a formatted string.


Returns the StatsItem's value as a formatted string.


**Returns**

- result (`string`): The value of the stats item formatted as a string.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
