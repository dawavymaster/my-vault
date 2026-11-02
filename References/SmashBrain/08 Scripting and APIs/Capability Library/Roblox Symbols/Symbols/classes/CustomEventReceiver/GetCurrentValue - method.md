---
title: CustomEventReceiver:GetCurrentValue — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CustomEventReceiver/methods/CustomEventReceiver:GetCurrentValue
owner: CustomEventReceiver
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CustomEventReceiver.yaml
source_sha256: e310eb18110b3080800e9564fe5bad84d4c71ba6d03ba6c6f2379ea014408a2b
member_sha256: 92fe04205f8b265bf210179b288e7f3e3cf4fa2bec7b1c9e4478cdeebabe8a32
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEventReceiver.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CustomEventReceiver:GetCurrentValue — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CustomEventReceiver.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#customeventreceiver) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

[CustomEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CustomEvent.md) have been superseded by
[BindableEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) and should not be used in new work.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CustomEventReceiver:GetCurrentValue() -> float
```

Returns the current value of the receiver's
[CustomEventReceiver.Source](Source%20-%20property.md) property.

This function returns the current value of the receiver's
[CustomEventReceiver.Source](Source%20-%20property.md) property.

### Deprecation notice

[CustomEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CustomEvent.md) have been superseded by
[BindableEvents](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) and should not be used in new work.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEventReceiver.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CustomEventReceiver#GetCurrentValue) · [Exact member record](../../../Records/Members/e47d6a40540908b4e2bc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
