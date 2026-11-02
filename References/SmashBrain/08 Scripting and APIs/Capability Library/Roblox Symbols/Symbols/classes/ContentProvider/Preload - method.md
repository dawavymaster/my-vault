---
title: ContentProvider:Preload — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContentProvider/methods/ContentProvider:Preload
owner: ContentProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContentProvider.yaml
source_sha256: e01c5c828f597c51ab6053589abf6668ea3e43f455770793297e3ea44740bf25
member_sha256: 969a871f0cafda63408120b33e117ddc73ad58f9d75ba07adedfb8a9eee19332
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContentProvider:Preload — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contentprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContentProvider:Preload(contentId: ContentId) -> ()
```

Queues an asset to be downloaded by the [ContentProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md).

Usually, content is loaded only when it starts being used. That explains
why it often takes a moment for an image to appear in a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md),
or a `Mesh|mesh` to appear in a [part](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md), or why a
[sound](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Sound.md) doesn't play for the first time. All because the asset
has not yet finished loading. Preload is used to load this content
beforehand, so that it works instantly.

### Deprecation notice

This item has been superseded by [ContentProvider:PreloadAsync()](PreloadAsync%20-%20method.md)
which should be used in all new work.

### Parameters

**contentId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The content URL of the asset to preload.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetManagement"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ContentProvider-Preload1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContentProvider#Preload) · [Exact member record](../../../Records/Members/35d7356dc3c94415e065.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
