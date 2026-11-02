---
title: coroutine.status — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/coroutine/functions/coroutine.status
owner: coroutine
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/coroutine.yaml
source_sha256: 2bc211391a3c2202f2f559889849265267548e4359b94301af9688d55fce7e36
member_sha256: c392ddff99f18883a6d5bcea5f90bbdd50dd21b5b9fa4c3f32cc6d3096399643
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# coroutine.status — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/coroutine.md) · [Owner symbol route](../../../Routes/Libraries.md#coroutine) · [Symbol home](../../../INDEX.md)

### Declaration

```text
coroutine.status(co: thread) -> string
```

Returns the status of coroutine co as a string.

Returns the status of coroutine co, as a string: 'running', if the
coroutine is running (that is, it called status); 'suspended', if the
coroutine is suspended in a call to yield, or if it has not started
running yet; 'normal' if the coroutine is active but not running (that is,
it has resumed another coroutine); and 'dead' if the coroutine has
finished its body function, or if it has stopped with an error.

### Parameters

**co** — `thread`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coroutine thread to query.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

One of `"running"`, `"suspended"`, `"normal"`, or `"dead"`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/coroutine#status) · [Exact member record](../../../Records/Members/d19b84fb958fedd55b12.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
