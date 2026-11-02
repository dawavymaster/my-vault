---
title: NetworkPeer:SetOutgoingKBPSLimit — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkPeer/methods/NetworkPeer:SetOutgoingKBPSLimit
owner: NetworkPeer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkPeer.yaml
source_sha256: dc9f5cbb480ec0fae4d034eb50f685fd22f66f2b44f4a1ab0b6d21c60672eb4b
member_sha256: ad2efa71f735764457327cbe6139717911bd6901c0d7e028d54f63c939a9326b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkPeer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkPeer:SetOutgoingKBPSLimit — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkPeer.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networkpeer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
NetworkPeer:SetOutgoingKBPSLimit(limit: int) -> ()
```

Sets the maximum outgoing bandwidth that Roblox can use.

Sets the maximum outgoing bandwidth (in 1,000 bits/second) that Roblox can
use.

### Parameters

**limit** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The maximum outgoing bandwidth, in kilobits per second (1,000
bits/second). The value is clamped to the range `10`–`10,000`; a value
of `0` or less removes the limit entirely.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "NetworkPeer-SetOutgoingKBPSLimit1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkPeer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkPeer#SetOutgoingKBPSLimit) · [Exact member record](../../../Records/Members/0bc492365643e74a564c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
