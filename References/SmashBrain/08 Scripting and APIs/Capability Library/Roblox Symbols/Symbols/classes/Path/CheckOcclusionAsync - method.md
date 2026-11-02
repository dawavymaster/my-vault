---
title: Path:CheckOcclusionAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Path/methods/Path:CheckOcclusionAsync
owner: Path
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Path.yaml
source_sha256: 9d860b74df3312f41bb44e8fa6f30feeb7796f9146a0a1ac830ba1ce0a1abb8c
member_sha256: 6c07a0f157afac2431a6982f05575b9e4ac151a6318a8da08032a6d1fe75291a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Path:CheckOcclusionAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Path.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#path) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Path:CheckOcclusionAsync(start: int) -> int
```

Checks if a path is blocked starting at a specific waypoint.

This function checks if a path is blocked starting at the waypoint
indicated by **start**.

It returns the first waypoint of occlusion if blocked, -1 if not. it
returns an error if **start** is less than 0 or greater than the number of
waypoints in the `Path`.

### Deprecation notice

This function has been superseded by the [Blocked](Blocked%20-%20event.md)
event which you can connect to a `Path` object and should be used instead.
This lets you detect if the path becomes blocked at any time during its
existence.

### Parameters

**start** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The 1-based index of the waypoint from which to begin checking for
occlusion.

### Returns

**Result 1** — `int`

The 1-based index of the first blocked waypoint starting from `start`,
or `-1` if the path is not blocked.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Path.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Path#CheckOcclusionAsync) · [Exact member record](../../../Records/Members/2c32aa55f4755075f7c4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
