---
title: UserAcquisitionSource — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UserAcquisitionSource.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserAcquisitionSource.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UserAcquisitionSource

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UserAcquisitionSource.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how a player first found the current experience.


The `UserAcquisitionSource` enum describes how a player first found the
current experience.


## Items

### Unknown

Segment data is unavailable.


**Value:** 0

### PendingAttribution

The player started playing recently, and their acquisition source is not
available yet.


**Value:** 1

### HomeRecommendation

The player first joined from a recommendation on the Home page.


**Value:** 2

### ContinueToPlay

The player first joined from the Continue section.


**Value:** 3

### Curation

The player first joined from content curated by Roblox, such as featured
experiences or events.


**Value:** 4

### Friends

The player first joined through a friend.


**Value:** 5

### Search

The player first joined from search results.


**Value:** 6

### Teleport

The player first joined by teleporting from another experience.


**Value:** 7

### Ads

The player first joined from an ad, such as a sponsored ad, search ad, or
portal ad.


**Value:** 8

### HomeOther

The player first joined from a part of the Roblox app other than Home
recommendations, such as Charts or Favorites.


**Value:** 9

### Other

The player first joined from another source, such as a share link, chat,
or a notification.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
