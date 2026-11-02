---
title: TextBox.ContentText — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextBox/properties/TextBox.ContentText
owner: TextBox
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextBox.yaml
source_sha256: e6397a7a79a5c19b410e14132381523c7414d30522977899c982816ad457e842
member_sha256: 3d8a2edfe05d0ee7f413d14f50d39d29730264e32bf12c050849c16ca8b6ef37
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextBox.ContentText — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbox) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md).

### Declaration

```text
TextBox.ContentText: string
```

A copy of [TextBox.Text](Text%20-%20property.md) that contains exactly what is being
rendered by the [TextBox](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md).

This property provides a copy of [Text](Text%20-%20property.md) that contains
exactly what is being rendered by the [TextBox](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextBox.md). This is useful for
eliminating style tags used for [rich text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/rich-text.md)
markup; for example, when [RichText](RichText%20-%20property.md) is enabled,
the [ContentText](ContentText%20-%20property.md) property shows the text as it
appears to the user.

<table>
    <thead>
        <tr>
            <th>RichText</th>
            <th>Text</th>
            <th>ContentText</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>false</code></td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
        </tr>
        <tr>
            <td><code>true</code></td>
            <td>&lt;b&gt;Hello,&lt;br/&gt; world!&lt;/b&gt;</td>
            <td>Hello,
 world!</td>
        </tr>
    </tbody>
  </table>

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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
  "category": "Text",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextBox.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextBox#ContentText) · [Exact member record](../../../Records/Members/4ca030db9d7dc3a10b6f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
