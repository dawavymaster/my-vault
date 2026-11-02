---
title: ScriptDebuggerService:GetRootVariables — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDebuggerService/methods/ScriptDebuggerService:GetRootVariables
owner: ScriptDebuggerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
source_sha256: e5f331e7e5ff5311f43326b6220346a312bad423c96d8e0345c708fc823d73d5
member_sha256: b5c88e33c56b0bbfc05760bb17499887c592a1677c48dc35f60368a849b7d63d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDebuggerService:GetRootVariables — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDebuggerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdebuggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDebuggerService:GetRootVariables(frameId: int) -> List<ScriptVariable>
```

Returns the root variables (locals, upvalues, globals) for a stack frame.

Returns the root variables (locals, upvalues, globals) for the specified
stack frame. Each variable includes a `VariablesReference` field; if
greater than `0`, pass it to
[GetVariables()](GetVariables%20-%20method.md) to drill into
children.

Errors if `frameId` is invalid. Returns empty if the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) is
not stopped at a breakpoint or exception, or when stopped via
[Pause()](Pause%20-%20method.md).

### Parameters

**frameId** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The frame identifier from a debug stack frame `Id` field (see
[GetStackTrace()](GetStackTrace%20-%20method.md)).

### Returns

**Result 1** — `List<ScriptVariable>`

An array of script variable dictionaries, each containing the
following key-value pairs:

- `Name` — String value indicating the variable name or table key.
- `Value` — String representation of the value.
- `Type` — String indicating the Luau type (`"number"`, `"string"`,
  `"table"`, `"Instance"`, etc.).
- `Scope` — [ScriptVariableScope](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScriptVariableScope.md) value (children inherit
  parent's scope).
- `VariablesReference` — If greater than `0`, call
  [GetVariables()](GetVariables%20-%20method.md) with
  this to get children.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService#GetRootVariables) · [Exact member record](../../../Records/Members/40aaf4a143eb693e86de.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
