---
title: ProceduralModel:WaitForGenerationAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProceduralModel/methods/ProceduralModel:WaitForGenerationAsync
owner: ProceduralModel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProceduralModel.yaml
source_sha256: 6adc3c89e3e483c92b269c57144e8e6afd6924f349671d1e892bcd405b7233f1
member_sha256: 8af30857505820f0f02dd4ad2155d2c0ef7f817f1f69561c09a4ecd7046fca10
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProceduralModel:WaitForGenerationAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proceduralmodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
ProceduralModel:WaitForGenerationAsync() -> boolean
```

Waits for generation to complete after making parameter changes.

Generation is scheduled to run as soon as possible after a parameter
changes, but not immediately. Use `WaitForGenerationAsync()` to wait for
generation to complete before parameters are changed.

This method errors if called on a [ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) that is not in
the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) because generation isn't performed for instances
without a parent.

This method returns `false` if the [ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) is removed from
the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) while generation is in progress, since this cancels
the operation.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

Was the generation successful?

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ProceduralModel-WaitForGenerationAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProceduralModel#WaitForGenerationAsync) · [Exact member record](../../../Records/Members/4772227b4570c3d0d58e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
