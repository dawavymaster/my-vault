---
title: AssetTypeVerification — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AssetTypeVerification.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetTypeVerification.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AssetTypeVerification

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AssetTypeVerification.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the asset type verification mode.


Determines the asset type verification mode used when calling
[Humanoid:ApplyDescriptionAsync()](../classes/Humanoid.md) or
[Players:CreateHumanoidModelFromDescriptionAsync()](../classes/Players.md). This verification
mode determines if the method will load models or not. Loading models can be
insecure if it's possible for malicious users to trick your game into loading
unexpected models that you own which may include malicious scripts. You should
set this to `Always` unless you want to load non-catalog assets.


## Items

### Default

Use the default behavior for asset type verification.


**Value:** 1

### ClientOnly

Only verify asset types on the client. Asset type verification can not be
turned off on the client.


**Value:** 2

### Always

Always verify the asset types to be loaded and disallow loading models.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
