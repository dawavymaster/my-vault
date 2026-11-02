---
title: AdPortal.Status — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdPortal/properties/AdPortal.Status
owner: AdPortal
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdPortal.yaml
source_sha256: ea9ce8ec7ca55c79927c3cc9fd566f2688295d2f1e2cd5729ef317c7a5e677b6
member_sha256: 5187864e3f670b27151b0ce87e27377ebcfe6771b780dae4953b699b2b403bf8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdPortal.Status — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdPortal.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adportal) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdPortal.Status: AdUnitStatus
```

Indicates whether the portal is currently active and able to teleport
players.

Reports the portal's current [AdUnitStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md). The value is
[AdUnitStatus.Active](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md) only when the portal has passed validation and
has been served an ad with a valid destination place; in every other case
it is [AdUnitStatus.Inactive](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md).

A newly created portal reports [AdUnitStatus.Inactive](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md), because its
destination place is unset (`0`) until the ad service fills the portal
with an ad — the portal cannot become [AdUnitStatus.Active](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md), and
therefore cannot teleport, until that happens. This property is read-only.

**Type:** `AdUnitStatus` — [AdUnitStatus](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AdUnitStatus.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdPortal#Status) · [Exact member record](../../../Records/Members/d006ba89f9e7dbc0bf83.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
