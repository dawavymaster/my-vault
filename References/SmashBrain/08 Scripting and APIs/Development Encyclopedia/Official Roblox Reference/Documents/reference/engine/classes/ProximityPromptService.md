---
title: ProximityPromptService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ProximityPromptService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ProximityPromptService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ProximityPromptService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows developers to interact with [ProximityPrompt](ProximityPrompt.md) objects in a global
way.


**ProximityPromptService** allows developers to interact with
[ProximityPrompt](ProximityPrompt.md) objects in a global way. It may be more convenient to
listen to events through this service rather than on individual
[ProximityPrompt](ProximityPrompt.md) objects.


**Inherits:** [Instance](Instance.md)

**Tags:** ["Service", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### ProximityPromptService.Enabled

Whether [ProximityPrompts](ProximityPrompt.md) are enabled, and
therefore shown, in-experience.


This property determines whether [ProximityPrompts](ProximityPrompt.md)
are enabled, and therefore shown, in-experience. When false, no prompts
will be shown.

For example, in a round-based system, you can disable prompts at certain
points in the experience to disable proximity-based interactions:


**Code Samples:** ["ProximityPromptService-Enabled"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### ProximityPromptService.MaxIndicatorsVisible

Maximum number of prompt indicators that can be visible at once.


This property sets the maximum number of prompt indicators that can be
visible at the same time. Indicators are lightweight distance hints shown
for [ProximityPrompts](ProximityPrompt.md) when the player is within the
prompt's [MaxIndicatorDistance](ProximityPrompt.md)
but still outside its
[MaxActivationDistance](ProximityPrompt.md).

This property defaults to `16` and is clamped to the range `[0, 64]`.
Because indicators are opt-in per prompt — a prompt's
[MaxIndicatorDistance](ProximityPrompt.md) defaults
to `0`, which disables its indicator — this property has no visible effect
unless at least one prompt sets a non-zero
[MaxIndicatorDistance](ProximityPrompt.md).


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### ProximityPromptService.MaxPromptsVisible

Maximum number of [ProximityPrompts](ProximityPrompt.md) that will be
shown to the player.


This property indicates the maximum number of
[ProximityPrompts](ProximityPrompt.md) that will be shown to the player.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Events

### ProximityPromptService.IndicatorHidden

Triggers client-side when a prompt's indicator becomes hidden.


This event triggers client-side in connected local scripts when the
indicator for a [ProximityPrompt](ProximityPrompt.md) is no longer visible, such as when
the player moves outside the prompt's
[MaxIndicatorDistance](ProximityPrompt.md) or the
prompt is disabled. It is the counterpart to
[IndicatorShown](ProximityPromptService.md) and is
convenient for tearing down custom indicator UI globally rather than
connecting to each individual [ProximityPrompt](ProximityPrompt.md).


**Parameters**

- prompt (`ProximityPrompt`): The prompt whose indicator becomes hidden.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.IndicatorShown

Triggers client-side when a prompt's indicator becomes visible.


This event triggers client-side in connected local scripts when the
indicator for a [ProximityPrompt](ProximityPrompt.md) becomes visible, which happens
when the player moves within the prompt's
[MaxIndicatorDistance](ProximityPrompt.md) but
remains outside its
[MaxActivationDistance](ProximityPrompt.md).
Indicators are opt-in: a prompt only shows one when its
[MaxIndicatorDistance](ProximityPrompt.md) is set
greater than `0` (the default of `0` disables the indicator). Listening on
the service rather than on each [ProximityPrompt](ProximityPrompt.md) is convenient when
implementing custom indicator UI globally.


**Parameters**

- prompt (`ProximityPrompt`): The prompt whose indicator becomes visible.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptButtonHoldBegan

Triggers when the player begins holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button on a
prompt with a non-zero [HoldDuration](ProximityPrompt.md).


This event triggers when the player begins holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button on a
prompt with a non-zero [HoldDuration](ProximityPrompt.md).


**Parameters**

- prompt (`ProximityPrompt`): The prompt that the player begins interacting with.


- playerWhoTriggered (`Player`): The player who holds the key/button.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptButtonHoldEnded

Triggers when the player stops holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button on a
prompt with a non-zero [HoldDuration](ProximityPrompt.md).


This event triggers when the player stops holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button on a
prompt with a non-zero [HoldDuration](ProximityPrompt.md).


**Parameters**

- prompt (`ProximityPrompt`): The prompt that the player stops interacting with.


- playerWhoTriggered (`Player`): The player who releases the held key/button.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptHidden

Triggers client-side when a prompt becomes hidden.


This event triggers client-side in connected local scripts when a prompt
becomes hidden.


**Parameters**

- prompt (`ProximityPrompt`): The prompt instance that becomes hidden.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptShown

Triggers client-side when a prompt becomes visible.


This event triggers client-side in connected local scripts when a prompt
becomes visible.


**Parameters**

- prompt (`ProximityPrompt`): The prompt instance that becomes visible.


- inputType (`ProximityPromptInputType`): The input that triggered the event.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptTriggered

Triggers when the user interacts with this prompt.


This event triggers when the player completes interaction with a prompt,
either when the [KeyboardKeyCode](ProximityPrompt.md)
key/button is pressed, or after a specified amount of time holding the
key/button if the prompt's
[HoldDuration](ProximityPrompt.md) is non-zero.


**Parameters**

- prompt (`ProximityPrompt`): The prompt that the player interacts with.


- playerWhoTriggered (`Player`): The interacting player.


**Security:** None

**Capabilities:** ["Input"]

### ProximityPromptService.PromptTriggerEnded

Triggers when the player stops holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button while
triggering a prompt.


This event triggers when the player stops holding down the
[KeyboardKeyCode](ProximityPrompt.md) key/button while
triggering a prompt. This is intended to allow interactions which require
the player to hold a key/button while something happens in-experience.


**Parameters**

- prompt (`ProximityPrompt`): The prompt that the player stops interacting with.


- playerWhoTriggered (`Player`): The player that releases the key/button.


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#proximitypromptservice) — 11 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
