---
title: AppUpdateStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AppUpdateStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AppUpdateStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AppUpdateStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AppUpdateStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the result of an application update check performed by
`AppUpdateService`.


Indicates the result of an application update check performed by
`CheckForUpdate()`. The returned status tells the Lua app layer whether an
update is available, what kind of channel assignment produced it, or whether
the check was unsupported or failed.


## Items

### Unknown

The default state before any update check has been performed.


**Value:** 0

### NotSupported

The platform does not support application updates.


**Value:** 1

### Failed

The update check failed due to an error such as a network failure or
missing initialization.


**Value:** 2

### NotAvailable

No update is currently required; the client is already running the latest
version for its channel.


**Value:** 3

### Available

An update is available through a public channel or production deployment.


**Value:** 4

### AvailableBoundChannel

An update is available because the user is explicitly bound to a private
or public channel.


**Value:** 5

### AvailableBetaProgram

An update is available because the user opted into a beta program backed
by a channel.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
