---
title: StudioCaptureService:RequestScreenshotPermissionAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioCaptureService/methods/StudioCaptureService:RequestScreenshotPermissionAsync
owner: StudioCaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioCaptureService.yaml
source_sha256: 915cb8ea15a506416657c68a0b90f9ba4fad76bf3c40a03ff9ae89e7c9acf544
member_sha256: 294b645431842161e6c97202d3b630584063da220528c07c132b7ef18df5c543
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioCaptureService:RequestScreenshotPermissionAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioCaptureService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiocaptureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioCaptureService:RequestScreenshotPermissionAsync() -> boolean
```

Requests the user's permission for the plugin to capture screenshots from
the Studio 3D view.

This yielding function asks the user to grant the plugin permission to
capture screenshots from their Studio 3D view, returning `true` if
permission is granted and `false` otherwise. It can return immediately
without prompting when the plugin's permission is already known from an
earlier session, and it returns `false` without prompting when the global
screenshot setting is disabled.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

A boolean that is `true` if the user granted permission and `false`
otherwise.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioCaptureService#RequestScreenshotPermissionAsync) · [Exact member record](../../../Records/Members/39d46e1a3995b6be0be5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
