---
title: TextLabel.OpenTypeFeatures — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextLabel/properties/TextLabel.OpenTypeFeatures
owner: TextLabel
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextLabel.yaml
source_sha256: 2591bdc586ffd70b3792fa6705e26b5a64867446d9a155fed0c4b8e78d468991
member_sha256: ece38bd491310de12d3a6c1893b8e1d95041b5a57c9578c0a1f4d9ebc1fdbb57
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextLabel.OpenTypeFeatures — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textlabel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [GuiLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiLabel.md).

### Declaration

```text
TextLabel.OpenTypeFeatures: string
```

Applies OpenType typographic features to the text rendered by the
[TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md).

This property is a comma-separated list of OpenType feature tags that are
applied when the [TextLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextLabel.md) shapes and renders its text, such as
`zero` for slashed zeros or `ss03` for a stylistic set. It defaults to an
empty string, which applies no additional features.

Each entry uses the standard OpenType feature-string syntax (for example,
`zero` or `ss03`). Only a supported subset of features is applied; a
feature that isn't supported, a malformed string, or the bracketed
partial-enabling syntax (for example, `zero[1:3]`) is rejected, and the
reason is reported through
[OpenTypeFeaturesError](OpenTypeFeaturesError%20-%20property.md).

This property supports [styling](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/styling/index.md).

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextLabel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextLabel#OpenTypeFeatures) · [Exact member record](../../../Records/Members/d00b4fb53eae5be285c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
