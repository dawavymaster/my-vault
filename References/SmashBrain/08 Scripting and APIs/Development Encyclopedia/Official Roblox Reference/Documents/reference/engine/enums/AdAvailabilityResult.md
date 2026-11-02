---
title: AdAvailabilityResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AdAvailabilityResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdAvailabilityResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AdAvailabilityResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AdAvailabilityResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates whether an ad is available or the reason it cannot be shown.


Indicates whether an ad is available or the reason it cannot be shown.


## Items

### IsAvailable

An ad is available to show the user.


**Value:** 1

### DeviceIneligible

The device is ineligible to receive ads.


**Value:** 2

### ExperienceIneligible

The experience is ineligible to receive ads. Check if its eligibility has
been revoked.


**Value:** 3

### InternalError

An unspecified internal error occurred. Try fetching the ad again.


**Value:** 4

### NoFill

There are no ads available to fill your ad request. You might have hit the
ad frequency limit.


**Value:** 5

### PlayerIneligible

The user is ineligible to receive ads during this session. The user might
be under 13 or located in a blocked region.


**Value:** 6

### PublisherIneligible

The publisher is ineligible to receive ads because they have not met the
publisher eligibility requirements.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
