---
title: ShowAdResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ShowAdResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ShowAdResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ShowAdResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ShowAdResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Result codes returned by [AdService:ShowRewardedVideoAdAsync()](../classes/AdService.md)
indicating whether a rewarded video ad completed successfully or why it did
not.


Result codes returned by [AdService:ShowRewardedVideoAdAsync()](../classes/AdService.md)
indicating whether a rewarded video ad completed successfully or why it did
not.


## Items

### ShowCompleted

The ad was successfully shown to completion.


**Value:** 1

### AdNotReady

You are trying to show a full-screen ad before the ad has fully loaded.
You might have failed to properly fetch the ad, or the ad might have
expired.


**Value:** 2

### AdAlreadyShowing

You are trying to show a full-screen ad while another full-screen ad is
already playing.


**Value:** 3

### InternalError

An unspecified internal error occurred. Try showing the ad again.


**Value:** 4

### ShowInterrupted

The ad view of the user has been interrupted. The user might have closed
the ad view or left the experience, and should not receive a reward.


**Value:** 5

### InsufficientMemory

The device does not have sufficient video memory available to display the
ad.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
