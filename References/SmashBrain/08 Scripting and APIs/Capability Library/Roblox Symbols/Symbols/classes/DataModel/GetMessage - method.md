---
title: DataModel:GetMessage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DataModel/methods/DataModel:GetMessage
owner: DataModel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DataModel.yaml
source_sha256: 6ccd3a610059f42a9384fddbb5fb2daa45fc687c813f83d168b5e0343d5503a5
member_sha256: 5fda28bfe7c95b90885a195004b7686d52a11ab3f0d289b507b71ea2caaaf2d3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DataModel:GetMessage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#datamodel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [ServiceProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ServiceProvider.md).

### Declaration

```text
DataModel:GetMessage() -> string
```

**_[OBSOLETE]:_** This function will always return a blank string.

This function will always return a blank string. It was originally used to
set the message displayed on screen while the game was loading.

This system was phased out a very long time ago, and recently the APIs for
setting this message were removed.

### Deprecation notice

This item is deprecated since the system was phased out a very long time
ago, and recently the APIs for setting this message were removed.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DataModel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DataModel#GetMessage) · [Exact member record](../../../Records/Members/ec989ae9467d673b464b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
