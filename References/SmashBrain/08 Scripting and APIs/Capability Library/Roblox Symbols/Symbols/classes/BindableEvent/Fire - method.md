---
title: BindableEvent:Fire — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BindableEvent/methods/BindableEvent:Fire
owner: BindableEvent
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BindableEvent.yaml
source_sha256: ea18f3980218f8c85432c69268b07306195be8b55e6116211519319cee6f470d
member_sha256: c74a32cd5e570e1582c79ef8439986fe3e35e93177ca6413777aa7eab1fc4303
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableEvent.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BindableEvent:Fire — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#bindableevent) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BindableEvent:Fire(arguments: Tuple) -> ()
```

Fires the [BindableEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) which in turn fires the
[Event](Event%20-%20event.md) event.

Fires the [BindableEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md) which in turn fires the
[Event](Event%20-%20event.md) event. This method does not yield, even
if no script has connected to the event, and even if a connected function
yields.

Any type of Roblox object such as an [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md), [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md), or
others can be passed as a parameter to
[Fire()](Fire%20-%20method.md), as well as Luau types such as
numbers, strings, and booleans, although you should carefully explore the
[limitations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/bindable.md).

See [Bindable events and callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/bindable.md)
for code samples and further details on
[Fire()](Fire%20-%20method.md).

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to [Event](Event%20-%20event.md) events connected
to the same [BindableEvent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BindableEvent.md).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableEvent.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BindableEvent#Fire) · [Exact member record](../../../Records/Members/fd9f64dff92d30959ddf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
