---
title: UIListLayout.HorizontalFlex — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIListLayout/properties/UIListLayout.HorizontalFlex
owner: UIListLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIListLayout.yaml
source_sha256: 543da6746fae4c3ca04fc1c68619d91e01283566eb495dc62c29a09a7b36c8a0
member_sha256: 9ae2220a31991511a23f010efe651c090af3215ded5d0e33ffd37865f9fc30e9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIListLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIListLayout.HorizontalFlex — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uilistlayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIListLayout.HorizontalFlex: UIFlexAlignment
```

Controls how to distribute extra horizontal space.

When the list layout's [FillDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) is
set to [FillDirection.Horizontal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FillDirection.md), the
[HorizontalFlex](HorizontalFlex%20-%20property.md) property specifies how
to distribute extra horizontal space in the parent container.

<table size="small">
  <thead>
    <tr>
      <th>Setting</th>
      <th>Sibling Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Enum.UIFlexAlignment.None|None</code></td>
      <td>No flex behavior; siblings maintain their defined width.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.Fill|Fill</code></td>
      <td>Siblings resize horizontally to fill the entire parent container, overriding their defined width. The number of siblings in a row remain unchanged; for example, if three siblings fit horizontally within the container's width under the <code>Enum.UIFlexAlignment.None|None</code> setting, those three siblings will resize to fill the entire width.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceAround|SpaceAround</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added on both sides of each sibling.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceBetween|SpaceBetween</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added <b>between</b> siblings, but no additional space is added <b>around</b> siblings.</td>
    </tr>
    <tr>
      <td><code>Enum.UIFlexAlignment.SpaceEvenly|SpaceEvenly</code></td>
      <td>Siblings maintain their defined width. Equal spacing is added both <b>between</b> and <b>around</b> siblings.</td>
    </tr>
  </tbody>
</table>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Options.png)


##### Cross-Direction Behavior

In **vertical** list layouts
([FillDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) set to
[FillDirection.Vertical](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FillDirection.md)), the
[HorizontalFlex](HorizontalFlex%20-%20property.md) property specifies how
to distribute the siblings across the **horizontal cross‑direction**. In
such layouts, a setting of [UIFlexAlignment.Fill](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIFlexAlignment.md) makes the siblings
fill the entire horizontal space while vertical spacing adheres to
[VerticalFlex](VerticalFlex%20-%20property.md).


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/UIListLayout/HorizontalFlex-Cross-Direction.png)


##### AutomaticSize Interaction

If [GuiObject.AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) is enabled for a child of the
[UIListLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) in the
[FillDirection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md), it is interpreted as
"automatic flex basis" and it defines the size of the [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md)
from which it can grow or shrink.

If [GuiObject.AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) is enabled for a child of the
[UIListLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) in the **cross‑direction**, it is interpreted as
"automatic cross size" and it defines the minimum size needed to contain
all the child's content in the cross‑direction.

**Type:** `UIFlexAlignment` — [UIFlexAlignment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UIFlexAlignment.md)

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
  "category": "Alignment",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIListLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIListLayout#HorizontalFlex) · [Exact member record](../../../Records/Members/a543cbd0d5ad044fbc12.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
