---
title: GlobalSettings:GetFVariable — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GlobalSettings/methods/GlobalSettings:GetFVariable
owner: GlobalSettings
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GlobalSettings.yaml
source_sha256: eb25f1ab3f15911e8083f4bcfb22197b80cb6d31ef04173ed36a40e771c8fbdf
member_sha256: 11f8013e43f08ad6e5a87041cf86d3c9b7891989b851dd02ad936f89416f4cd1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GlobalSettings:GetFVariable — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GlobalSettings.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#globalsettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GenericSettings](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GenericSettings.md).

### Declaration

```text
GlobalSettings:GetFVariable(name: string) -> string
```

Returns the value of an FVariable, if it exists.

Looks up the fast variable registered under `name` and returns its current
value as a string. Provide the variable's registered name without its type
prefix. As with [GlobalSettings:GetFFlag()](GetFFlag%20-%20method.md), if no variable with
that name is defined in the engine, the method raises an error rather than
returning a value. Access it through the `settings()` global (requires the
Plugin capability), as in `settings():GetFVariable("MyValue")`.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The registered name of the fast variable to query, without its type
prefix (for example, `MyValue` rather than `FIntMyValue`).

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The current value of the named fast variable as a string; raises an
error if no variable with that name is defined.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GlobalSettings#GetFVariable) · [Exact member record](../../../Records/Members/7abe04a8963e1e2a287d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
