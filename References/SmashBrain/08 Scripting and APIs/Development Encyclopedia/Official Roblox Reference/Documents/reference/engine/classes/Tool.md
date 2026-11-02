---
title: Tool — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Tool.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tool.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Tool

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Tool.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object, such as a weapon, that can be equipped by a [Humanoid](Humanoid.md).


A `Tool` is an object that a [Humanoid](Humanoid.md) object can equip. For players,
they are stored in a [Backpack](Backpack.md) object parented to a [Player](Player.md)
object. In-experience, players may have multiple tools which appear as icons
at the bottom of the screen. Equipping a tool moves it from the
[Backpack](Backpack.md) and into a [Player.Character](Player.md) model in the
[Workspace](Workspace.md). By default, tools are held in the right hand and have a
handle in them, which is a [BasePart](BasePart.md) named `Handle` inside (although
one isn't required if [Tool.RequiresHandle](Tool.md) is `false`). Tools that are
to be provided to (re)spawning players should be stored in the
[StarterPack](StarterPack.md).


**Inherits:** [BackpackItem](BackpackItem.md)

**Descendants:** [Flag](Flag.md)

**Memory Category:** BaseParts

**Code Samples:** ["Explode-Tool-Example", "Sword-Tool-Example"]

## Properties

### Tool.CanBeDropped

Controls whether the player can drop the tool.


The CanBeDropped property controls whether the player can drop the
[Tool](Tool.md).

If true, when the backspace button is pressed, the tool will be parented
to [Workspace](Workspace.md) and removed from the player's [Backpack](Backpack.md). If
false, nothing will happen when backspace is pressed, and the tool will
remain equipped.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Tool.Enabled

Relates to whether or not the tool can be used.


The **Enabled** property relates to whether or not the [Tool](Tool.md) can be
used. This is useful if you want to prevent a player from using a tool,
but don't want to remove it from their [Backpack](Backpack.md).

When set to `true`, the player can use the tool. When set to `false`, the
tool is disabled and the player cannot use it; this prevents the tool from
being activated or deactivated by the [Tool:Activate()](Tool.md) and
[Tool:Deactivate()](Tool.md) methods, and it prevents the
[Tool.Activated](Tool.md) and [Tool.Deactivated](Tool.md) events from firing.


**Code Samples:** ["superjump-tool"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

**Simulationaccess:** true

### Tool.Grip

Stores the tool's "grip" properties as one [CFrame](../datatypes/CFrame.md).


The `Grip` property stores the tool's "grip" properties as a single
[CFrame](../datatypes/CFrame.md). These properties position how the player holds the tool
and include [GripUp](Tool.md), [GripRight](Tool.md),
[GripForward](Tool.md), and [GripPos](Tool.md).


**Code Samples:** ["grip-stick"]

**Type:** CFrame

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

**Simulationaccess:** true

### Tool.GripForward

Represents the `R02`, `R12`, and `R22` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.


One of the properties that specifies a tool's orientation in a character's
hand. This represents the `R02`, `R12`, and `R22` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.

Other tool properties that control how a character holds a tool include
[Tool.GripUp](Tool.md), [Tool.GripRight](Tool.md), and [Tool.GripPos](Tool.md). All
of these properties are stored in a single [CFrame](../datatypes/CFrame.md) in the
[Tool.Grip](Tool.md) property.


**Code Samples:** ["grip-stick"]

**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Tool.GripPos

The positional offset of the tool's weld matrix.


This property controls the positional offset of the tool's weld matrix. It
is one of several properties used to position how the player character
holds the tool.

Other properties that control how a character holds a tool include
[Tool.GripUp](Tool.md), [Tool.GripRight](Tool.md), and [Tool.GripForward](Tool.md).
All of these properties are stored in a single [CFrame](../datatypes/CFrame.md) in the
[Tool.Grip](Tool.md) property.


**Code Samples:** ["grip-stick"]

**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Tool.GripRight

Represents the `R00`, `R10`, and `R20` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.


One of the properties that specifies a tool's orientation in a character's
hand. This represents the `R00`, `R10`, and `R20` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.

Other tool properties that control how a character holds a tool include
[Tool.GripUp](Tool.md), [Tool.GripForward](Tool.md), and [Tool.GripPos](Tool.md).
All of these properties are stored in a single [CFrame](../datatypes/CFrame.md) in the
[Tool.Grip](Tool.md) property.


**Code Samples:** ["grip-stick"]

**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Tool.GripUp

Represents the `R01`, `R11`, and `R21` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.


One of the properties that specifies a tool's orientation in a character's
hand. This represents the `R01`, `R11`, and `R21` values of the grip
[CFrame](../datatypes/CFrame.md) rotation matrix.

Other tool properties that control how a character holds a tool include
[Tool.GripRight](Tool.md), [Tool.GripForward](Tool.md), and
[Tool.GripPos](Tool.md). All of these properties are stored in a single
[CFrame](../datatypes/CFrame.md) in the [Tool.Grip](Tool.md) property.


**Code Samples:** ["grip-stick"]

**Type:** Vector3

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Transform

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Input"]

### Tool.ManualActivationOnly

Controls whether the [Tool](Tool.md) can be activated without executing
[Tool:Activate()](Tool.md).


This property controls whether the [Tool](Tool.md) can be activated without
explicitly executing [Tool:Activate()](Tool.md) in a script.

When set to `true`, the tool will only fire [Tool.Activated](Tool.md) when
[Tool:Activate()](Tool.md) is called. This also suppresses the
[ContextActionService:BindActivate()](ContextActionService.md) function.

When set to `false`, mouse clicks (when the tool is equipped) will also
fire [Tool.Activated](Tool.md).


**Code Samples:** ["sprint-tool"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Tool.RequiresHandle

Determines whether a [Tool](Tool.md) functions without a handle.


This property determines whether a [Tool](Tool.md) functions without a
handle.

A tool has a handle when it contains a child part named **Handle**. Tools
with handles typically require the player equipping them to hold an object
to use them, for instance weapons. Tools without handles typically don't
require the player equipping them to hold anything to use them, for
instance "fly" or "summon" tools.

When set to `true`, the tool will function only with a handle. When set to
`false`, the tool will function even without a handle.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### Tool.ToolTip

Controls the message displayed when the player's mouse hovers over the
tool in their backpack.


The ToolTip property controls the message that will be displayed when the
player's [Mouse](Mouse.md) hovers over the [Tool](Tool.md) in their
[Backpack](Backpack.md).

Generally, the value of this property should describe the what the tool is
or its use. For instance, for a shovel tool, you may choose to set the
ToolTip to:

```lua
tool.ToolTip = "Shovel"
```

or

```lua
tool.ToolTip = "Use to dig"
```

or

```lua
tool.ToolTip = "Shovel - Use to dig"
```


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Methods

### Tool:Activate

Simulates activation of the [Tool](Tool.md).


This function simulates activation of the [Tool](Tool.md). The tool must be
equipped for this function to work.


**Code Samples:** ["invisibility-tool"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### Tool:Deactivate

Simulates deactivation of the [Tool](Tool.md).


This function simulates deactivation of the [Tool](Tool.md). The tool must be
equipped for this function to work.


**Code Samples:** ["invisibility-tool"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

## Events

### Tool.Activated

Fires when the player clicks while the tool is equipped.


This event fires when the player clicks while the [Tool](Tool.md) is
equipped. It is **not** fired if the <kbd>Ctrl</kbd> key is pressed during
the click.

This event is typically used to perform an action when the player uses the
tool, for instance to launch a rocket from a rocket launcher weapon tool.

The below code, when placed in a [LocalScript](LocalScript.md), creates a tool in
the local player's [Backpack](Backpack.md) and prints "Tool activated" when the
player clicks while the created tool is equipped.


**Code Samples:** ["Tool-Activated"]

**Security:** None

**Capabilities:** ["Input"]

### Tool.Deactivated

Fires when the player releases their click while the tool is equipped and
activated.


This event fires when the player releases their click while the
[Tool](Tool.md) is equipped and activated. It is typically used to perform an
action when the player stops using a tool.

The below code, when placed in a [LocalScript](LocalScript.md), creates a tool in
the local player's [Backpack](Backpack.md) and prints "Tool deactivated" when the
player releases their click while the tool is equipped and activated.


**Code Samples:** ["Tool-Deactivated"]

**Security:** None

**Capabilities:** ["Input"]

### Tool.Equipped

Fires when the tool is equipped.


This event fires when a player equips the [Tool](Tool.md) (takes it out of
their [Backpack](https://create.roblox.com/docs/reference/engine/classes/Backpack.md%29).

The opposite of this event, [Tool.Unequipped](Tool.md), can be used to
determine when the player unequips the tool by putting it in their
backpack.

Note that this event does **not** fire when [Tool.RequiresHandle](Tool.md) is
enabled and no handle is present.


**Code Samples:** ["Tool-Equipped1"]

**Parameters**

- mouse (`Mouse`): The player's mouse.


**Security:** None

**Capabilities:** ["Input"]

### Tool.Unequipped

Fires when the tool is unequipped.


This event fires when a player unequips the [Tool](Tool.md) (puts it in their
[Backpack](https://create.roblox.com/docs/reference/engine/classes/Backpack.md%29).

The opposite of this event, [Tool.Equipped](Tool.md), can be used to
determine when the player equips the tool by taking it out of their
backpack.

Note that this event does **not** fire when [Tool.RequiresHandle](Tool.md) is
enabled and no handle is present.


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#tool) — 16 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
