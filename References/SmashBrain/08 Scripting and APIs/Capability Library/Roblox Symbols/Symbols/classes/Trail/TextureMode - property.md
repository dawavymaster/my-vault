---
title: Trail.TextureMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Trail/properties/Trail.TextureMode
owner: Trail
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Trail.yaml
source_sha256: ab793ac5eec5ddb20b1a08e4cdbd599e1a7d30146794c3064d2a37542ef161d9
member_sha256: e11f42f4836b40cd32f5fe105468ea8606071d5b83efa21ce32ad537c8321ceb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Trail.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Trail.TextureMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Trail.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#trail) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Trail.TextureMode: TextureMode
```

Determines the manner in which the [Texture](Texture%20-%20property.md) scales,
repeats, and moves along with the trail's attachments.

This property, alongside [TextureLength](TextureLength%20-%20property.md),
determines how a trail's [Texture](Texture%20-%20property.md) scales, repeats,
and moves along with the trail's attachments. Changing this property
immediately affects all existing and future trail segments.

#### Scale and Repetition

When **TextureMode** is set to [TextureMode.Wrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md) or
[TextureMode.Static](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md), the [TextureLength](TextureLength%20-%20property.md)
property sets the length of the texture as it repeats across the trail's
length.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Wrap-Static.png)


When **TextureMode** is set to [TextureMode.Stretch](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md), the texture
will repeat [TextureLength](TextureLength%20-%20property.md) times across the
trail's overall length.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/TextureMode/Stretch.png)


#### Movement

The **TextureMode** property also affects the **movement** of the trail's
texture as follows:

- If set to [TextureMode.Stretch](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md), the texture will stretch out based
  on the lifetime of the trail, and shrink inwards if the trail's
  attachments stop moving.

- If set to [TextureMode.Wrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md), the texture will be tiled as the
  length of the trail changes, but the textures will remain stationary
  relative to their attachments.

- If set to [TextureMode.Static](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md), the texture will be rolled out as
  the attachments move, and they will remain in place until their lifetime
  is met. This setting is ideal for trail textures that should appear
  "stamped" where rendered, such as paw prints or tire tracks.

**Type:** `TextureMode` — [TextureMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/TextureMode.md)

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Trail.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Trail#TextureMode) · [Exact member record](../../../Records/Members/e8a34f9df02e5f4d4dc8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
