---
title: GlobalSettings:GetFFlag — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalSettings/methods/GlobalSettings:GetFFlag
owner: GlobalSettings
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalSettings.yaml
source_sha256: eb25f1ab3f15911e8083f4bcfb22197b80cb6d31ef04173ed36a40e771c8fbdf
member_sha256: bb1472c273dad329f069c59a7111fb4b835a58fc00a4c0132ba9bca4bf289dec
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalSettings:GetFFlag — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalSettings.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globalsettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GenericSettings](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GenericSettings.md).

### Declaration

```text
GlobalSettings:GetFFlag(name: string) -> boolean
```

Returns the value of an FFlag if it exists.

Looks up the fast flag registered under `name` and returns its current
value as a boolean: `true` when the flag's value is `true`, and `false`
otherwise. Provide the flag's registered name without its type prefix, for
example `MyFeature` rather than `FFlagMyFeature`. If no flag with that
name is defined in the engine, the method raises an error instead of
returning a value, so avoid querying flags that might not exist. Access it
through the `settings()` global (requires the Plugin capability), as in
`settings():GetFFlag("MyFeature")`.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The registered name of the fast flag to query, without its type prefix
(for example, `MyFeature` rather than `FFlagMyFeature`).

### Returns

**Result 1** — `boolean`

`true` when the named flag's value is `true`, and `false` otherwise;
raises an error if no flag with that name is defined.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalSettings#GetFFlag) · [Exact member record](../../../Records/Members/ecc71c61e87f6120a9c0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
