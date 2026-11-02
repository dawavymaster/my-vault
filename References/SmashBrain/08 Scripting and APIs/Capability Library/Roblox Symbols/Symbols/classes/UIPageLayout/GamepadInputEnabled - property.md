---
title: UIPageLayout.GamepadInputEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIPageLayout/properties/UIPageLayout.GamepadInputEnabled
owner: UIPageLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIPageLayout.yaml
source_sha256: e56a0c574c6c8519c3a8527ef8de18e5aef0c1224d6ea214ab0f63421f489034
member_sha256: 2f7c108c92d34bb8d91b577fd5b78a92d3c6772ecf5e037831f8a05982c84f88
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIPageLayout.GamepadInputEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIPageLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uipagelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIPageLayout.GamepadInputEnabled: boolean
```

Controls the overrides of `NextSelection{Up, Down, Left, Right}`. Defaults
to true.

When set to true, the layout overrides sibling
[GuiObject.NextSelectionLeft](../GuiObject/NextSelectionLeft%20-%20property.md) and
[GuiObject.NextSelectionRight](../GuiObject/NextSelectionRight%20-%20property.md) (for horizontal fill direction) or
[GuiObject.NextSelectionUp](../GuiObject/NextSelectionUp%20-%20property.md) and [GuiObject.NextSelectionDown](../GuiObject/NextSelectionDown%20-%20property.md)
(for vertical fill direction) so that gamepad directional navigation moves
between pages. Additionally, the L1 and R1 bumper buttons advance to the
previous and next page respectively. When false, gamepad input does not
interact with the layout. Defaults to `true`.

**Type:** `boolean`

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
  "category": "Input",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout#GamepadInputEnabled) · [Exact member record](../../../Records/Members/827b54b9f9d3b6c03c85.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
