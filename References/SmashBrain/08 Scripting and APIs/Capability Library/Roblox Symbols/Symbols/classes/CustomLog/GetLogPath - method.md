---
title: CustomLog:GetLogPath — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CustomLog/methods/CustomLog:GetLogPath
owner: CustomLog
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CustomLog.yaml
source_sha256: e2459d0f4031611ff1a6f22288cf3f8a0e4159e5c040e8529be6151416f1ab23
member_sha256: f255e7274d90da92c0538f3b42a9741332afbb05534229e22bc88e6b7c3d4ef1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomLog.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CustomLog:GetLogPath — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CustomLog.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#customlog) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CustomLog:GetLogPath() -> string
```

Returns the full filesystem path of the log file.

Returns the full filesystem path of the log file targeted by
[CustomLog:Open()](Open%20-%20method.md). The path is set when [CustomLog:Open()](Open%20-%20method.md) is
called and is derived from the instance's [Instance.Name](../Instance/Name%20-%20property.md); it is
empty before the log has been opened.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

The absolute filesystem path of the log file.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "InternalTest"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomLog.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CustomLog#GetLogPath) · [Exact member record](../../../Records/Members/f906e89f3d942f14246a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
