---
title: ContentProvider:RegisterSessionEncryptedAsset — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ContentProvider/methods/ContentProvider:RegisterSessionEncryptedAsset
owner: ContentProvider
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ContentProvider.yaml
source_sha256: e01c5c828f597c51ab6053589abf6668ea3e43f455770793297e3ea44740bf25
member_sha256: f569df307ba99b1dd9f04af7a139b9b0e0f35ccf70ba7cb195663a99a75272b2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ContentProvider:RegisterSessionEncryptedAsset — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ContentProvider.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#contentprovider) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ContentProvider:RegisterSessionEncryptedAsset(contentId: ContentId, sessionKey: string) -> ()
```

Decrypts the provided session key and registers it as the encryption key
for a specific asset.

Decrypts `sessionKey` using the session's cryptographic context and then
registers the decrypted result as the encryption key for `contentId`,
exactly as
[RegisterEncryptedAsset()](RegisterEncryptedAsset%20-%20method.md)
does. Use this variant when the per-asset key is delivered to the client
in session-encrypted form rather than as plaintext.

### Parameters

**contentId** — `ContentId`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset to associate the decrypted key with.

**sessionKey** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The session-encrypted key to decrypt and register for the specified
asset.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ContentProvider.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ContentProvider#RegisterSessionEncryptedAsset) · [Exact member record](../../../Records/Members/e2e0240564e67bf74552.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
