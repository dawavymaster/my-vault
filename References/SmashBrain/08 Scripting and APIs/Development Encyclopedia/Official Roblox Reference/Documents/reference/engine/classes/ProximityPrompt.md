---
title: ProximityPrompt — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ProximityPrompt.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProximityPrompt

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPrompt.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that lets you prompt players to interact with an object in the 3D
world.


The **ProximityPrompt** instance lets you prompt players to interact with an
object in the 3D world, such as opening a door or picking up an item. A
[ProximityPrompt](ProximityPrompt.md) object works when parented to a [BasePart](BasePart.md),
[Attachment](Attachment.md), or [Model](Model.md) (with
[PrimaryPart](Model.md) set) in the workspace. When the player's
character approaches, a UI appears to prompt them for input.

Prompts consist of three primary elements, each of which can be controlled by
the noted properties. The default UI can be swapped out for your own custom
appearance as outlined in [Style](ProximityPrompt.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Prompt-Diagram.png)

<table>
<thead>
  <tr>
    <td>Property</td>
    <td>Description</td>
    <td>Default</td>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>Class.ProximityPrompt.ObjectText|ObjectText</code></td>
    <td>An optional name for the object being interacted with.</td>
    <td></td>
  </tr>
  <tr>
    <td><code>Class.ProximityPrompt.ActionText|ActionText</code></td>
    <td>An optional action name shown to the player.</td>
    <td>Interact</td>
  </tr>
  <tr>
    <td><code>Class.ProximityPrompt.KeyboardKeyCode|KeyboardKeyCode</code></td>
    <td>The keyboard key which will trigger the prompt.</td>
    <td>E</td>
  </tr>
  <tr>
    <td><code>Class.ProximityPrompt.GamepadKeyCode|GamepadKeyCode</code></td>
    <td>The gamepad button which will trigger the prompt.</td>
    <td>ButtonX</td>
  </tr>
</tbody>
</table>

You can connect to proximity prompt events either on the
[ProximityPrompt](ProximityPrompt.md) object itself or globally through
[ProximityPromptService](ProximityPromptService.md). The [ProximityPromptService](ProximityPromptService.md) allows you
to manage all proximity prompt behavior from one location, preventing any need
for duplicate code in your experience.

For more information regarding proximity prompts, see the
[Proximity Prompts](../../../ui/proximity-prompts.md) guide.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

**Code Samples:** ["using-a-proximity-prompt-with-a-seat", "generating-a-custom-proximity-prompt", "healing-proximity-prompt"]

## Properties

### ProximityPrompt.ActionText

The action text shown to the user.


This property determines the action text shown to the user.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.AutoLocalize

Whether the prompt's [ProximityPrompt.ActionText](ProximityPrompt.md) and
[ProximityPrompt.ObjectText](ProximityPrompt.md) will be localized according to the
[ProximityPrompt.RootLocalizationTable](ProximityPrompt.md).


This property determines whether the prompt's
[ProximityPrompt.ActionText](ProximityPrompt.md) and [ProximityPrompt.ObjectText](ProximityPrompt.md)
will be localized according to the
[ProximityPrompt.RootLocalizationTable](ProximityPrompt.md). When set to true,
localization will be applied.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.ClickablePrompt

Whether the prompt can be activated by clicking/tapping on the prompt UI.


This property determines whether the prompt can be activated by
clicking/tapping on the prompt's UI. When set to false, the prompt cannot
be activated by click/tap except on mobile.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.Enabled

Whether or not this prompt should be shown.


This property indicates whether or this [ProximityPrompt](ProximityPrompt.md) should be
shown.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.Exclusivity

Used to customize which prompts can be shown at the same time.


This property is used to customize which prompts can be shown at the same
time.


**Type:** ProximityPromptExclusivity

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.GamepadKeyCode

The gamepad button the player should press to trigger the prompt.


This property determines the gamepad button the player should press to
trigger the [ProximityPrompt](ProximityPrompt.md). Default is
**ButtonX**.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.HoldDuration

The duration, in seconds, that the player must hold the button/key down to
trigger the prompt.


This property indicates the duration, in seconds, that the player must
hold the button/key down to trigger the prompt.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.KeyboardKeyCode

The key the player should press to trigger the prompt.


This property determines the key the player should press to trigger the
[ProximityPrompt](ProximityPrompt.md). Default is <kbd>E</kbd>.


**Type:** KeyCode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.MaxActivationDistance

The maximum distance a Player's [character](Player.md) can be
from the [ProximityPrompt](ProximityPrompt.md) for the prompt to appear.


This property determines the maximum distance a Player's
[character](Player.md) can be from the [ProximityPrompt](ProximityPrompt.md)
for the prompt to appear.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.MaxIndicatorDistance

The maximum distance at which a lightweight indicator for the prompt is
shown, hinting at a nearby interaction before the player is close enough
to trigger it.


The maximum distance a player's [character](Player.md) can be
from the [ProximityPrompt](ProximityPrompt.md) for a lightweight indicator to appear. An
indicator is shown while the player is farther than
[ProximityPrompt.MaxActivationDistance](ProximityPrompt.md) but no farther than
**MaxIndicatorDistance**, hinting that an interaction is nearby before the
prompt itself becomes active.

The default is `0`, which disables the indicator; an indicator only
appears when this property is set to a value greater than `0`. The number
of indicators shown at once is capped by
[ProximityPromptService.MaxIndicatorsVisible](ProximityPromptService.md).


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.ObjectText

An optional property that determines the object name text shown to the
user.


This optional property determines the optional object name text shown to
the user.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.RequiresLineOfSight

Whether the prompt is hidden if the path between the player's
[Camera](Camera.md) and object parented to the [ProximityPrompt](ProximityPrompt.md) is
obstructed.


This property indicates whether the prompt is hidden if the path between
the player's [Camera](Camera.md) and object parented to the
[ProximityPrompt](ProximityPrompt.md) is obstructed. If true, this prompt will only be
shown if there is a clear path from the camera to the object.

The parent [Part](Part.md) or [Model](Model.md) of the prompt will be excluded
from this check.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.RootLocalizationTable

A reference to a [LocalizationTable](LocalizationTable.md) to be used to apply automated
localization to this prompt's [ProximityPrompt.ActionText](ProximityPrompt.md) and
[ProximityPrompt.ObjectText](ProximityPrompt.md).


This property serves as a reference to the [LocalizationTable](LocalizationTable.md) used
to apply automated localization to the prompt's
[ProximityPrompt.ActionText](ProximityPrompt.md) and [ProximityPrompt.ObjectText](ProximityPrompt.md).
In order for this to apply, [ProximityPrompt.AutoLocalize](ProximityPrompt.md) must be
set.

Developers can set this to reference a LocalizationTable anywhere in the
[DataModel](DataModel.md). It is not required to be a child of
[LocalizationService](LocalizationService.md). If there is no translation available in the
referenced table it will look for a translation in the parent of that
table, if it is also a LocalizationTable, and so on.


**Type:** LocalizationTable

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.Style

The style of the prompt's UI.


This property indicates the prompt's style. When set to Custom, no default
UI will be provided.

The provided UI can be swapped out for a custom UI. In order to do this,
set Style to Custom. Then, listen to the
[ProximityPrompt.PromptShown](ProximityPrompt.md) and
[ProximityPrompt.PromptHidden](ProximityPrompt.md) events in a [LocalScript](LocalScript.md),
where developers should create and tear down the UI.

Developers may also use [ProximityPrompt.PromptButtonHoldBegan](ProximityPrompt.md) and
[ProximityPrompt.PromptButtonHoldEnded](ProximityPrompt.md) in order to utilize the
[ProximityPrompt.HoldDuration](ProximityPrompt.md) progress animation feature.


**Type:** ProximityPromptStyle

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.UIOffset

The pixel offset applied to the prompt's UI.


This property indicates the pixel offset applied to the prompt's UI.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI", "Input"]

## Methods

### ProximityPrompt:InputHoldBegin

Fires a signal indicating that the user began pressing the prompt GUI
button.


This function triggers a signal indicating that the user began pressing
the [ProximityPrompt](ProximityPrompt.md) prompt button. It should be used by developers
who wish to customize the prompt and trigger it from a prompt GUI button
press.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI", "Input"]

### ProximityPrompt:InputHoldEnd

Fires a signal indicating that the user ended pressing the prompt GUI
button.


A counterpoint to [ProximityPrompt:InputHoldBegin()](ProximityPrompt.md), this signals
that the user ended pressing the prompt GUI button.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI", "Input"]

## Events

### ProximityPrompt.IndicatorHidden

Fires on the client when a lightweight indicator for the prompt is no
longer shown.


Fires client-side when a lightweight indicator for this
[ProximityPrompt](ProximityPrompt.md) is hidden, which occurs when the player's
[character](Player.md) moves farther than
[ProximityPrompt.MaxIndicatorDistance](ProximityPrompt.md) from the prompt or the prompt
itself becomes active. Use this event to tear down a custom indicator UI.

As with [ProximityPrompt.IndicatorShown](ProximityPrompt.md), indicators only appear
when [ProximityPrompt.MaxIndicatorDistance](ProximityPrompt.md) is set to a value
greater than `0`; it defaults to `0`.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.IndicatorShown

Fires on the client when a lightweight indicator for the prompt becomes
visible.


Fires client-side when a lightweight indicator for this
[ProximityPrompt](ProximityPrompt.md) becomes visible, which occurs when the player's
[character](Player.md) is within
[ProximityPrompt.MaxIndicatorDistance](ProximityPrompt.md) of the prompt but still
farther away than [ProximityPrompt.MaxActivationDistance](ProximityPrompt.md). Listen to
this event to render a custom indicator UI.

Because [ProximityPrompt.MaxIndicatorDistance](ProximityPrompt.md) defaults to `0`,
indicators are disabled unless you set it to a value greater than `0`.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.PromptButtonHoldBegan

Triggered when a player begins holding down the
[key](ProximityPrompt.md)/button connected to a prompt
with a non-zero [ProximityPrompt.HoldDuration](ProximityPrompt.md).


This event triggers when a player begins holding down the
[key](ProximityPrompt.md)/button on a prompt with a
non-zero [ProximityPrompt.HoldDuration](ProximityPrompt.md). One possible usage includes
to animate a hold progress bar.


**Parameters**

- playerWhoTriggered (`Player`): The [Player](Player.md) who begins holding down the prompt button.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.PromptButtonHoldEnded

Triggers when the player ends holding down the button on a prompt with a
non-zero [ProximityPrompt.HoldDuration](ProximityPrompt.md).


This event triggers when the player ends holding down the button on a
prompt with a non-zero [ProximityPrompt.HoldDuration](ProximityPrompt.md). One possible
usage includes to animate a hold progress bar.


**Parameters**

- playerWhoTriggered (`Player`): The player who ended the input hold.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.PromptHidden

Triggers when the [prompt](ProximityPrompt.md) becomes hidden.


This event triggers when the [prompt](ProximityPrompt.md) becomes
hidden. This event is triggered client-side for `LocalScripts`.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.PromptShown

Triggers when the [prompt](ProximityPrompt.md) becomes visible.


This event triggers when the [prompt](ProximityPrompt.md) becomes
visible. This event is triggered client-side for `LocalScripts`.


**Parameters**

- inputType (`ProximityPromptInputType`): The input that triggers the prompt.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.Triggered

Triggered when the prompt
[key](ProximityPrompt.md)/button is pressed, or after a
specified amount of time holding the button, if
[ProximityPrompt.HoldDuration](ProximityPrompt.md) is used.


This event is triggered when the prompt
[key](ProximityPrompt.md)/button is pressed, or after a
specified amount of time holding the button, if
[ProximityPrompt.HoldDuration](ProximityPrompt.md) is used.


**Parameters**

- playerWhoTriggered (`Player`): The [Player](Player.md) who triggered the prompt.


**Security:** None

**Capabilities:** ["UI", "Input"]

### ProximityPrompt.TriggerEnded

Triggers when [key](ProximityPrompt.md)/button is
released, for longer events where the user is required to hold down the
button.


This event is triggered when the
[key](ProximityPrompt.md)/button is released, for longer
events where the user is required to hold down the button (e.g. heal
another player over time.)


**Parameters**

- playerWhoTriggered (`Player`): The [Player](Player.md) who released the key/button, ending the trigger
event.


**Security:** None

**Capabilities:** ["UI", "Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#proximityprompt) — 23 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
