---
title: coroutine.create — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/coroutine/functions/coroutine.create
owner: coroutine
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/coroutine.yaml
source_sha256: 2bc211391a3c2202f2f559889849265267548e4359b94301af9688d55fce7e36
member_sha256: 207d672fa87e439871614e01015ccceb791f94a5c694c15955e5faefb9cfddd2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# coroutine.create — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/coroutine.md) · [Owner symbol route](../../../Routes/Libraries.md#coroutine) · [Symbol home](../../../INDEX.md)

### Declaration

```text
coroutine.create(f: function) -> thread
```

Creates a new coroutine, with body f. f must be a Luau function.

Creates a new coroutine with body `f`, which must be a Luau function, and
returns it as a `thread`. The returned coroutine starts in the `suspended`
state and does not begin executing until [coroutine.resume()](resume%20-%20function.md) is
called on it. The arguments passed to the first
[coroutine.resume()](resume%20-%20function.md) call are forwarded as the arguments to `f`.

### Parameters

**f** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Luau function to use as the coroutine body.

### Returns

**Result 1** — `thread`

A new coroutine in the suspended state, ready to be resumed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/coroutine#create) · [Exact member record](../../../Records/Members/9d7c56963709d5044ece.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
