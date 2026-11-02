---
title: StyleDerive — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleDerive.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleDerive.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleDerive

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleDerive.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

When parented to a [StyleSheet](StyleSheet.md), references another [StyleSheet](StyleSheet.md)
from which the parent inherits [StyleRules](StyleRule.md) and token
definitions.


When parented to a [StyleSheet](StyleSheet.md), references another [StyleSheet](StyleSheet.md)
from which the parent inherits [StyleRules](StyleRule.md) and token
definitions. Multiple `StyleDerive` instances can exist under a
[StyleSheet](StyleSheet.md) and you can order them by
[Priority](StyleDerive.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Gui

## Properties

### StyleDerive.Priority

A number that determines how style properties inherited through this
`StyleDerive` apply relative to the same properties inherited through
other `StyleDerives`.


A number that determines how style properties inherited through this
`StyleDerive` apply relative to the same properties inherited through
other `StyleDerives`. Higher priority takes precedence over lower; for
example, if a `StyleDerive` with a priority of `10` points to a sheet
`StyleSheetA`, its [StyleRules](StyleRule.md) and tokens will take
precedence over the same [StyleRules](StyleRule.md) and tokens inherited
through lower-priority `StyleDerives`.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### StyleDerive.StyleSheet

The [StyleSheet](StyleSheet.md) from which the parent [StyleSheet](StyleSheet.md) inherits
[StyleRules](StyleRule.md) and token definitions.


The [StyleSheet](StyleSheet.md) from which the parent [StyleSheet](StyleSheet.md) inherits
[StyleRules](StyleRule.md) and token definitions.


**Type:** StyleSheet

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#stylederive) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
