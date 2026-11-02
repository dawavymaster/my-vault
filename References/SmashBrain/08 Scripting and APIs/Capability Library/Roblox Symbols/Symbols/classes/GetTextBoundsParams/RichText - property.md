---
title: GetTextBoundsParams.RichText — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GetTextBoundsParams/properties/GetTextBoundsParams.RichText
owner: GetTextBoundsParams
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GetTextBoundsParams.yaml
source_sha256: c8372e3dc0da0bee0011694415748c92b5bcc398ac238de589fbdae5eb9a2f99
member_sha256: 1eafe3da5a1a7ef2ba7f64bb1635bfa22d7b7b4e26c36d2ce60f4758f80dd73b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GetTextBoundsParams.RichText — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GetTextBoundsParams.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#gettextboundsparams) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GetTextBoundsParams.RichText: boolean
```

Determines whether the measured text is interpreted using rich text
markup.

Determines whether the text being measured is interpreted using
[rich text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/rich-text.md) markup. Corresponds to the
[TextLabel.RichText](../TextLabel/RichText%20-%20property.md) property on text objects.

By default, the value is `false`, meaning the
[GetTextBoundsParams.Text](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GetTextBoundsParams.md) string is measured verbatim. When set to
`true`, rich text formatting tags in the string are parsed rather than
measured as literal characters, so the returned bounds reflect the styled
text.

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
  "category": "Data",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GetTextBoundsParams#RichText) · [Exact member record](../../../Records/Members/3acf718e1a01dc1c15b5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
