---
title: coroutine.close — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/coroutine/functions/coroutine.close
owner: coroutine
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/coroutine.yaml
source_sha256: 2bc211391a3c2202f2f559889849265267548e4359b94301af9688d55fce7e36
member_sha256: cd93902ae4fbc0113057f56c1b5d247c060d38fd090fc20e083cbff6f69cf832
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# coroutine.close — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/coroutine.md) · [Owner symbol route](../../../Routes/Libraries.md#coroutine) · [Symbol home](../../../INDEX.md)

### Declaration

```text
coroutine.close(co: thread) -> bool, Variant<string, void>
```

Closes and puts the provided coroutine in a dead state.

Closes and puts the provided coroutine in a dead state. This function
returns `true` unless the coroutine is in an error state, in which case it
returns `false` and the error message. A coroutine that is currently
running cannot be closed. A coroutine cannot be resumed after it is
closed.

### Parameters

**co** — `thread`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coroutine thread to close.

### Returns

**Result 1** — `bool`

`true` unless the coroutine being closed is in an error state.

**Result 2** — `Variant<string, void>` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The error message, if any.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/coroutine#close) · [Exact member record](../../../Records/Members/4066201e2160b7235cab.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
