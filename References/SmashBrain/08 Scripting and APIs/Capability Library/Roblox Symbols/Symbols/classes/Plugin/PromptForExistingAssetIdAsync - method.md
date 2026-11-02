---
title: Plugin:PromptForExistingAssetIdAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Plugin/methods/Plugin:PromptForExistingAssetIdAsync
owner: Plugin
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Plugin.yaml
source_sha256: 89a91bfee8b616b48648789c5cf32f4902d227d674ae37d1a1a1b1c20cc8d876
member_sha256: f0f4bdf459275a668a65dc25f83cf41757c8e2bd503cccca54140b7af2883e59
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Plugin:PromptForExistingAssetIdAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugin) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Plugin:PromptForExistingAssetIdAsync(assetType: string) -> int64
```

Opens a window in Roblox Studio that prompts the user to select an
existing [AssetType.Animation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetType.md) asset. The `assetType` parameter must
be `Animation`; other values are not supported and cause an error.

Opens a window in Roblox Studio that prompts the user to select an
existing animation asset from the user's inventory. Pass `Animation` as
the `assetType` argument.

Returns the selected animation asset ID as an `int64`, or `-1` if the user
closes the dialog without selecting an asset. If `assetType` is not
`Animation`, this method errors.

### Parameters

**assetType** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset type to browse. Only `Animation` is supported.

### Returns

**Result 1** — `int64`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Plugin#PromptForExistingAssetIdAsync) · [Exact member record](../../../Records/Members/710beef18f4d6a096f38.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
