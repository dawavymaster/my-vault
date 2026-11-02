---
title: Attachment:GetConstraints — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Attachment/methods/Attachment:GetConstraints
owner: Attachment
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Attachment.yaml
source_sha256: 3b9c7bc4a32bf5344663373c75ac2393c0464c86f4e9acae1b1945ab246eb49b
member_sha256: 93628332678441fdbb34a54f4a88e1f47693bb5e0f3652619162186e8e800ddb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Attachment:GetConstraints — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Attachment.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#attachment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Attachment:GetConstraints() -> List<Constraint>
```

Returns a list of [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) connected to the
attachment.

Returns a list of [Constraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) that use this attachment
as either [Attachment0](../Constraint/Attachment0%20-%20property.md) or
[Attachment1](../Constraint/Attachment1%20-%20property.md). The returned array is a
snapshot at the time of the call; subsequent changes to constraint
connections are not reflected in a previously returned array.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `List<Constraint>` — [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md)

An array of [Constraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Constraint.md) objects that are connected to this
attachment.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Attachment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Attachment#GetConstraints) · [Exact member record](../../../Records/Members/a6adc39777b6a65ec08a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
