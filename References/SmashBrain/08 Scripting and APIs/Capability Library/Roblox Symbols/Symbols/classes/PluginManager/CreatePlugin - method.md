---
title: PluginManager:CreatePlugin — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginManager/methods/PluginManager:CreatePlugin
owner: PluginManager
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginManager.yaml
source_sha256: 11db5c04868af7d4b16fe5ee379504cc312892a005a710e45010037faddfa306
member_sha256: 2014ef5a8fd8a6793a443f089f0fc1fb82000b7da69af63502200e49b9434390
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManager.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginManager:CreatePlugin — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginManager.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginmanager) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
PluginManager:CreatePlugin() -> Instance
```

Creates a new [Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) object and returns it.

Creates a new [Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) object and returns it.

Creating plugins this way is deprecated; see [Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) for the
current process. `CreatePlugin` still has limited uses, such as creating a
[Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) from Studio's
[Command Bar](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/ui-overview.md).

### Deprecation notice

The steps to create a plugin have changed. To learn more, see
[Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md).

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instance`

The newly created [Plugin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated",
    "CustomLuaState"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginManager.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginManager#CreatePlugin) · [Exact member record](../../../Records/Members/478fad26aec122836fc0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
