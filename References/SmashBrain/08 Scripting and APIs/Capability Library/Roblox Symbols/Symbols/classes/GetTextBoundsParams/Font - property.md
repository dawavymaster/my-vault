---
title: GetTextBoundsParams.Font — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GetTextBoundsParams/properties/GetTextBoundsParams.Font
owner: GetTextBoundsParams
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GetTextBoundsParams.yaml
source_sha256: c8372e3dc0da0bee0011694415748c92b5bcc398ac238de589fbdae5eb9a2f99
member_sha256: 569ec28446a08b06dfaf9288ca86ca68320dd0a5c69fffa00c79e1136c7e64ec
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GetTextBoundsParams.Font — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GetTextBoundsParams.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#gettextboundsparams) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GetTextBoundsParams.Font: Datatype.Font
```

The [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) of the text being measured.

The [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md) of the text being measured. Corresponds to the
[TextLabel.FontFace](../TextLabel/FontFace%20-%20property.md) property on text objects.

Not to be confused with [Font](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Font.md). This is an object that you can create
using [Font.new()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Font.md).

**Type:** `Datatype.Font`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GetTextBoundsParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GetTextBoundsParams#Font) · [Exact member record](../../../Records/Members/c13c40e0054d4acfeaa5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
