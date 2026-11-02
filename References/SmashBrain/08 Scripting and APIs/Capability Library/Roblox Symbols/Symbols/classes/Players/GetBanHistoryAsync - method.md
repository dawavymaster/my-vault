---
title: Players:GetBanHistoryAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Players/methods/Players:GetBanHistoryAsync
owner: Players
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Players.yaml
source_sha256: c7a3719b9687885cd322b592f941378d666b7dac7e6ffa475567b60820526362
member_sha256: f624c37cfc7a2edf113058df180d44aa4742c2f7a2dcf65da59d7d9af56eae6a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Players:GetBanHistoryAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#players) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Players:GetBanHistoryAsync(userId: User) -> BanHistoryPages
```

Retrieves the ban and unban history of any user within the experience's
universe. This method is enabled and disabled by the
[Players.BanningEnabled](BanningEnabled%20-%20property.md) property, which you can toggle in Studio.

Retrieves the ban and unban history of any user within the experience's
universe. This method returns a [BanHistoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BanHistoryPages.md) instance that
inherits from [Pages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Pages.md). This method is enabled and disabled by the
[Players.BanningEnabled](BanningEnabled%20-%20property.md) property, which you can toggle in Studio.

This function call will only succeed on production servers and not on
client devices or in Studio.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.

### Parameters

**userId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player.UserId](../Player/UserId%20-%20property.md) of the player whose ban history to retrieve.

### Returns

**Result 1** — `BanHistoryPages` — [BanHistoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BanHistoryPages.md)

See [BanHistoryPages](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BanHistoryPages.md) for return reference.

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
    "Players",
    "Consequences"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Players#GetBanHistoryAsync) · [Exact member record](../../../Records/Members/6f859e9198f9acc44190.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
