---
title: PointsService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PointsService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PointsService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PointsService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This service controls the points award system used to showcase a player's
achievements and participation throughout Roblox.


The PointsService class controls points.

Points are an award system used to showcase a player's achievements and
participation throughout Roblox. How points are awarded through this service
is at the discretion of the game's developer.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "Deprecated"]

**Deprecation Message:** This class was once used to control an ancient achievement system since
removed and deprecated. It and its members should not be used in new work.


**Memory Category:** Instances

## Methods

### PointsService:AwardPoints

Attempts to award the user with the specified [Player.UserId](Player.md) the
specified number of points.


This function attempts to award the user with the specified
[Player.UserId](Player.md) the specified number of points.

If successful, this function will return the UserId of the user the points
were awarded to, the number of points awarded, the new total number of
points the user has in the game and another value which appears to always
be 0.

This function will cause an error if the specified UserId is not positive
or if the number of points specified is 0.

The function can be used to award a negative number of points to a user
however.


**Code Samples:** ["PointsService-AwardPoints1", "PointsService-AwardPoints"]

**Parameters**

- userId (`int64`): 

- amount (`int`): 

**Returns**

- result (`Tuple`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PointsService:GetAwardablePoints

Returns the number of points the current game has available to award to
players.


This function returns the number of points the current game has available
to award to players.


**Returns**

- result (`int`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PointsService:GetGamePointBalance

Returns the total number of points a player has in the current game.


This function returns the total number of points a player has in the
current game.


**Parameters**

- userId (`int64`): 

**Returns**

- result (`int`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### PointsService:GetPointBalance

Returns the total number of points the given player has across all games.


This function returns the total number of points the given player has
across **_all_** games.


**Parameters**

- userId (`int64`): 

**Returns**

- result (`int`): 

**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### PointsService.PointsAwarded

Fires when points have been successfully awarded to a player, while also
passing along the updated balance of points the player has in the current
game and all games.


This event fires when points have been successfully awarded to a player,
while also passing along the updated balance of points the player has in
the current game and all games.

When a player is awarded points successfully the below example would print
the userId and their new point balance. If, for example, the Roblox
account was awarded thirty points (and had none to begin with)

> User: 1 has now earned 30 (+30) points in the current game, now making
> their total balance

would be printed.


**Code Samples:** ["PointsService-PointsAwarded1", "PointsService-PointsAwarded"]

**Parameters**

- userId (`int64`): 

- pointsAwarded (`int`): 

- userBalanceInGame (`int`): 

- userTotalBalance (`int`): 

**Deprecation Message:** This function was once part of the `PointService` class used to control an
ancient achievement system since removed and deprecated. It should not be
used in new work.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pointsservice) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
