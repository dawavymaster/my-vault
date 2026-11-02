---
title: SkateboardController.AxisChanged — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SkateboardController/events/SkateboardController.AxisChanged
owner: SkateboardController
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SkateboardController.yaml
source_sha256: 91b69834065dc7ab6c9da9eb25a8faef89f1cd6112d10f3084bfd18dfcfd4b40
member_sha256: 25ec65c219aee64f06e36451e45bca20e7ec2313d8a858e10e1ce1df4a31e166
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardController.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SkateboardController.AxisChanged — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SkateboardController.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#skateboardcontroller) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Controller](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Controller.md).

### Declaration

```text
SkateboardController.AxisChanged(axis: string)
```

Fired when any input state of the skateboard controller is updated.

Fired when any input state of the skateboard controller is updated. The
`axis` is fired with either `"Throttle"` if the throttle state of the
skateboard was updated or `"Steer"` if the steering state of the
skateboard was updated.

### Parameters

**axis** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A string, either `"Throttle"` or `"Steer"`, indicating which input
state of the skateboard controller changed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardController.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SkateboardController#AxisChanged) · [Exact member record](../../../Records/Members/cd326a5cf30b101ddb17.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
