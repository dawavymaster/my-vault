---
title: StyleRule:GetDefaultPropertyTransition — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StyleRule/methods/StyleRule:GetDefaultPropertyTransition
owner: StyleRule
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StyleRule.yaml
source_sha256: d344792bdc508bb370ac1cc1aea63c47ed0886ae3871c01ccb434eb7d22b29cc
member_sha256: 364d5839c16e800513ed1479537fb8777eea05a5f021cb2f09d655b47cfe8556
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StyleRule:GetDefaultPropertyTransition — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleRule.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stylerule) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [StyleBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleBase.md).

### Declaration

```text
StyleRule:GetDefaultPropertyTransition() -> Variant
```

Returns the default transition applied to all properties of the
`StyleRule` that don't have an explicit transition set.

Returns the default transition applied to all properties of the
`StyleRule` that don't have an explicit transition set. This is equivalent
to calling
[GetPropertyTransitions()](GetPropertyTransitions%20-%20method.md) and
reading the value at key `"*"`.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Variant`

The default transition as a [TweenInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) or string token, or
`nil` if no default transition is set.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StyleRule#GetDefaultPropertyTransition) · [Exact member record](../../../Records/Members/c3d48e37b5d3878d2733.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
