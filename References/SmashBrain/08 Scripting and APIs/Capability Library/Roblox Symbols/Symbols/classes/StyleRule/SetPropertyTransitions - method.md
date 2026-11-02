---
title: StyleRule:SetPropertyTransitions — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StyleRule/methods/StyleRule:SetPropertyTransitions
owner: StyleRule
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StyleRule.yaml
source_sha256: d344792bdc508bb370ac1cc1aea63c47ed0886ae3871c01ccb434eb7d22b29cc
member_sha256: 1639f808624d5915dd3e2d10b62bd5f04635369af36c6bf6aa005a1b1fc9af54
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StyleRule:SetPropertyTransitions — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleRule.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stylerule) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [StyleBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleBase.md).

### Declaration

```text
StyleRule:SetPropertyTransitions(properties: Dictionary) -> ()
```

Lets you declare and set transitions for multiple properties of the
`StyleRule` at once.

Similar to
[SetPropertyTransition()](SetPropertyTransition%20-%20method.md) but lets
you declare and set transitions for multiple properties of the `StyleRule`
at once.

Calling this method **replaces** all existing transitions on the
`StyleRule` with the provided set. Each key should be a property name
(string) and each value should be a [TweenInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) or string token
defining the transition timing for that property. Passing `nil` as a value
for a key excludes that property from the resulting transitions.

The following [TweenInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) properties are used:

- [Time](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) &mdash; Duration of the transition in
  seconds.
- [EasingStyle](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) &mdash; The easing function
  used for interpolation.
- [EasingDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) &mdash; The
  direction of the easing function.
- [DelayTime](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) &mdash; Delay in seconds before
  the transition starts.

Note that the [RepeatCount](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) and
[Reverses](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) fields of [TweenInfo](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/TweenInfo.md) are
ignored, as style transitions cannot repeat or reverse automatically.

To set/update just one property transition on a `StyleRule`, see
[SetPropertyTransition()](SetPropertyTransition%20-%20method.md).

### Parameters

**properties** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Dictionary of property names to transition parameters.

### Returns

**Result 1** — `()`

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "StyleRule-SetPropertyTransitions",
  "StyleRule-SetPropertyTransitions-Tokens"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StyleRule#SetPropertyTransitions) · [Exact member record](../../../Records/Members/259b628ede67044bdbb5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
