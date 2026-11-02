---
title: Proximity prompts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/proximity-prompts.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/proximity-prompts.md
license: CC-BY-4.0 prose; MIT code samples
---

# Proximity prompts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/proximity-prompts.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[ProximityPrompt](../reference/engine/classes/ProximityPrompt.md) objects
encourage user interaction to trigger an action when they approach in-game
objects such as doors, light switches, and buttons. Using this object, you can:

- Indicate what objects a user can interact with in the game.
- Display the action a user can take on the object, then trigger the action through user input such as pressing or holding a key.
- Display the correct input for all input types, such a keyboard, gamepad, and touchscreen keys.

[Upstream media: User interacting with proximity prompts to perform actions in the game.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Showcase.mp4)




See the [Dungeon Delve](https://www.roblox.com/games/6074153281/Dungeon-Delve) sample place for the fully working proximity prompt examples shown in the video above.



## Create proximity prompts

You must parent proximity prompts to the part, model, or attachment that you want a user to interact with. To add a proximity prompt to a [BasePart](../reference/engine/classes/BasePart.md), [Model](../reference/engine/classes/Model.md), or [Attachment](../reference/engine/classes/Attachment.md) object:

1. In the [Explorer](../studio/explorer.md) window, hover over the [BasePart](../reference/engine/classes/BasePart.md), [Model](../reference/engine/classes/Model.md), or [Attachment](../reference/engine/classes/Attachment.md) and click the &CirclePlus; button. A contextual menu displays.
1. From the menu, insert a **ProximityPrompt**.

   [Upstream media: Explorer hierarchy showing a ProximityPrompt parented to an Attachment](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/ProximityPrompt-New.png)

## Customize proximity prompts

You can customize a proximity prompt based on how you want it to [appear](#appearance), when you want it to be [visible](#visibility), and what you want a user to do to [trigger the action](#interactivity).

### Appearance

Proximity prompts need to communicate three things:

- The **object** that a user can interact with.
- The **action** that triggers when they interact with the proximity
  prompt.
- The **key** that a user must press or hold.

You can specify these through the following properties:

- [ObjectText](../reference/engine/classes/ProximityPrompt.md) An optional name for the object a user can interact with.
- [ActionText](../reference/engine/classes/ProximityPrompt.md) An optional name for the action a user will trigger.
- [KeyboardKeyCode](../reference/engine/classes/ProximityPrompt.md) The keyboard key a user must press or hold to trigger the action.
- [GamepadKeyCode](../reference/engine/classes/ProximityPrompt.md) The gamepad key a user must press or hold to trigger the action.

  [Upstream media: Diagram indicating basic elements of a ProximityPrompt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Prompt-Diagram.png)

### Visibility

You can control when the proximity prompt is visible through its [MaxActivationDistance](../reference/engine/classes/ProximityPrompt.md), [RequiresLineOfSight](../reference/engine/classes/ProximityPrompt.md), and [Exclusivity](../reference/engine/classes/ProximityPrompt.md) properties.

#### MaxActivationDistance

The [MaxActivationDistance](../reference/engine/classes/ProximityPrompt.md) property allows you to define the range from around the [ProximityPrompt](../reference/engine/classes/ProximityPrompt.md) object that activates the visibility of the proximity prompt. Once a user's character enters that range, the proximity prompt becomes visible.

[Upstream media: Diagram indicating how a character](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/MaxActivationDistance.jpg)

#### RequiresLineOfSight

The [RequiresLineOfSight](../reference/engine/classes/ProximityPrompt.md) property activates the visibility of the proximity prompt when there's a clear path from the **camera** to the [ProximityPrompt](../reference/engine/classes/ProximityPrompt.md) object. By default, this property is set to true.

[Upstream media: Video showing how player](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/RequiresLineOfSight.mp4)


#### Exclusivity

If a user's character is within range of multiple proximity prompts, each proximity prompt's visibility depends on which proximity prompt the camera is pointing at, as well as each proximity prompt's [Exclusivity](../reference/engine/classes/ProximityPrompt.md) property value.





### OnePerButton





[Upstream media: ProximityPrompt objects set to exclusivity of OnePerButton](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Exclusivity-OnePerButton.jpg)

Only one proximity prompt is visible per input keycode. If multiple in-range proximity prompts use different keycodes, they are all visible. However, if multiple in-range proximity prompts use the same keycode, only one proximity prompt is visible at any given time, depending on the camera's view direction.








### OneGlobally





[Upstream media: ProximityPrompt objects set to exclusivity of OneGlobally](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Exclusivity-OneGlobally.jpg)

If multiple proximity prompts are set to this exclusivity, only one prompt is visible at any given time, regardless of the character's proximity or the prompt's keycode. The camera's view direction determines which proximity prompt is visible, useful for minimizing prompt distraction when there are several in an area.








### AlwaysShow





[Upstream media: ProximityPrompt objects set to exclusivity of AlwaysShow](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/Exclusivity-AlwaysShow.jpg)

Proximity prompts are always visible when in range, assuming no other factors prevent them from being visible. Be cautious when using this setup, as all visible prompts using the same keycode will trigger on a player's input of that keycode.









### Interactivity

You can customize how a user interacts with a proximity prompt through its [HoldDuration](../reference/engine/classes/ProximityPrompt.md) and [ClickablePrompt](../reference/engine/classes/ProximityPrompt.md) properties.

#### HoldDuration

The [HoldDuration](../reference/engine/classes/ProximityPrompt.md) property determines how many seconds a user has to press a key before the proximity prompt's action triggers. If this property has a value of `0`, the proximity prompt's action triggers immediately.

[Upstream media: Video of a proximity prompt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/proximity-prompt/HoldDuration.mp4)


#### ClickablePrompt

The [ClickablePrompt](../reference/engine/classes/ProximityPrompt.md) property specifies if a user can click on a proximity prompt to trigger its action. When set to **true**, a user can interact with the proximity prompt by directly clicking the proximity prompt **or** by pressing the specified key. When set to **false**, a user can only interact with the proximity prompt by pressing the specified key.



  Note that if a user is using a phone or a tablet, they can always interact with the proximity prompt by directly clicking the proximity prompt regardless of the [ClickablePrompt](../reference/engine/classes/ProximityPrompt.md) property's value.



## Script proximity prompts

You can connect to proximity prompt events either on the [ProximityPrompt](../reference/engine/classes/ProximityPrompt.md) object itself or globally through [ProximityPromptService](../reference/engine/classes/ProximityPromptService.md). The [ProximityPromptService](../reference/engine/classes/ProximityPromptService.md) allows you to manage all proximity prompt behavior from one location, preventing any need for duplicate code in your game.

<table>
<thead>
  <tr>
    <th>Event</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[PromptTriggered](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Fires when a player interacts with a proximity prompt (after the duration for a prompt with non-zero [HoldDuration](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt.md%29).</td>
  </tr>
  <tr>
    <td>[PromptTriggerEnded](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Triggers when the player stops interacting with a proximity prompt.</td>
  </tr>
  <tr>
    <td>[PromptButtonHoldBegan](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Fires when a player begins interacting with a proximity prompt with a non-zero [HoldDuration](../reference/engine/classes/ProximityPrompt.md) value.</td>
  </tr>
  <tr>
    <td>[PromptButtonHoldEnded](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Fires when a player stops interacting with a proximity prompt with a non-zero [HoldDuration](../reference/engine/classes/ProximityPrompt.md) value.</td>
  </tr>
  <tr>
    <td>[PromptShown](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Triggers in [LocalScripts](../reference/engine/classes/LocalScript.md) when a proximity prompt is made visible.</td>
  </tr>
  <tr>
    <td>[PromptHidden](../reference/engine/classes/ProximityPromptService.md)</td>
    <td>Triggers in [LocalScripts](../reference/engine/classes/LocalScript.md) when a prompt is hidden.</td>
  </tr>
</tbody>
</table>

The following code sample includes a basic framework for using [ProximityPromptService](../reference/engine/classes/ProximityPromptService.md):

```lua
local ProximityPromptService = game:GetService("ProximityPromptService")

-- Detect when prompt is triggered
local function onPromptTriggered(promptObject, player)

end

-- Detect when prompt hold begins
local function onPromptHoldBegan(promptObject, player)

end

-- Detect when prompt hold ends
local function onPromptHoldEnded(promptObject, player)

end

-- Connect prompt events to handling functions
ProximityPromptService.PromptTriggered:Connect(onPromptTriggered)
ProximityPromptService.PromptButtonHoldBegan:Connect(onPromptHoldBegan)
ProximityPromptService.PromptButtonHoldEnded:Connect(onPromptHoldEnded)
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)
