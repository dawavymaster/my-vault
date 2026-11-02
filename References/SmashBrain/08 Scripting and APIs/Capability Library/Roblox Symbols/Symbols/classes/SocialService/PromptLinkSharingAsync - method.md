---
title: SocialService:PromptLinkSharingAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:PromptLinkSharingAsync
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: 2843ede3a8b5fa9b7b2bf654e0f9382978f0e6b044ca2bfbb0c064197a0a3b16
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:PromptLinkSharingAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:PromptLinkSharingAsync(player: Player, options: Dictionary = nil) -> Tuple
```

Generates an expiring share link and prompts the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) with
the platform share sheet.

This call is restricted to server scripts. After a link is successfully
generated, the target player will either be prompted to open a share sheet
with the generated link, or the link will be copied directly to the
clipboard if share sheet functionality is not available to the player.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Prompts the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) with a Roblox platform-level share
sheet with a generated share link.

**options** — `Dictionary`

Default field: `"nil"`.

`Dictionary` that specifies the configuration for the generated link.
It includes the following optional key-value pairs:

- `FallbackLinkId` (string). Determines how this share link will
  direct player to once expired. Default to experience join link.
- `ExpirationSeconds` (number). Determines time to expiration once the
  share link is created. Truncates to nearest integer. Defaults to
  86,400.
- `PreviewTitle` (string) Preview title of the share link.
- `PreviewDescription` (string) Preview description of the share link.
- `PreviewAssetId` (number) Image asset ID used for share link
  preview.
- `LaunchData` (string). Used to set a parameter in
  [Player:GetJoinData()](../Player/GetJoinData%20-%20method.md) when a player joined using the
  generated share link.

### Returns

**Result 1** — `Tuple`

A tuple containing an `PromptLinkSharingResult` indicating the
result of the link sharing prompt.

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
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SocialService-PromptLinkSharingAsync"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#PromptLinkSharingAsync) · [Exact member record](../../../Records/Members/15d72b589b2c1af194e6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
