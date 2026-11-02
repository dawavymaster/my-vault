---
title: StyleBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/StyleBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# StyleBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for [StyleSheet](StyleSheet.md) and [StyleRule](StyleRule.md).


The base class for [StyleSheet](StyleSheet.md) and [StyleRule](StyleRule.md). Holds a list of
child [StyleRules](StyleRule.md), as well as token definitions which are
stored as [attributes](../../../studio/properties.md#instance-attributes).


**Inherits:** [Instance](Instance.md)

**Descendants:** [StyleRule](StyleRule.md), [StyleSheet](StyleSheet.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Gui

## Methods

### StyleBase:GetStyleRules

Returns an array of associated [StyleRules](StyleRule.md).


Returns an array of associated [StyleRules](StyleRule.md).


**Returns**

- result (`List<StyleRule>`): Array of [StyleRules](StyleRule.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleBase:InsertStyleRule

Inserts a new [StyleRule](StyleRule.md) into the array of rules.


Inserts a new [StyleRule](StyleRule.md) into the array of rules so that its
[Priority](StyleRule.md) is greater than all previous
[StyleRules](StyleRule.md). If `priority` is specified, sets the new
rule's [Priority](StyleRule.md) to the specified value.


**Parameters**

- rule (`StyleRule`): The [StyleRule](StyleRule.md) to insert.


- priority (`int?`): The number to set the rule's [Priority](StyleRule.md) to.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### StyleBase:SetStyleRules

Similar to [InsertStyleRule()](StyleBase.md) but lets
you declare and set multiple [StyleRules](StyleRule.md) at once.


Similar to [InsertStyleRule()](StyleBase.md) but lets
you declare and set multiple [StyleRules](StyleRule.md) at once.


**Code Samples:** ["StyleBase-SetStyleRules"]

**Parameters**

- rules (`Instances`): Array of [StyleRules](StyleRule.md) to set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

## Events

### StyleBase.StyleRulesChanged

Fires when one or more [StyleRules](StyleRule.md) is explicitly changed
on the connected [StyleSheet](StyleSheet.md) or [StyleRule](StyleRule.md).


Fires when one or more [StyleRules](StyleRule.md) is explicitly changed
on the connected [StyleSheet](StyleSheet.md) or [StyleRule](StyleRule.md), for example when
[InsertStyleRule()](StyleBase.md) is called.


**Security:** None

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#stylebase) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
