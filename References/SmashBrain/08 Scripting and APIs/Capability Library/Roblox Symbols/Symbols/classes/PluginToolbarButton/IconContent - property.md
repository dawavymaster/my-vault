---
title: PluginToolbarButton.IconContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginToolbarButton/properties/PluginToolbarButton.IconContent
owner: PluginToolbarButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginToolbarButton.yaml
source_sha256: 8b7c6a9c8ea90ffae36eef550289bb4be0f36ec3038af85d87e86d7e0d868456
member_sha256: 704bd8385f04c6e2e07617c504124faae73554cb8d737296d82ced46281a5d57
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginToolbarButton.IconContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginToolbarButton.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugintoolbarbutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginToolbarButton.IconContent: Content
```

The content of the image used as the button's icon in the toolbar. Only
supports asset URIs.

This property sets the image content displayed as the button's icon in the
plugin toolbar. When this property is not set, the button instead displays
the text label provided when calling [PluginToolbar:CreateButton()](../PluginToolbar/CreateButton%20-%20method.md).
Only asset URIs are supported for this property.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginToolbarButton#IconContent) · [Exact member record](../../../Records/Members/0b2e14c4a152984e89af.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
