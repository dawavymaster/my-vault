---
title: PackageLink.SerializedDefaultAttributes — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PackageLink/properties/PackageLink.SerializedDefaultAttributes
owner: PackageLink
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PackageLink.yaml
source_sha256: 99e43bd75722c3c023fd4ee2a82eb686ac002e46e8788703b43bddf40d39a2e3
member_sha256: 66831064c5e05ecf213f899a4d750c03a31239cd4361a02f023438e14028c922
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PackageLink.SerializedDefaultAttributes — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PackageLink.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#packagelink) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PackageLink.SerializedDefaultAttributes: BinaryString
```

Engine-managed serialized snapshot of the attributes on the package's root
instance as it was last published, kept as a baseline for detecting local
attribute changes.

Managed by the engine and not writable from scripts. Stores a serialized
(binary) snapshot of the attributes on the package's root instance as
recorded when the package was last published or synced. It defaults to an
empty value and is populated from the base root node's serialized
attributes.

This snapshot is the as-published baseline for a three-way merge: the
engine compares the root instance's current attributes against it to
preserve local customizations when the package is updated.

**Type:** `BinaryString`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PackageLink.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PackageLink#SerializedDefaultAttributes) · [Exact member record](../../../Records/Members/651cfb2626871ee66e0b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
