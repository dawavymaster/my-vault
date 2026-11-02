---
title: GamePassService:PlayerHasPass — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GamePassService/methods/GamePassService:PlayerHasPass
owner: GamePassService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GamePassService.yaml
source_sha256: 6d26da5e23cf9d4887056a10b81aae82fcc050daca4c74b9c93cfb66e34dc5d3
member_sha256: 26f08e52c16c113958e9de83e794f11c88df64ce2d192d7267d5073cbbba40fe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamePassService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GamePassService:PlayerHasPass — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GamePassService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#gamepassservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
GamePassService:PlayerHasPass(player: Player, gamePassId: int64) -> boolean
```

Returns `true` if the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) has the specified **legacy** game
pass. Does not work with new game passes.

This function will not work with new game passes; use
[MarketplaceService:UserOwnsGamePassAsync()](../MarketplaceService/UserOwnsGamePassAsync%20-%20method.md) instead.

This function returns `true` if the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) has the specified
legacy game pass. The result of this function may be cached, meaning it
should not be relied on to give an up to date result.

See [Passes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/passes.md) for further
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

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) for which to check ownership.

**gamePassId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The _Asset ID_ of the game pass. This is **not** the _Game Pass ID_
(see above).

### Returns

**Result 1** — `boolean`

Whether the [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) owns the game pass.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Monetization"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "GamePassService-PlayerHasPass1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GamePassService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GamePassService#PlayerHasPass) · [Exact member record](../../../Records/Members/7c0e174ed67975c3effb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
