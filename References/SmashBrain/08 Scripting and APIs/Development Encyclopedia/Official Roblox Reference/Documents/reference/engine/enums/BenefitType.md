---
title: BenefitType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/BenefitType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BenefitType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BenefitType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/BenefitType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the type of virtual benefit granted to a user when they purchase a
commerce product through [CommerceService](../classes/CommerceService.md).


The `BenefitType` enum classifies the virtual items that a user receives as
part of a [CommerceService](../classes/CommerceService.md) commerce product purchase. Each benefit
entry returned by [CommerceService:GetCommerceProductInfoAsync()](../classes/CommerceService.md)
includes a `BenefitType` field that identifies whether the granted item is a
developer product, an individual avatar asset, or an avatar bundle.


## Items

### DeveloperProduct

The benefit is a developer product whose receipt is delivered through
[MarketplaceService:BindReceiptHandler()](../classes/MarketplaceService.md) upon purchase of a
commerce product.


**Value:** 0

### AvatarAsset

The benefit is a single avatar asset granted to the user's inventory upon
purchase of a commerce product.


**Value:** 1

### AvatarBundle

The benefit is an avatar bundle granted to the user's inventory upon
purchase of a commerce product.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
