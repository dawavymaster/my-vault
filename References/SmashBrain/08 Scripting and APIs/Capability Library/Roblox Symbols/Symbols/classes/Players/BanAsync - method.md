---
title: Players:BanAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Players/methods/Players:BanAsync
owner: Players
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Players.yaml
source_sha256: c7a3719b9687885cd322b592f941378d666b7dac7e6ffa475567b60820526362
member_sha256: cf8f6b85597af4f88bdc4c04a77c0afdfa4b2e7442f951ac14918a428eb9a772
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Players:BanAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Players.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#players) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Players:BanAsync(config: Dictionary) -> ()
```

Bans users from your experience, with options to specify duration, reason,
whether the ban applies to the entire universe or just the current place,
and more. This method is enabled and disabled by the
[Players.BanningEnabled](BanningEnabled%20-%20property.md) property, which you can toggle in Studio.

The [Players:BanAsync()](BanAsync%20-%20method.md) method allows you to easily ban users who
violate your experience's guidelines. You can specify the ban duration,
enable the ban to propagate to suspected alternate accounts, enable the
ban to temporarily block the banned user's device from rejoining the
experience, and provide a message to the banned user in accordance with
the [Usage Guidelines](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/index.md). You should
also post your experience rules somewhere accessible to all users and
provide a way for them to appeal. This method is enabled and disabled by
the [Players.BanningEnabled](BanningEnabled%20-%20property.md) property, which you can toggle in
Studio.

#### Banning and Messaging

Banned users will be immediately evicted and prevented from rejoining your
experiences. They will be presented with an error modal displaying the
time left on their ban and your `DisplayReason`. Roblox's backend systems
will evict players across all servers from the place(s) that you specify.
`DisplayReason` can have a maximum length of 400 characters and is subject
to a text filter. For more information on acceptable modal text, see
[ban messaging](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/players/index.md).

#### Places and Universe

By default, bans extend to any place within that universe. To limit the
ban to only the place from which this API is called, configure
`ApplyToUniverse` to `false`. However, if a user is banned in the start
place of the universe, it effectively results in the user being excluded
from the entirety of the universe, irrespective of whether a universal ban
is in place or not.

#### Alternative Accounts

Users often play under multiple different accounts, known as alternate
accounts, which are sometimes used to circumvent account bans. To help you
keep banned users out, the default behavior of this API will propagate all
bans from the source account you banned to any of their suspected
alternate accounts. You can turn off ban propagations to alternate
accounts by configuring `ExcludeAltAccounts` to `true`.

#### Device Blocks

To help address disruptive users who circumvent alternate account
detection, set `ApplyDeviceBlock` to `true`. This blocks the banned user's
device from rejoining the experience for 24 hours after the ban is
applied.

#### Ban Duration

Not all transgressions are the same, so not all bans should be the same
length. This API lets you configure the duration of the ban, in seconds,
with the `Duration` field. To specify a permanent ban, set the field to
`-1`. You may also want to dynamically configure the ban duration based on
the user's ban history, which you can query for using
[Players:GetBanHistoryAsync()](GetBanHistoryAsync%20-%20method.md). For example, you may want to
consider the number of bans, the duration of previous bans, or build logic
off of the notes you save under `PrivateReason` which can be up to 1000
characters and are not text filtered. `PrivateReason` notes are never
shared with the client and can be considered safe from attackers.

#### Errors and Throttling

This method invokes an HTTP call to backend services which are subject to
throttling and may fail. If you're calling this API with more than one
[UserId](../Player/UserId%20-%20property.md), this method will attempt to make the HTTP
call for each ID. It will then aggregate any error messages and join them
as a comma separated list. For example, if this method is invoked for five
users and requests for those with [UserIds](../Player/UserId%20-%20property.md) 2 and 4
fail, the following error message appears:

`HTTP failure for UserId 2: Timedout, HTTP 504 (Service unavailable) failure for UserId 4: Service exception`

The message will always include `failure for UserId {}` if it is an HTTP
error.

#### Client-Side Requirement

Because of the risks associated with banning users, this method may only
be called on the backend experience server (client-side calls will result
in an error). You may test this API in Studio, during
[collaborative](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/collaboration.md) creation, or in a
[team test](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/testing-modes.md), but
the bans will not apply to production.

This API uses the
[User Restrictions Open Cloud API](https://create.roblox.com/docs/cloud/reference/UserRestriction). You
will be able to utilize these APIs to manage your bans in third party
applications.

### Parameters

**config** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

- `UserIds` (required; array) — Array of [UserIds](../Player/UserId%20-%20property.md)
  of players to be banned. Max size is `50`.

- `ApplyToUniverse` (optional; boolean) — Whether ban propagates to
  all places within the experience universe. Default is `true`.

- `Duration` (required; integer) — Duration of the ban, in seconds.
  Permanent bans should have a value of `-1`. `0` and all other
  negative values are invalid.

- `DisplayReason` (required; string) — The message that will be
  displayed to users when they attempt to and fail to join an
  experience. Maximum string length is `400`.

- `PrivateReason` (required; string) — Internal messaging that will be
  returned when querying the user's ban history. Maximum string length
  is `1000`.

- `ExcludeAltAccounts` (optional; boolean) — When `true`, Roblox does
  not attempt to ban alternate accounts. Default is `false`.

- `ApplyDeviceBlock` (optional; boolean) — When `true`, Roblox will
  block banned users' devices from rejoining the experience for 24
  hours after the ban is applied. Default is `false`. The block can be
  overridden by unbanning a user via a call to
  [Players:UnbanAsync()](UnbanAsync%20-%20method.md). Note that unbanning a user through any
  other method will not lift the device block.

### Returns

**Result 1** — `()`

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Players-Ban"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Players.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Players#BanAsync) · [Exact member record](../../../Records/Members/86782d6393e4322eb5c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
