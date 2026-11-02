---
title: RenderSettings.GraphicsMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RenderSettings/properties/RenderSettings.GraphicsMode
owner: RenderSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RenderSettings.yaml
source_sha256: 8de06beddb9c448dba03d2edeea1d2bcc86f4517e53437b190382c0c87f434ae
member_sha256: bd6ad8f6bfa9cf0ef2f3feb10859b1b57f9e68463c1493e86bf16616d6c70bf2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RenderSettings.GraphicsMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RenderSettings.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rendersettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RenderSettings.GraphicsMode: GraphicsMode
```

The graphics API that Roblox will use on startup.

Determines which graphics rendering API Roblox uses on startup, specified
as a [GraphicsMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md) value. When set to [GraphicsMode.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md),
the engine selects the best available backend for the current platform.
Available options are platform-dependent; for example,
[GraphicsMode.Metal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md) is only available on macOS and
[GraphicsMode.Direct3D11](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md) is only available on Windows. If an
unsupported mode is selected, the engine silently falls back to
[GraphicsMode.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md). Defaults to [GraphicsMode.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md).

Because the graphics API is initialized at startup, changing this property
only takes effect after restarting Roblox Studio.

**Type:** `GraphicsMode` — [GraphicsMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GraphicsMode.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "General",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RenderSettings#GraphicsMode) · [Exact member record](../../../Records/Members/5ca03a3266aed624a5a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
