---
title: AssetDeliveryProxy.Port — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetDeliveryProxy/properties/AssetDeliveryProxy.Port
owner: AssetDeliveryProxy
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetDeliveryProxy.yaml
source_sha256: b677347c287874df4e78cdb58d8fa313cc33289b9043659c52e5b7d7f279f319
member_sha256: 1b58687a3f814b003718653a655cd6ee870cc77490245ae99ea2ba57cdf70022
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetDeliveryProxy.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetDeliveryProxy.Port — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetDeliveryProxy.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetdeliveryproxy) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetDeliveryProxy.Port: int
```

The TCP port that the asset-delivery HTTP server listens on.

The TCP port the proxy's HTTP server listens on. Defaults to `0`, which
tells the server to pick an available port automatically. While the server
is running, reading this property returns the port actually in use rather
than the configured value. A new port only takes effect when the server
(re)starts via [AssetDeliveryProxy.StartServer](StartServer%20-%20property.md) (defaults to
`false`).

**Type:** `int`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetDeliveryProxy.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetDeliveryProxy#Port) · [Exact member record](../../../Records/Members/88a8cddd4cfb38e02ecd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
