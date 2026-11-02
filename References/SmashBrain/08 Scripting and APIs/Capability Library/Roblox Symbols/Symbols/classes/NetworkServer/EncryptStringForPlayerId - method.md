---
title: NetworkServer:EncryptStringForPlayerId — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkServer/methods/NetworkServer:EncryptStringForPlayerId
owner: NetworkServer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkServer.yaml
source_sha256: 9744840446176fdc3e0dc2a8610b1ce437c6988fe99325321dfa3f9b31fc7ff4
member_sha256: db7544240803088a1e27f9f7b27ac7e210e20654389c1f81c8b4404069ffe03e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkServer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkServer:EncryptStringForPlayerId — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkServer.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networkserver) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [NetworkPeer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkPeer.md).

### Declaration

```text
NetworkServer:EncryptStringForPlayerId(toEncrypt: string, playerId: int64) -> string
```

Encrypts a string with the session key of the connection belonging to the
player with the given `playerId`, returning the ciphertext.

Encrypts `toEncrypt` using the per-session encryption key of the connected
player whose [Player.UserId](../Player/UserId%20-%20property.md) equals `playerId`, then returns the
ciphertext. Only that player's client can decrypt the result.

This supports the encrypted-assets workflow: the server session-encrypts
an asset encryption key for a single player, and that client decrypts and
registers it through
[ContentProvider:RegisterSessionEncryptedAsset()](../ContentProvider/RegisterSessionEncryptedAsset%20-%20method.md) (or
[ContentProvider:RegisterDefaultSessionKey()](../ContentProvider/RegisterDefaultSessionKey%20-%20method.md)), so the raw key is
never transmitted in plain text.

Returns an empty string when no player with the given `playerId` is
currently connected.

### Parameters

**toEncrypt** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The plain text string to encrypt, typically an asset encryption key.

**playerId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player.UserId](../Player/UserId%20-%20property.md) of the connected player whose session key is
used to encrypt the string.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The session-encrypted string, or an empty string if no player with the
given `playerId` is currently connected.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkServer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkServer#EncryptStringForPlayerId) · [Exact member record](../../../Records/Members/e1b594fff38d4ed18e77.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
