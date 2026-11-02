---
title: PluginToolbarButton:SetActive — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginToolbarButton/methods/PluginToolbarButton:SetActive
owner: PluginToolbarButton
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginToolbarButton.yaml
source_sha256: 8b7c6a9c8ea90ffae36eef550289bb4be0f36ec3038af85d87e86d7e0d868456
member_sha256: 385df073e73ce61862064f4d36990f844b399e134a4d1265c8d34817a8ef2d7c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginToolbarButton:SetActive — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginToolbarButton.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugintoolbarbutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginToolbarButton:SetActive(active: boolean) -> ()
```

Sets the state of the plugin button.

This method can be used to manually set the active state of the plugin
button.

When the [Enabled](Enabled%20-%20property.md) property is toggled
back on, the button will either revert to the last state set by this
method or default to inactive if this method hasn't been used previously.

### Parameters

**active** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Whether to set the button to its active, pressed state (`true`) or its
inactive state (`false`).

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginToolbarButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginToolbarButton#SetActive) · [Exact member record](../../../Records/Members/b704126d5afea810b0c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
