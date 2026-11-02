---
title: GamePassService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GamePassService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamePassService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GamePassService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamePassService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service associated with the legacy game pass system. Use
[MarketplaceService](MarketplaceService.md) for all new work.


The GamePassService is a service that supports legacy game passes using _Asset
IDs_. [MarketplaceService](MarketplaceService.md) should be used for all new game passes.

For more information about game passes, please see
[Game Passes](../../../production/monetization/passes.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### GamePassService:PlayerHasPass

Returns `true` if the [Player](Player.md) has the specified **legacy** game
pass. Does not work with new game passes.


This function will not work with new game passes; use
[MarketplaceService:UserOwnsGamePassAsync()](MarketplaceService.md) instead.

This function returns `true` if the [Player](Player.md) has the specified
legacy game pass. The result of this function may be cached, meaning it
should not be relied on to give an up to date result.

See [Passes](../../../production/monetization/passes.md) for further
information.

#### Legacy Game Passes

Historically, game passes on Roblox had an **asset ID** associated with
them. Although such game passes still have an asset ID, they now also have
a **pass ID**. All new game passes created **only** have a pass ID.

Whether you are using an **Asset ID** or a **pass ID** determines which
API members you can use.

<table>
    <thead>
        <tr>
            <td></td>
            <td>Asset ID (Legacy)</td>
            <td>Pass ID (Current)</td>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Verify Ownership</td>
            <td><code>Class.GamePassService:PlayerHasPass()</code></td>
            <td><code>Class.MarketplaceService:UserOwnsGamePassAsync()</code></td>
        </tr>
        <tr>
            <td>Prompt a purchase</td>
            <td><code>Class.MarketplaceService:PromptPurchase()</code></td>
            <td><code>Class.MarketplaceService:PromptGamePassPurchase()</code></td>
        </tr>
        <tr>
            <td>Prompted purchase finished</td>
            <td><code>Class.MarketplaceService.PromptPurchaseFinished</code></td>
            <td><code>Class.MarketplaceService.PromptGamePassPurchaseFinished</code></td>
        </tr>
    </tbody>
</table>


**Code Samples:** ["GamePassService-PlayerHasPass1"]

**Parameters**

- player (`Player`): The [Player](Player.md) for which to check ownership.


- gamePassId (`int64`): The _Asset ID_ of the game pass. This is **not** the _Game Pass ID_
(see above).


**Returns**

- result (`boolean`): Whether the [Player](Player.md) owns the game pass.


**Tags:** ["Yields", "Deprecated"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#gamepassservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
