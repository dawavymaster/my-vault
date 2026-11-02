---
title: AdService:ShowRewardedVideoAdAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AdService/methods/AdService:ShowRewardedVideoAdAsync
owner: AdService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AdService.yaml
source_sha256: eebcb9e2bbd330e58daadfe5e8288cec40b73d8c0520272541c9e740be44da81
member_sha256: 70201158c230acf77da1713c2e076e0182ef900f133e6a3259660ea80514c7c3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AdService:ShowRewardedVideoAdAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AdService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#adservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AdService:ShowRewardedVideoAdAsync(player: Player, reward: AdReward, placementId: int64?) -> ShowAdResult
```

Plays the video ad to the current user inside the experience.

**Warning**: Rewarded Video ads must be user opt-in and clearly disclosed.
For details, review our
[eligibility requirements](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/promotion/rewarded-video-ads.md)
and
[advertising standards](https://en.help.roblox.com/hc/en-us/articles/13722260778260-Advertising-Standards).

This method may only be called from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext.Server](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

Note: before calling this method, you must first verify that the specified
user has a rewarded video ad available to show by calling
[GetAdAvailabilityNowAsync](GetAdAvailabilityNowAsync%20-%20method.md).
If the client does not have an available ad, then
[ShowRewardedVideoAdAsync](ShowRewardedVideoAdAsync%20-%20method.md) will
return [ShowAdResult.AdNotReady](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ShowAdResult.md).

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to trigger a rewarded video ad play for.

**reward** — `AdReward` — [AdReward](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/AdReward.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [AdReward](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/AdReward.md) to grant the user after they view the ad.

**placementId** — `int64?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the placement of the rewarded video ad inside the
experience. Allows for reporting on the performance of individual ad
placements.

### Returns

**Result 1** — `ShowAdResult` — [ShowAdResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ShowAdResult.md)

The [ShowAdResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ShowAdResult.md) of the client's ad presentation. You should
not use this result to grant the reward. Instead, you should grant the
reward from your
[ProcessReceipt](../MarketplaceService/ProcessReceipt%20-%20callback.md)
implementation. For
[developer products](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/developer-products.md)
earned through rewarded video ads, the
`receipt.ProductPurchaseChannel` will be
[ProductPurchaseChannel.AdReward](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ProductPurchaseChannel.md).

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
    "UI",
    "Monetization"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "AdService-RewardedVideo"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AdService#ShowRewardedVideoAdAsync) · [Exact member record](../../../Records/Members/44e8275bf965213a806e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
