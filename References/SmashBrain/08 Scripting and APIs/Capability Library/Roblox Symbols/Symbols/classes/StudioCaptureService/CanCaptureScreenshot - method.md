---
title: StudioCaptureService:CanCaptureScreenshot — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StudioCaptureService/methods/StudioCaptureService:CanCaptureScreenshot
owner: StudioCaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StudioCaptureService.yaml
source_sha256: 915cb8ea15a506416657c68a0b90f9ba4fad76bf3c40a03ff9ae89e7c9acf544
member_sha256: c1f768e0ca31b411d43c65de68167d7119caf99db8f41b845d3e8afc3d4131d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StudioCaptureService:CanCaptureScreenshot — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StudioCaptureService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#studiocaptureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StudioCaptureService:CanCaptureScreenshot() -> boolean
```

Returns whether a screenshot can currently be captured.

Returns `false` when there is a known reason a screenshot cannot be
captured — for example, when this is not the active [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) or
the plugin does not have permission — and `true` otherwise. A return value
of `true` does not guarantee that
[CaptureScreenshot()](CaptureScreenshot%20-%20method.md) will
succeed, because conditions can change between the two calls.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `boolean`

A boolean that is `false` when a screenshot is known to be
uncapturable, or `true` otherwise.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StudioCaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StudioCaptureService#CanCaptureScreenshot) · [Exact member record](../../../Records/Members/2f81bacc87ab1f0a5fd3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
