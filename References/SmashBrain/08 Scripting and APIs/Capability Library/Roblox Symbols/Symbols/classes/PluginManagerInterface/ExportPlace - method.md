---
title: PluginManagerInterface:ExportPlace — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginManagerInterface/methods/PluginManagerInterface:ExportPlace
owner: PluginManagerInterface
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginManagerInterface.yaml
source_sha256: b9c7adf54aa70f5d2b76532873663807813881e4d250c2aa039dd7b2fedc3dc9
member_sha256: 285fdf50be96df2a6bfb04d8cb45ee71ae0d19064fae87a975b98a67ae2d7ae6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagerInterface.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginManagerInterface:ExportPlace — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginManagerInterface.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginmanagerinterface) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginManagerInterface:ExportPlace(filePath: string) -> ()
```

Exports the entire place to an `.obj` file saved to a path chosen by the
user in a file save dialog.

Exports all geometry in the place to an `.obj` file. The file is saved to
the path chosen by the user in a file save dialog; the `filePath` argument
is ignored.

### Parameters

**filePath** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Ignored. A file save dialog determines the export path.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManagerInterface.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginManagerInterface#ExportPlace) · [Exact member record](../../../Records/Members/a8097a656df2304d9f4d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
