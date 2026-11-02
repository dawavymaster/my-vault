---
title: GuiService.PreferredTextSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiService/properties/GuiService.PreferredTextSize
owner: GuiService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiService.yaml
source_sha256: 581011d8695bc9b8bc85908f82313432abd58504462bbe128b41b7efac77269e
member_sha256: 93e704be82e3bc1f66d3e288d2d1b75d9015ced3e1c2c5dabbe9f5151336cfcf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiService.PreferredTextSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GuiService.PreferredTextSize: PreferredTextSize
```

Gets the player's preferred text size as an [PreferredTextSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md)
value.

Gets the player's preferred text size as an [PreferredTextSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md) value
of [Medium](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md) (default),
[Large](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md),
[Larger](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md), or
[Largest](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md). This property maps to the
**Text&nbsp;Size** setting available to players from the Roblox and
in‑game **Settings** menus, and it can be combined with
[Object.GetPropertyChangedSignal()](../Object/GetPropertyChangedSignal%20-%20method.md) to detect text size setting
changes for purposes of adjusting UI.

When working with UI elements, note the following behaviors:

- Text that is constrained to a minimum and/or maximum size through a
  [UITextSizeConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UITextSizeConstraint.md) will **not** shrink below or expand above
  the set
  [MinTextSize](../UITextSizeConstraint/MinTextSize%20-%20property.md)/[MaxTextSize](../UITextSizeConstraint/MaxTextSize%20-%20property.md),
  regardless of the player's text size setting.

- When [TextScaled](../TextLabel/TextScaled%20-%20property.md) is enabled for a
  [TextLabel](../TextLabel/TextScaled%20-%20property.md) or
  [TextButton](../TextButton/TextScaled%20-%20property.md), the element's text will
  **not** be scaled by the
  [PreferredTextSize](PreferredTextSize%20-%20property.md) value.

- UI elements with [AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) enabled
  will shrink/grow as
  [PreferredTextSize](PreferredTextSize%20-%20property.md)
  decreases/increases (element bounds will resize to fit the resized
  text).

- When [TextWrapped](../TextLabel/TextWrapped%20-%20property.md) is enabled for a
  [TextLabel](../TextLabel/TextWrapped%20-%20property.md) or
  [TextButton](../TextButton/TextWrapped%20-%20property.md), the element's text will wrap
  to additional lines as
  [PreferredTextSize](PreferredTextSize%20-%20property.md) increases, within
  limits of the element's absolute size.

- The results returned by [TextService:GetTextSize()](../TextService/GetTextSize%20-%20method.md) and
  [TextService:GetTextBoundsAsync()](../TextService/GetTextBoundsAsync%20-%20method.md) honor changes related to
  [PreferredTextSize](PreferredTextSize%20-%20property.md).

**Type:** `PreferredTextSize` — [PreferredTextSize](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredTextSize.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GuiService-PreferredTextSize"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiService#PreferredTextSize) · [Exact member record](../../../Records/Members/3ed38fe827f1c4b27c7b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
