---
title: PackageLink.DefaultName — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PackageLink/properties/PackageLink.DefaultName
owner: PackageLink
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PackageLink.yaml
source_sha256: 99e43bd75722c3c023fd4ee2a82eb686ac002e46e8788703b43bddf40d39a2e3
member_sha256: 8a41512cf5ffb80da20957dbeaaa92e9c16f5ac3e85d71ea246aed7c87555c2e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PackageLink.DefaultName — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PackageLink.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#packagelink) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PackageLink.DefaultName: string
```

Engine-managed name of the package's root instance as it was last
published, kept as a baseline for detecting local name changes.

Managed by the engine and not writable from scripts. Stores the name of
the package's root instance as recorded when the package was last
published or synced. It defaults to an empty string and is populated from
the base root node's name.

This value is the as-published baseline the engine compares against the
current instance name to detect local name customizations and preserve
them during a three-way merge when the package is updated.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "NotAccessibleSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Link",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AssetRead"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PackageLink#DefaultName) · [Exact member record](../../../Records/Members/87fdd3634c1b1c718985.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
