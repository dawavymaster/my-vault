---
title: AnalyticsCustomFieldKeys — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AnalyticsCustomFieldKeys.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsCustomFieldKeys.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnalyticsCustomFieldKeys

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AnalyticsCustomFieldKeys.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to form a dictionary of custom fields to provide breakdowns in
Roblox-provided charts.


Used to form a dictionary of custom fields to provide breakdowns in
Roblox-provided charts. For example:

```lua
local customFields = {
	[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = "value1",
	[Enum.AnalyticsCustomFieldKeys.CustomField02.Name] = "value2",
	[Enum.AnalyticsCustomFieldKeys.CustomField03.Name] = "value3",
}
```


## Items

### CustomField01

The first custom field key, used to provide a breakdown dimension in
Roblox-provided analytics charts.


**Value:** 0

### CustomField02

The second custom field key, used to provide a breakdown dimension in
Roblox-provided analytics charts.


**Value:** 1

### CustomField03

The third custom field key, used to provide a breakdown dimension in
Roblox-provided analytics charts.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
