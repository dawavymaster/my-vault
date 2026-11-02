---
title: UIShadow.Mode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIShadow/properties/UIShadow.Mode
owner: UIShadow
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIShadow.yaml
source_sha256: a4cd4bf4785f3c2a78f9420a644ecb4f3d66f83aa84b6fba78386b8f100df581
member_sha256: a95b80c357a2919057d2cbab76142502e857a4aec6c94348faf5c27d7a9fc608
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIShadow.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIShadow.Mode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIShadow.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uishadow) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UIShadow.Mode: ApplyShadowMode
```

Determines whether the `UIShadow` applies to the parent's shape or text.

Determines whether the shadow applies to the parent's shape or text.
Defaults to [ApplyShadowMode.Shape](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyShadowMode.md), which renders a shadow for the
parent's rectangular area.

[ApplyShadowMode.Text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyShadowMode.md) renders a shadow for text in a
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md), [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md), or [TextBox](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md). On other
classes, text mode renders no shadow.

[Shape](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyShadowMode.md) mode and
[Text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyShadowMode.md) mode shadows can coexist under the same
parent.

The following properties have no effect in text mode:

- [Spread](Spread%20-%20property.md)
- [Inset](Inset%20-%20property.md)
- [ShowBehindParent](ShowBehindParent%20-%20property.md)

**Type:** `ApplyShadowMode` — [ApplyShadowMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ApplyShadowMode.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIShadow.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIShadow#Mode) · [Exact member record](../../../Records/Members/e51c1c98a259b2c0539e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
