---
title: TextLabel.TextScaled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextLabel/properties/TextLabel.TextScaled
owner: TextLabel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextLabel.yaml
source_sha256: 2591bdc586ffd70b3792fa6705e26b5a64867446d9a155fed0c4b8e78d468991
member_sha256: 5112c71f54c27f1d88591026d7b9984902b611edd43e67712bcc5df67198ea49
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextLabel.TextScaled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textlabel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiLabel.md).

### Declaration

```text
TextLabel.TextScaled: boolean
```

Changes whether text is resized to fit within the [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md).

This property determines whether text is scaled so that it fills the
label's entire space. When enabled, [TextSize](TextSize%20-%20property.md) is
ignored and [TextWrapped](TextWrapped%20-%20property.md) is automatically
enabled. This property is useful for rendering text elements within
[BillboardGuis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BillboardGui.md). When this property is used for
[on-screen UI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/on-screen-containers.md), it may be helpful to
use a [UITextSizeConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UITextSizeConstraint.md) to restrict the range of possible text
sizes.

##### Automatic Sizing

It's recommended that you avoid usage of
[TextScaled](TextScaled%20-%20property.md) and adjust UI to take advantage of
the [AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) property instead. Here
are the core differences between the two properties:

- [TextScaled](TextScaled%20-%20property.md) scales the content (text) to
  accommodate the UI. Without careful consideration, some text may become
  unreadable if scaled too small.

- [AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) resizes the UI to
  accommodate content while maintaining a consistent font size. For more
  information, see [here](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/size-modifiers.md).

Additionally, it's recommended that you avoid applying both
[AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) and
[TextScaled](TextScaled%20-%20property.md) and to the same [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md).
[AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) determines the maximum
amount of available space that a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) can use (in this case,
text), while [TextScaled](TextScaled%20-%20property.md) uses the available
space determined by [AutomaticSize](../GuiObject/AutomaticSize%20-%20property.md) to scale
the font size up to the maximum font size (100) if there are no size
constraints.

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
  "category": "Text",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextLabel#TextScaled) · [Exact member record](../../../Records/Members/d78a4b80796b92b5e1e5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
