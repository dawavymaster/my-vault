---
title: UITextSizeConstraint.MinTextSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UITextSizeConstraint/properties/UITextSizeConstraint.MinTextSize
owner: UITextSizeConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UITextSizeConstraint.yaml
source_sha256: 285c13a63e9783d8230debe1828d9c2fa9b3a70d9c39d986a899c2cdeeb5354a
member_sha256: c94a47dce87b6844932d23cc9b58a089b9c59b84419bae17d98b2d8e8ec70ec4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UITextSizeConstraint.MinTextSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UITextSizeConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uitextsizeconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIConstraint.md).

### Declaration

```text
UITextSizeConstraint.MinTextSize: int
```

The smallest size in pixels the font is allowed to be.

This property indicated the smallest size in pixels the font is allowed to
be. This value defaults to 1 pixel and must be set less than or equal to
[UITextSizeConstraint.MaxTextSize](MaxTextSize%20-%20property.md).

If the affected [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) has its
[TextScaled](../TextLabel/TextScaled%20-%20property.md) property set to true the text size
constrained by this property will scale dynamically with the container's
size. It will scale downwards with the GuiObject's size until the min size
is reached, at which point it will stay constant if the UI element
continues to shrink.

**Type:** `int`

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
  "category": "Behavior",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UITextSizeConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UITextSizeConstraint#MinTextSize) · [Exact member record](../../../Records/Members/a30005964a5e4ac435b5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
