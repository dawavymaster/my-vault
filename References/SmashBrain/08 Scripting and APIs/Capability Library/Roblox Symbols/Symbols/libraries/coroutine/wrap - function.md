---
title: coroutine.wrap — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/coroutine/functions/coroutine.wrap
owner: coroutine
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/coroutine.yaml
source_sha256: 2bc211391a3c2202f2f559889849265267548e4359b94301af9688d55fce7e36
member_sha256: afeb36addfc4132e543501365943fb083a17a6f02381997faacf0e1b884decd5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# coroutine.wrap — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/coroutine.md) · [Owner symbol route](../../../Routes/Libraries.md#coroutine) · [Symbol home](../../../INDEX.md)

### Declaration

```text
coroutine.wrap(f: function) -> function
```

Creates a new coroutine and returns a function that, when called, resumes
the coroutine.

Creates a new coroutine, with body f. f must be a Luau function. Returns a
function that resumes the coroutine each time it is called. Any arguments
passed to the function behave as the extra arguments to resume. Returns
the same values returned by resume, except the first boolean. In case of
error, propagates the error.

### Parameters

**f** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Luau function to use as the coroutine body.

### Returns

**Result 1** — `function`

A wrapper function that resumes the coroutine each time it is called,
returning the yielded or returned values directly (without the boolean
status). Raises an error if the coroutine errors.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/coroutine#wrap) · [Exact member record](../../../Records/Members/512c51e3547e63819412.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
