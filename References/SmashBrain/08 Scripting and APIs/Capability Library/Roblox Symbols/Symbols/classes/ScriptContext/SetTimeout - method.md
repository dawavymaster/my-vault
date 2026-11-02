---
title: ScriptContext:SetTimeout — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptContext/methods/ScriptContext:SetTimeout
owner: ScriptContext
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptContext.yaml
source_sha256: 782d4dfaaf89b7ae2eba67e4d020456fe0f26a96701ae6edb8c8614ad6ecb9a9
member_sha256: 88bb02e1b2177c5f9a554e9fdf2e07d04d47e5b7f8bbbdc16c58494ec146c2c7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptContext:SetTimeout — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptContext.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptcontext) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptContext:SetTimeout(seconds: double) -> ()
```

Limits how long a script is allowed to run without yielding.

Sets the watchdog time limit that the engine applies to running scripts.
The value becomes the per-resumption execution budget: if a thread runs
for longer than `seconds` since it was last resumed without yielding, the
watchdog aborts it with the runtime error
`Script timeout: exhausted allowed execution time`.

The timeout defaults to `0`, which disables the watchdog so that scripts
may run without any time limit. Call this method with a positive value to
enable enforcement, or pass `0` to turn it back off.

### Parameters

**seconds** — `double`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The maximum time, in seconds, that a script may run between yields
before the watchdog interrupts it. A value of `0` disables the
timeout.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptContext.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptContext#SetTimeout) · [Exact member record](../../../Records/Members/953b2f7112b9e83379c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
