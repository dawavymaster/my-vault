---
title: ScriptDebuggerService:AddBreakpoint — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDebuggerService/methods/ScriptDebuggerService:AddBreakpoint
owner: ScriptDebuggerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
source_sha256: e5f331e7e5ff5311f43326b6220346a312bad423c96d8e0345c708fc823d73d5
member_sha256: 2e033d29c620d8f0ae2c48e26ccaa69ec528ae4098b488f408cb87074bc8657e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDebuggerService:AddBreakpoint — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDebuggerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdebuggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDebuggerService:AddBreakpoint(scriptInstance: LuaSourceContainer, breakpoint: Dictionary) -> ScriptBreakpointResult
```

Adds a breakpoint to a script. If a breakpoint already exists on the same
script and line, its data is replaced.

Adds a breakpoint to the specified script. If a breakpoint already exists
on the same script and line, its data is replaced with the new
configuration.

Errors if the script instance or breakpoint argument is invalid.

### Parameters

**scriptInstance** — `LuaSourceContainer` — [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [LuaSourceContainer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LuaSourceContainer.md) to place the breakpoint on.

**breakpoint** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Dictionary describing the breakpoint configuration through the
following key-value pairs:

- `Line` — Required 1-based line number.
- `Enabled` — Optional boolean whether the breakpoint is active.
  Default is `true`.
- `Condition` — Optional string indicating the Luau expression which
  must be truthy to pause, for example `"health < 10"`.
- `LogMessage` — Optional string message logged when the breakpoint is
  hit. This string is parsed as a comma-separated list of Luau
  expressions, evaluated in the breakpoint's scope, and concatenated
  [LuaGlobals.print()](../../globals/Luau%20globals/print%20-%20function.md)‑style with spaces between segments.
  String literals are quoted; bare identifiers reference live values.
  For example, `"'count is', count"` produces output like
  `count is 7`.
- `ContinueExecution` — If `true`, the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) does not
  pause when the breakpoint is hit. Default is `false`.

### Returns

**Result 1** — `ScriptBreakpointResult`

Dictionary indicating whether the breakpoint was placed successfully
and on which line. Includes the following key-value pairs:

- `Verified` — Boolean value indicating whether the breakpoint was
  placed successfully.
- `Line` — The line number the breakpoint was placed on.
- `Message` — Optional explanation if `Verified` is `false`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService#AddBreakpoint) · [Exact member record](../../../Records/Members/5025497b311a707ba76e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
