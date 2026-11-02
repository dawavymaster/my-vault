---
title: PlayerScripts — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PlayerScripts.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PlayerScripts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerScripts.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container for client-side scripts to be run inside [Player](Player.md) objects
within the [Players](Players.md) service.


`PlayerScripts` is a container object located inside [Player](Player.md) objects
within the [Players](Players.md) service. It is created automatically when a player
joins the game and its main purpose is to contain client scripts copied from
the [StarterPlayerScripts](StarterPlayerScripts.md) container within the [StarterPlayer](StarterPlayer.md)
service.

Unlike the [Backpack](Backpack.md) and [PlayerGui](PlayerGui.md) containers, the
`PlayerScripts` container is not accessible to the server and server‑side
[Script](Script.md) objects will not run when parented to `PlayerScripts`.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Methods

### PlayerScripts:ClearComputerCameraMovementModes

Unregisters all `ComputerCameraMovementMode` enums from the game's
settings menu.


Removes every [ComputerCameraMovementMode](../enums/ComputerCameraMovementMode.md) currently registered on
this [PlayerScripts](PlayerScripts.md) instance, so the in-experience settings menu
offers no computer camera modes until one is registered again with
[PlayerScripts:RegisterComputerCameraMovementMode()](PlayerScripts.md). The call
always notifies the settings menu, which rebuilds its camera-mode options
to reflect the now-empty set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:ClearComputerMovementModes

Unregisters all `ComputerMovementMode` enums from the game's settings
menu.


Removes every [ComputerMovementMode](../enums/ComputerMovementMode.md) currently registered on this
[PlayerScripts](PlayerScripts.md) instance, so the in-experience settings menu offers
no computer movement modes until one is registered again with
[PlayerScripts:RegisterComputerMovementMode()](PlayerScripts.md). The call always
notifies the settings menu, which rebuilds its movement-mode options to
reflect the now-empty set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:ClearTouchCameraMovementModes

Unregisters all `TouchCameraMovementMode` enums from the game's settings
menu.


Removes every [TouchCameraMovementMode](../enums/TouchCameraMovementMode.md) currently registered on this
[PlayerScripts](PlayerScripts.md) instance, so the in-experience settings menu offers
no touch camera modes until one is registered again with
[PlayerScripts:RegisterTouchCameraMovementMode()](PlayerScripts.md). The call always
notifies the settings menu, which rebuilds its camera-mode options to
reflect the now-empty set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:ClearTouchMovementModes

Unregisters all `TouchMovementMode` enums from the game's settings menu.


Removes every [TouchMovementMode](../enums/TouchMovementMode.md) currently registered on this
[PlayerScripts](PlayerScripts.md) instance, so the in-experience settings menu offers
no touch movement modes until one is registered again with
[PlayerScripts:RegisterTouchMovementMode()](PlayerScripts.md). The call always
notifies the settings menu, which rebuilds its movement-mode options to
reflect the now-empty set.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:RegisterComputerCameraMovementMode

Registers that a computer camera movement mode is available to be selected
from the game menu.


Adds `cameraMovementMode` to the set of [ComputerCameraMovementMode](../enums/ComputerCameraMovementMode.md)
options a player can select in the in-experience settings menu on
mouse-and-keyboard devices. A new [PlayerScripts](PlayerScripts.md) instance is
pre-populated with the default computer camera modes
([ComputerCameraMovementMode.Default](../enums/ComputerCameraMovementMode.md),
[ComputerCameraMovementMode.Classic](../enums/ComputerCameraMovementMode.md), and
[ComputerCameraMovementMode.Follow](https://create.roblox.com/docs/reference/engine/enums/ComputerCameraMovementMode.md%29); the first call to this method
clears that default set so that only the modes you explicitly register are
offered, and each later call adds one more. Registering a mode notifies
the settings menu so its list of camera options updates.


**Parameters**

- cameraMovementMode (`ComputerCameraMovementMode`): The [ComputerCameraMovementMode](../enums/ComputerCameraMovementMode.md) to add to the selectable options
in the settings menu.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:RegisterComputerMovementMode

Registers that a computer movement mode is available to be selected from
the game menu.


Adds `movementMode` to the set of [ComputerMovementMode](../enums/ComputerMovementMode.md) options a
player can select in the in-experience settings menu on mouse-and-keyboard
devices. A new [PlayerScripts](PlayerScripts.md) instance is pre-populated with the
default computer movement modes ([ComputerMovementMode.Default](../enums/ComputerMovementMode.md),
[ComputerMovementMode.KeyboardMouse](../enums/ComputerMovementMode.md), and
[ComputerMovementMode.ClickToMove](https://create.roblox.com/docs/reference/engine/enums/ComputerMovementMode.md%29); the first call to this method
clears that default set so that only the modes you explicitly register are
offered, and each later call adds one more. Registering a mode notifies
the settings menu so its list of movement options updates.


**Parameters**

- movementMode (`ComputerMovementMode`): The [ComputerMovementMode](../enums/ComputerMovementMode.md) to add to the selectable options in
the settings menu.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:RegisterTouchCameraMovementMode

Registers that a touch camera movement mode is available to be selected
from the game menu.


Adds `cameraMovementMode` to the set of [TouchCameraMovementMode](../enums/TouchCameraMovementMode.md)
options a player can select in the in-experience settings menu on touch
devices. A new [PlayerScripts](PlayerScripts.md) instance is pre-populated with the
default touch camera modes ([TouchCameraMovementMode.Default](../enums/TouchCameraMovementMode.md),
[TouchCameraMovementMode.Classic](../enums/TouchCameraMovementMode.md), and
[TouchCameraMovementMode.Follow](https://create.roblox.com/docs/reference/engine/enums/TouchCameraMovementMode.md%29); the first call to this method
clears that default set so that only the modes you explicitly register are
offered, and each later call adds one more. Registering a mode notifies
the settings menu so its list of camera options updates.


**Parameters**

- cameraMovementMode (`TouchCameraMovementMode`): The [TouchCameraMovementMode](../enums/TouchCameraMovementMode.md) to add to the selectable options in
the settings menu.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

### PlayerScripts:RegisterTouchMovementMode

Registers that a touch movement mode is available to be selected from the
game menu.


Adds `movementMode` to the set of [TouchMovementMode](../enums/TouchMovementMode.md) options a
player can select in the in-experience settings menu on touch devices. A
new [PlayerScripts](PlayerScripts.md) instance is pre-populated with the default touch
movement modes ([TouchMovementMode.Default](../enums/TouchMovementMode.md),
[TouchMovementMode.Thumbstick](../enums/TouchMovementMode.md), [TouchMovementMode.ClickToMove](../enums/TouchMovementMode.md),
and [TouchMovementMode.DynamicThumbstick](https://create.roblox.com/docs/reference/engine/enums/TouchMovementMode.md%29); the first call to this
method clears that default set so that only the modes you explicitly
register are offered, and each later call adds one more. Registering a
mode notifies the settings menu so its list of movement options updates.


**Parameters**

- movementMode (`TouchMovementMode`): The [TouchMovementMode](../enums/TouchMovementMode.md) to add to the selectable options in the
settings menu.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input", "Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#playerscripts) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
