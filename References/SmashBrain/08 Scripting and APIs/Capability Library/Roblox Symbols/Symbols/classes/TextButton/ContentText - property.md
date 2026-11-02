---
title: TextButton.ContentText — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextButton/properties/TextButton.ContentText
owner: TextButton
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextButton.yaml
source_sha256: 78a835bd47cfc8726c7152d603bec802a1ad1621b295647917c3a221a1088328
member_sha256: 651d04578316871747c96c021455b53762d03254c073241dbaa50babc1890a24
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextButton.ContentText — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textbutton) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiButton.md).

### Declaration

```text
TextButton.ContentText: string
```

A copy of [TextButton.Text](Text%20-%20property.md) that contains exactly what is being
rendered by the [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md).

This property provides a copy of [Text](Text%20-%20property.md) that
contains exactly what is being rendered by the [TextButton](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextButton.md). This is
useful for eliminating style tags used for
[rich text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/rich-text.md) markup; for example, when
[RichText](RichText%20-%20property.md) is enabled, the
[ContentText](ContentText%20-%20property.md) property shows the text as it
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextButton.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextButton#ContentText) · [Exact member record](../../../Records/Members/e8ad9c5cc0543020fa8a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
