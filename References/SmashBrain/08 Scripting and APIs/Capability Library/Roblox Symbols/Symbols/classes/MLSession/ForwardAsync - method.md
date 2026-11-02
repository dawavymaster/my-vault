---
title: MLSession:ForwardAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MLSession/methods/MLSession:ForwardAsync
owner: MLSession
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MLSession.yaml
source_sha256: 944e68cc04872752a5d519c43dcab92e2eeb45532eb509c5cd98697b51cb60f9
member_sha256: 06bf0bebec4d8356bd3e595087e385473d4d3e798827c3dd9eaf92d3ddf16d40
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLSession.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MLSession:ForwardAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MLSession.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#mlsession) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
MLSession:ForwardAsync(data: Dictionary) -> Dictionary
```

Runs the session's model on the given input and asynchronously returns the
model's output.

Runs inference for the session's loaded model.

If the model declares a dynamic output dimension, the call errors. Calling
this method on a session with no valid loaded model also errors.

### Parameters

**data** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary mapping each of the model's input names to that input's
tensor, given as a nested array of numbers matching the input's shape.

### Returns

**Result 1** — `Dictionary`

A dictionary mapping each of the model's output names to that output's
tensor, given as a nested array of numbers matching the output's
shape.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MLSession.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MLSession#ForwardAsync) · [Exact member record](../../../Records/Members/3a52d05b8c450dfb5733.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
