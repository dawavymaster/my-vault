---
title: Plugin:ImportFbxAnimation — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Plugin/methods/Plugin:ImportFbxAnimation
owner: Plugin
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Plugin.yaml
source_sha256: 89a91bfee8b616b48648789c5cf32f4902d227d674ae37d1a1a1b1c20cc8d876
member_sha256: 6df7614709e0adf08231f3b4d310e7bdc08ce9fb29c5fef7635d0c3e0d840679
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Plugin:ImportFbxAnimation — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugin) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Plugin:ImportFbxAnimation(rigModel: Instance, isR15: boolean = True) -> Instance
```

Prompts the user to open a `.fbx` animation file that can be loaded onto
the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) in the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md).

This method prompts the user to open a `.fbx` animation file that can be
loaded onto the `rigModel`, then proceeds to insert the animation as a
[KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) named "ImportedAnimation" in the
[Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md). The `isR15` parameter determines whether the file is
interpreted as an R15 rig and defaults to `true`.

Returns the resulting [KeyframeSequence](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/KeyframeSequence.md) instance. Errors if
`rigModel` is `nil` or if the user cancels the file dialog without
selecting a file.

### Parameters

**rigModel** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The rig model that the imported animation will be applied to.

**isR15** — `boolean`

Default field: `true`.

Whether the animation file should be interpreted as an R15 rig.
Defaults to `true`.

### Returns

**Result 1** — `Instance`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Plugin#ImportFbxAnimation) · [Exact member record](../../../Records/Members/ed1c02490351abaca71d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
