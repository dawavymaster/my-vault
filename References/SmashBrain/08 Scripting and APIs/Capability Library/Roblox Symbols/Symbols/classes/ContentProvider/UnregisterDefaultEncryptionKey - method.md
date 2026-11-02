---
title: ContentProvider:UnregisterDefaultEncryptionKey — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContentProvider/methods/ContentProvider:UnregisterDefaultEncryptionKey
owner: ContentProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContentProvider.yaml
source_sha256: e01c5c828f597c51ab6053589abf6668ea3e43f455770793297e3ea44740bf25
member_sha256: 301f637e60bc3656d1e0021f21eefbc7893bed275717ee19c92955c11a27e2f1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContentProvider:UnregisterDefaultEncryptionKey — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contentprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContentProvider:UnregisterDefaultEncryptionKey() -> ()
```

Clears the default encryption key previously set on the
[ContentProvider](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md).

Removes the default encryption key registered through
[RegisterDefaultEncryptionKey()](RegisterDefaultEncryptionKey%20-%20method.md),
so that assets without a specifically registered key are no longer
decrypted with a fallback key. Keys registered for individual assets
through
[RegisterEncryptedAsset()](RegisterEncryptedAsset%20-%20method.md)
are unaffected.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetManagement"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContentProvider#UnregisterDefaultEncryptionKey) · [Exact member record](../../../Records/Members/7b61cf28cb2325a8c8c7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
