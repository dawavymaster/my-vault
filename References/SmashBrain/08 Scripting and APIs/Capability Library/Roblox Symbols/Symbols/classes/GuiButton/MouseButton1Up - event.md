---
title: GuiButton.MouseButton1Up — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiButton/events/GuiButton.MouseButton1Up
owner: GuiButton
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiButton.yaml
source_sha256: 1fae0c2cfe6022e3ee9481123ba03bc34f7136667f3b2a1890df7430deef89f7
member_sha256: c719f3b5c41d145f397954ab77f248e4caf049cea6f24e132431f57964bec6d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiButton.MouseButton1Up — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guibutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
GuiButton.MouseButton1Up(x: int, y: int)
```

Fires when the user releases their left mouse button off of the
[GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

This event fires when the user releases their left mouse button off of the
[GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

For an event requiring the user to press **and** release their left mouse
on a [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md) in order for the event to fire, consider using
[MouseButton1Click](MouseButton1Click%20-%20event.md).

### Parameters

**x** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The mouse's **X** screen coordinate in pixels.

**y** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The mouse's **Y** screen coordinate in pixels.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiButton#MouseButton1Up) · [Exact member record](../../../Records/Members/c066604a05f2f3c90fb3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
