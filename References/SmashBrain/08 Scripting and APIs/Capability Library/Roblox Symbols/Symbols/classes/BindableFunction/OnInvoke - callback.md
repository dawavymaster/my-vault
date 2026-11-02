---
title: BindableFunction.OnInvoke — callback
tags:
- roblox-symbol
- imported-reference
- callback
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BindableFunction/callbacks/BindableFunction.OnInvoke
owner: BindableFunction
namespace: classes
kind: callbacks
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BindableFunction.yaml
source_sha256: b67d11d8c293b019835d596a48299f0d8f7fc9e429474b61fb9f50cca75a0cfe
member_sha256: eed310ff768c9cdaacbc87da4ea709de04f1e869ccba3fec62ca15b1d195d7f2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BindableFunction.OnInvoke — callback

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bindablefunction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BindableFunction.OnInvoke(arguments: Tuple) -> Tuple
```

Callback for when the [BindableFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) is invoked with
[Invoke()](Invoke%20-%20method.md).

This callback is called when the [BindableFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableFunction.md) is invoked with
[Invoke()](Invoke%20-%20method.md). It can be set multiple times
but cannot be called directly. Invocations will yield until this callback
is found and, if it is never set, the script that invoked it will not
resume execution.

See [Bindable events and callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/bindable.md)
for code samples and further details on
[OnInvoke](OnInvoke%20-%20callback.md).

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The parameters sent through
[Invoke()](Invoke%20-%20method.md).

### Returns

**Result 1** — `Tuple`

Values returned by the callback function.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [],
  "writeCapabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BindableFunction#OnInvoke) · [Exact member record](../../../Records/Members/b49ccd6c748e99eaa73c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
