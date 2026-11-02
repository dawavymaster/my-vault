---
title: UserSettings:IsUserFeatureEnabled — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UserSettings/methods/UserSettings:IsUserFeatureEnabled
owner: UserSettings
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UserSettings.yaml
source_sha256: a322616ee33f452a018a0ee65ca84519c520d7225b0d71f4c7d47af4b476c001
member_sha256: c4ccf1a725b9b92210a9b16be4f7bb4d72551cba06cfbd395c2218e9d3b48407
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UserSettings:IsUserFeatureEnabled — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserSettings.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#usersettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [GenericSettings](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GenericSettings.md).

### Declaration

```text
UserSettings:IsUserFeatureEnabled(name: string) -> boolean
```

Returns true if the specified user feature is enabled. This will throw an
error if the user feature does not exist.

Returns true if the specified user feature is enabled. This will throw an
error if the user feature does not exist.

This function checks user features whose names start with `"User"`. It is
intended for Roblox-created scripts.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The name of the user feature to check. Must begin with the `User`
prefix.

### Returns

**Result 1** — `boolean`

`true` if the named user feature exists and is enabled; otherwise
`false`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Players"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "IsUserFeatureEnabled-Sample"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UserSettings#IsUserFeatureEnabled) · [Exact member record](../../../Records/Members/e4023fe09338cd0fda83.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
