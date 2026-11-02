---
title: FunctionalTest:Pass — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/FunctionalTest/methods/FunctionalTest:Pass
owner: FunctionalTest
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/FunctionalTest.yaml
source_sha256: 8f44f64f1278d140bec43be3836dcf28b17b081f772feeaae57ddb83e245bbce
member_sha256: 384c49a689fab21eb04b2afe714985adc2a29f7bee9465363252e3c58a693f0d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FunctionalTest.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FunctionalTest:Pass — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FunctionalTest.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#functionaltest) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

FunctionalTest has been deprecated, developers are advised to use
[TestService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TestService.md) instead.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
FunctionalTest:Pass(message: string) -> ()
```

Records a successful test result and signals test completion.

Records a successful test result and signals test completion. Same
behavior as [FunctionalTest:Passed()](Passed%20-%20method.md).

### Deprecation notice

FunctionalTest has been deprecated, developers are advised to use
[TestService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TestService.md) instead.

### Parameters

**message** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `()`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FunctionalTest.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/FunctionalTest#Pass) · [Exact member record](../../../Records/Members/5f7c52701f31fa4ba6e2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
