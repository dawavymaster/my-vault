---
title: BindableFunction:Invoke — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BindableFunction/methods/BindableFunction:Invoke
owner: BindableFunction
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BindableFunction.yaml
source_sha256: b67d11d8c293b019835d596a48299f0d8f7fc9e429474b61fb9f50cca75a0cfe
member_sha256: 0b976ddca1f1c36ba590605967ca7bd7617475eef396fcb2e030e6cfe1913d21
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BindableFunction:Invoke — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bindablefunction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BindableFunction:Invoke(arguments: Tuple) -> Tuple
```

Invokes the [BindableFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) which in turn calls the
[OnInvoke](OnInvoke%20-%20callback.md) callback, returning any values
returned by the callback.

Invokes the [BindableFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) which in turn calls the
[OnInvoke](OnInvoke%20-%20callback.md) callback, returning any values
returned by the callback. Invocations yield until the corresponding
callback is found, and if the callback was never set, the script that
invokes it will not resume execution.

Any type of Roblox object such as an [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md), [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md), or
others can be passed as a parameter to
[Invoke()](Invoke%20-%20method.md), as well as Luau types such as
numbers, strings, and booleans, although you should carefully explore the
[limitations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/bindable.md).

Only one function can be bound to
[Invoke()](Invoke%20-%20method.md) at a time. If you assign
multiple functions, only the last one assigned will be used.

See [Bindable events and callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/bindable.md)
for code samples and further details on
[Invoke()](Invoke%20-%20method.md).

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to the [OnInvoke](OnInvoke%20-%20callback.md)
callback.

### Returns

**Result 1** — `Tuple`

Values returned from the [OnInvoke](OnInvoke%20-%20callback.md)
callback.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BindableFunction#Invoke) · [Exact member record](../../../Records/Members/707838161149df4f3d3e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
