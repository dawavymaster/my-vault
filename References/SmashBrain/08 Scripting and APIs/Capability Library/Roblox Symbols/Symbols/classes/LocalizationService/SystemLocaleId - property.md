---
title: LocalizationService.SystemLocaleId — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/LocalizationService/properties/LocalizationService.SystemLocaleId
owner: LocalizationService
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/LocalizationService.yaml
source_sha256: 0a6345bbac7dce888699c811feb34741540be53b826de61a8ea23ed10b18bc49
member_sha256: f189988668ed7e8077a84a46a7a3cf604a6f18809a68c3b1d110a50ff534cc86
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# LocalizationService.SystemLocaleId — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalizationService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#localizationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
LocalizationService.SystemLocaleId: string
```

The locale ID that the local player has set for their operating system.

This property shows the locale ID that the local player has set for their
operating system.

This will return a string with the two letter code (for example, "en-us")
for the locale.

See also [Player.LocaleId](../Player/LocaleId%20-%20property.md), the locale ID that a user has set for
their Roblox account which is used for localizing in-experience content.
This will be a different value when that player's account locale isn't
supported for localizing Roblox UI content.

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
  "category": "Localization",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LocalizationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationService#SystemLocaleId) · [Exact member record](../../../Records/Members/d19e37755827b1bf55c7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
