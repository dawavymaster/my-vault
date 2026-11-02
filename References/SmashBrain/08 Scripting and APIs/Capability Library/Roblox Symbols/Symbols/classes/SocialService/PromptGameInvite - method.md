---
title: SocialService:PromptGameInvite — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:PromptGameInvite
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: 801301558f91cb00e5913c8bb8229aa2fed9ff6390a0d8f5e2eb1a1e66458d32
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:PromptGameInvite — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:PromptGameInvite(player: Instance, experienceInviteOptions: Instance = nil) -> ()
```

Prompts the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) with the invite screen.

[PromptGameInvite()](PromptGameInvite%20-%20method.md) displays an
invite prompt to the local player through which they may invite their
friends to the current experience. Before calling this method, you should
use
[CanSendGameInviteAsync()](CanSendGameInviteAsync%20-%20method.md) to
determine whether the player can send an invite, as this ability may vary
depending on the platform or player.

See
[Player Invite Prompts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/invite-prompts.md)
for more details on implementing invite prompts, customizing prompts and
notifications, and using launch data.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to prompt with the invite popup.

**experienceInviteOptions** — `Instance`

Default field: `"nil"`.

Optional [ExperienceInviteOptions](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ExperienceInviteOptions.md) object for customizing the
prompt.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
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
  "sending-a-game-invite"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#PromptGameInvite) · [Exact member record](../../../Records/Members/cfacf1a626b3f87cc870.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
