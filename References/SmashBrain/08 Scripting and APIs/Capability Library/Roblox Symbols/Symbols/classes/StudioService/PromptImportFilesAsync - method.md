---
title: StudioService:PromptImportFilesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioService/methods/StudioService:PromptImportFilesAsync
owner: StudioService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioService.yaml
source_sha256: f7e9a5ad6bd697851650fe11cda310cbfe105b6ad02acec1e2107a618260da2a
member_sha256: e09ac34ecc62afc6058989ddfdffe3a3e5a3acf1b2b0d290ce59871e61dbcfc3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioService:PromptImportFilesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studioservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioService:PromptImportFilesAsync(fileTypeFilter: Array = {}) -> Instances
```

Prompts the current Studio user to select files to add as
[Files](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md).

This function prompts the current Studio user to select one or more files,
which will then be loaded as [Files](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md).

Throws an error if the fileTypeFilter was an empty list.

See also:

- [StudioService:PromptImportFileAsync()](PromptImportFileAsync%20-%20method.md), the same function but for
  loading a single file instead of a list of files

### Parameters

**fileTypeFilter** — `Array`

Default field: `"{}"`.

A list of file types that the user is allowed to select. File types
are formatted without a period. For example, {"jpg", "png"} would
allow only JPG and PNG files to be selected. If no filter is provided,
the filter is `nil` and allows the user to select any file type.

### Returns

**Result 1** — `Instances`

The imported [Files](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/File.md). Returns an empty list if no files
were selected. Returns `nil` if the user selected one or more files
that were too large (FileSize greater than 100 megabytes).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioService#PromptImportFilesAsync) · [Exact member record](../../../Records/Members/6fdd76aed8ecefb75e91.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
