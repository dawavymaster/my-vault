---
title: NetworkSettings.InboundNetworkLossPercent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/NetworkSettings/properties/NetworkSettings.InboundNetworkLossPercent
owner: NetworkSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/NetworkSettings.yaml
source_sha256: 41a5b876eb98a89b43d731cc23215440b0a7669bf5a89fcfde008e14e593291f
member_sha256: a5697c21c4a20df2d218f25dded73a5b209574ae54b1374e27c57599fe782f6c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# NetworkSettings.InboundNetworkLossPercent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/NetworkSettings.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#networksettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
NetworkSettings.InboundNetworkLossPercent: float
```

Sets the probability that packets on playtest connections from server to
client are dropped.

On [playtest](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/testing-modes.md) connections, this
property sets a percent probability that packets sent from server to
client are dropped. To maintain a stable test environment, the value is
capped at 0.5%. See
[network simulation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/testing-modes.md) for
additional details.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Network"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/NetworkSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/NetworkSettings#InboundNetworkLossPercent) · [Exact member record](../../../Records/Members/a3d24ce4eee2533434ad.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
