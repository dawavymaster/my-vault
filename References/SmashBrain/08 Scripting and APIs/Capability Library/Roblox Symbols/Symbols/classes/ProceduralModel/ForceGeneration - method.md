---
title: ProceduralModel:ForceGeneration — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ProceduralModel/methods/ProceduralModel:ForceGeneration
owner: ProceduralModel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ProceduralModel.yaml
source_sha256: 6adc3c89e3e483c92b269c57144e8e6afd6924f349671d1e892bcd405b7233f1
member_sha256: 0a3e197679fce028c3772f7ee1bdf81b7dca8521041ce73773a38ba05e7ca9f9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ProceduralModel:ForceGeneration — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#proceduralmodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
ProceduralModel:ForceGeneration() -> boolean
```

Immediately runs any pending generation instead of waiting for the
scheduled regeneration.

Generation is normally scheduled soon after a parameter changes so work
can be deferred for performance. `ForceGeneration()` instead runs any
pending generation synchronously and returns whether the
[ProceduralModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ProceduralModel.md) is up to date.

If nothing is pending, returns `true` without regenerating. Otherwise runs
the generator to completion under a hard timeout, then returns `true` only
if the model is no longer waiting to regenerate and produced no
[GenerationError](GenerationError%20-%20property.md). On failure or
timeout, returns `false` and re-queues normal scheduled generation. Unlike
scheduled generation, a forced generation doesn't yield to preserve the
frame budget, so `parameters:Pause()` inside the generator returns without
pausing.

Throws if called from within a generator's `OnGenerate` function.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

Whether the `ProceduralModel` is up to date after the call: `true` if
generation completed successfully or nothing needed to be regenerated,
`false` otherwise.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProceduralModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ProceduralModel#ForceGeneration) · [Exact member record](../../../Records/Members/fe9f90aa03ab8c0cb87e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
