---
title: AccessModifierType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AccessModifierType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AccessModifierType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AccessModifierType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AccessModifierType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether an [AudioDeviceInput](../classes/AudioDeviceInput.md) user ID access list acts as an
allow-list or a deny-list.


Determines whether the user IDs supplied to
[SetUserIdAccessList()](../classes/AudioDeviceInput.md) are
treated as an allow-list or a deny-list for hearing a particular
[AudioDeviceInput](../classes/AudioDeviceInput.md).

The default [AccessType](../classes/AudioDeviceInput.md) is
[AccessModifierType.Deny](AccessModifierType.md), meaning all users can hear the device unless
explicitly excluded.


## Items

### Allow

User IDs in the access list are permitted to hear the
[AudioDeviceInput](../classes/AudioDeviceInput.md) - all other users are blocked.


**Value:** 0

### Deny

User IDs in the access list are blocked from hearing the
[AudioDeviceInput](../classes/AudioDeviceInput.md) - all other users are permitted.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
