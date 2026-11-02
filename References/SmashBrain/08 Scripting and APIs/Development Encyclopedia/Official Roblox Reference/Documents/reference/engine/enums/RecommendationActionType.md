---
title: RecommendationActionType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RecommendationActionType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationActionType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RecommendationActionType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RecommendationActionType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the type of action a user took on a recommended item, used when
logging action events via [RecommendationService:LogActionEvent()](../classes/RecommendationService.md).


Action a user performed on a recommended item. Pass as the first argument to
[RecommendationService:LogActionEvent()](../classes/RecommendationService.md) to record interaction signals
used for personalization.


## Items

### AddReaction

The user added a reaction to the item, such as a "like".


**Value:** 0

### RemoveReaction

The user removed a reaction from the item.


**Value:** 1

### Share

The user shared the item.


**Value:** 2

### Report

The user created an abuse report of the item.


**Value:** 3

### Comment

The user commented on the item.


**Value:** 4

### Play

The user joined an experience through the item, or played a mini-game
associated with the item.


**Value:** 5

### Purchase

The user made a purchase from the item.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
