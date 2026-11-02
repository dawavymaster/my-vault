---
title: AdPortal.PortalInvalidReason — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdPortal/properties/AdPortal.PortalInvalidReason
owner: AdPortal
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdPortal.yaml
source_sha256: ea9ce8ec7ca55c79927c3cc9fd566f2688295d2f1e2cd5729ef317c7a5e677b6
member_sha256: 19ada03495bfc1858326accb9ba721e851f18d3be79652ff9a30a5c7bd46f1c4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdPortal.PortalInvalidReason — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdPortal.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adportal) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdPortal.PortalInvalidReason: string
```

A creator-facing message explaining why the portal is currently invalid,
if it is.

Holds a human-readable explanation of why the [AdPortal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdPortal.md) is not in a
valid, servable state. When the portal passes validation the value is an
empty string; when validation fails it is populated with the specific
reason reported by the portal's validator, such as an unsuitable parent or
a misconfigured child [AdGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdGui.md).

This property is read-only and defaults to an empty string (`""`). It is
intended for surfacing configuration problems to creators in Studio.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated",
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "State",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdPortal.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdPortal#PortalInvalidReason) · [Exact member record](../../../Records/Members/42c853755f12e1eb052c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
