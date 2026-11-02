---
title: AdService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AdService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AdService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The service responsible for in-experience advertising.


[AdService](AdService.md) is responsible for in-experience advertising. This includes
[rewarded video](../../../production/promotion/rewarded-video-ads.md) and
[ad integrations](../../../production/promotion/ad-integrations.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### AdService:CreateAdRewardFromDevProductId

Creates an [AdReward](../datatypes/AdReward.md) to give users who watch a video ad.


Constructs an [AdReward](../datatypes/AdReward.md) that wraps the given developer product
so it can be passed to
[ShowRewardedVideoAdAsync](AdService.md).
When the user watches the entire rewarded video ad, the developer product
identified by `devProductId` is granted through the
[ProcessReceipt](MarketplaceService.md) callback with a
`ProductPurchaseChannel` of [ProductPurchaseChannel.AdReward](../enums/ProductPurchaseChannel.md).


**Parameters**

- devProductId (`int64`): The ID of the developer product you want to grant as a reward.


**Returns**

- result (`AdReward`): An [AdReward](../datatypes/AdReward.md) configured as a developer product reward for
the specified product.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:GetAdAvailabilityNowAsync

Checks if an ad with the specified format is available to be shown to the
[LocalPlayer](Players.md).


This method may only be called from a [Script](Script.md) with
[RunContext.Client](../enums/RunContext.md).

Note that you should call this method as close as possible to the moment
you plan to show the ad. For example, if you have a "Watch video ad to get
a reward" button in a shop menu, only call this method when the user opens
the shop menu. This approach improves performance by preventing ads from
unnecessarily being held in memory, and it benefits CPM (cost-per-thousand
impressions) and earnings by optimizing the ad fill rate.


**Parameters**

- adFormat (`AdFormat`): The format of the requested ad. For example,
[AdFormat.RewardedVideo](../enums/AdFormat.md).


**Returns**

- result (`GetAdAvailabilityNowResult`): A dictionary that looks like
`{ AdAvailabilityResult: Enum.AdAvailabilityResult }`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:GetCampaignEligibilityAsync

Checks a [Player](Player.md)'s eligibility to be shown an
[ad integration](../../../production/promotion/ad-integrations.md)
campaign.


[GetCampaignEligibilityAsync](AdService.md)
checks whether a [Player](Player.md) is eligible to be shown a specific
[ad integration](../../../production/promotion/ad-integrations.md)
campaign, returning a dictionary that looks like
`{ IsEligible: boolean }`.

Call this method and confirm that `result.IsEligible` is `true` before you
display any of the campaign's ad integration assets or register their
disclosure buttons with
[RegisterDisclosureButton](AdService.md). All
ad integration assets should remain hidden until the [Player](Player.md) is
confirmed eligible.

When called from the client, the `player` argument defaults to the
[LocalPlayer](Players.md). When called from the server,
`player` is required. The call raises an error if the supplied
`campaignId` exceeds the maximum allowed length.


**Code Samples:** ["AdService-AdIntegrations"]

**Parameters**

- campaignId (`string`): The ID of the campaign that you want to check a [Player](Player.md)'s
eligibility for.


- player (`Player?`): The [Player](Player.md) you want to check eligibility for. If omitted, it
will default to the [LocalPlayer](Players.md). On the
server, `player` argument is required.


**Returns**

- result (`GetCampaignEligibilityResult`): A dictionary that looks like `{ IsEligible: boolean }`.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:RegisterAdOpportunityAsync

Tracks how many times a user had the chance to watch a video ad and the
rate at which they actually watched the ad.


This method may only be called from a [Script](Script.md) with
[RunContext.Client](../enums/RunContext.md).

Registers a [GuiButton](GuiButton.md) for ad opportunity tracking. Once
registered, the system periodically checks whether the button is visible
and unobstructed (the topmost input-sinking element at its center point).
These visibility transitions are reported as ad opportunity impressions
and used to measure the rate at which users are presented with, and choose
to watch, rewarded video ads.

The `instance` must be a [GuiButton](GuiButton.md) that is a descendant of a
[ScreenGui](ScreenGui.md) under [PlayerGui](PlayerGui.md). If the instance is moved out of
a valid hierarchy at runtime, tracking pauses automatically and resumes
when it returns to a valid ancestor. Call
[UnregisterAdOpportunity](AdService.md) to
stop tracking the instance.


**Code Samples:** ["AdService-RegisterAdOpportunityAsync"]

**Parameters**

- instance (`Instance`): The [GuiButton](GuiButton.md) to track as a rewarded video ad opportunity.
Must be a descendant of a [ScreenGui](ScreenGui.md).


- placementId (`int64?`): The ID of the placement of the rewarded video ad inside the
experience. Allows for reporting on the performance of individual ad
placements.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:RegisterDisclosureButton

Registers an ad disclosure button for an
[ad integration](../../../production/promotion/ad-integrations.md).


This method may only be called from a [Script](Script.md) with
[RunContext.Client](../enums/RunContext.md).

[RegisterDisclosureButton](AdService.md)
marks a button in your experience as an ad disclosure for an ad
integration. When a user clicks it, they can see who is paying for the ad.
See
[ad integrations](../../../production/promotion/ad-integrations.md#labeling-and-disclosure)
for guidance on what the disclosures should look like and when they should
be visible.

Note: you must verify that the [LocalPlayer](Players.md) is
eligible to see the associated ad integration campaign by calling
[GetCampaignEligibilityAsync](AdService.md)
and verifying that `result.IsEligible` is `true` before attempting to
register a disclosure button for it. If you do not wait, or the
[LocalPlayer](Players.md) is not eligible to see the
associated campaign, then
[RegisterDisclosureButton](AdService.md) will
raise an error.


**Parameters**

- disclosureButton (`GuiButton`): The [GuiButton](GuiButton.md) you want to mark as an ad integration
disclosure. The [GuiButton](GuiButton.md) must follow labeling guidelines
outlined
[here](../../../production/promotion/ad-integrations.md#labeling-and-disclosure).


- adIntegrationPlacementId (`string`): The ID of the placement that this disclosure is attached to.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:ShowRewardedVideoAdAsync

Plays the video ad to the current user inside the experience.


**Warning**: Rewarded Video ads must be user opt-in and clearly disclosed.
For details, review our
[eligibility requirements](../../../production/promotion/rewarded-video-ads.md#eligibility-requirements)
and
[advertising standards](https://en.help.roblox.com/hc/en-us/articles/13722260778260-Advertising-Standards).

This method may only be called from a [Script](Script.md) with
[RunContext.Server](../enums/RunContext.md).

Note: before calling this method, you must first verify that the specified
user has a rewarded video ad available to show by calling
[GetAdAvailabilityNowAsync](AdService.md).
If the client does not have an available ad, then
[ShowRewardedVideoAdAsync](AdService.md) will
return [ShowAdResult.AdNotReady](../enums/ShowAdResult.md).


**Code Samples:** ["AdService-RewardedVideo"]

**Parameters**

- player (`Player`): The [Player](Player.md) to trigger a rewarded video ad play for.


- reward (`AdReward`): The [AdReward](../datatypes/AdReward.md) to grant the user after they view the ad.


- placementId (`int64?`): The ID of the placement of the rewarded video ad inside the
experience. Allows for reporting on the performance of individual ad
placements.


**Returns**

- result (`ShowAdResult`): The [ShowAdResult](../enums/ShowAdResult.md) of the client's ad presentation. You should
not use this result to grant the reward. Instead, you should grant the
reward from your
[ProcessReceipt](MarketplaceService.md)
implementation. For
[developer products](../../../production/monetization/developer-products.md)
earned through rewarded video ads, the
`receipt.ProductPurchaseChannel` will be
[ProductPurchaseChannel.AdReward](../enums/ProductPurchaseChannel.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI", "Monetization"]

### AdService:ShowVideoAd

Show mobile video advertisements.


Show mobile video advertisements.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** `Class.AdService.ShowVideoAd|ShowVideoAd` has been decommissioned and is
no longer operational.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### AdService:UnregisterAdOpportunity

Stops tracking an instance that was previously registered with
[RegisterAdOpportunityAsync](AdService.md).


Removes `instance` from the ad opportunity tracker so that it no longer
counts toward the rewarded video ad opportunity reporting started by
[RegisterAdOpportunityAsync()](AdService.md).
Call it once an instance should no longer be treated as an ad opportunity,
such as when its associated UI is closed or removed.

If the supplied `instance` is not currently being tracked, this method has
no effect.


**Parameters**

- instance (`Instance`): The instance to stop tracking. This should be an instance that you
previously passed to
[RegisterAdOpportunityAsync()](AdService.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

## Events

### AdService.VideoAdClosed

Fires when an [AdService](AdService.md) video closes.


Fires when an [AdService](AdService.md) video closes.


**Parameters**

- adShown (`boolean`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** `Class.AdService.VideoAdClosed|VideoAdClosed` has been decommissioned and
is no longer operational.


**Security:** None

**Capabilities:** ["Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#adservice) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
