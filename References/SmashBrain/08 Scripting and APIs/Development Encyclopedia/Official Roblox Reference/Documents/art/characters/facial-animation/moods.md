---
title: Moods — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/facial-animation/moods.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/facial-animation/moods.md
license: CC-BY-4.0 prose; MIT code samples
---

# Moods

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/facial-animation/moods.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A **mood** is a type of facial animation for [dynamic heads](../../../avatar/dynamic-heads/index.md) that loops indefinitely, allowing users to express themselves and react to others with a persistent facial emotion. Moods play simultaneously with other character [default animations](../../../animation/using.md#default-character-animations), such as walking, climbing, and swimming, and if the default animation has a facial animation, the default animation blends with the character's mood.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/moods/Overview-Default-Mood.mp4)

    
Default mood

  

	

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/moods/Overview-Open-Mouth-Mood.mp4)

    
Open mouth mood

  

</GridContainer>



   A mood is a type of facial animation, but not all facial animations are moods. While a mood refers to a specific animation slot that belongs to each character, a facial animation refers to **any** animation that modifies the face channels.



## Create moods

If you have a character model with an animatable head, you can create any mood animation you can think of using the [Face Animation Editor](animate-heads.md#use-the-face-animation-editor). If you don't want to use the [Blocky](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/reference-files/BlockyCharacter.fbx) or [Goblin](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/reference-files/GoblinCharacter.zip) reference character models, you can create or modify an existing model to support animated heads in a third-party modeling software, such as Blender or Maya. For information on how to create an animatable head, see [Create basic heads](create-basic-heads.md).

To create a mood:

1. Add a character model with an animatable head to the viewport.
1. Open the **Face Animation Editor**.

   1. From the toolbar's **Avatar** tab, click **Clip Editor**. The [Animation Editor](../../../animation/editor.md) window displays.
   1. In the viewport, select your character model with an animatable head.
   1. In the editor's [track list](../../../animation/editor.md#interface), click the **Face** button. The **Face Animation Editor** displays to the left of the track list.

1. In the **Face Animation Editor**, adjust sliders for the facial parts you want to manipulate. Animation tracks for each facial part you manipulate automatically display in the track list along with keyframes for your current position in the timeline. The character's face also updates in the viewport.

   - To undo a step on a slider, press <kbd>Ctrl</kbd><kbd>Z</kbd> (<kbd>⌘</kbd><kbd>Z</kbd>).
   - To redo a step on a slider, press <kbd>Ctrl</kbd><kbd>Y</kbd> (<kbd>⌘</kbd><kbd>Y</kbd>).
   - To reset a slider to its default value, right click on the slider. A contextual menu displays. Select **Reset Selected**.

1. When you are finished creating your animation, navigate to the **Media and Playback Controls** and click the **…** button. A pop-up menu displays.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-File-Menu.png)

1. Select **Save** or **Save As** to save the mood animation. The animation displays in the **Explorer** window as a child of the **AnimSaves** object (itself a child of the rig).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/moods/HappyMood.png)

1. <Chip label="OPTIONAL" size="small" variant="outlined" /> To assign an asset ID to your mood animation and save it to the [Toolbox](../../../projects/assets/toolbox.md) to use across your games,

   1. In the **Explorer** window, right-click on your new mood animation. A contextual menu displays.
   1. Select **Save to Roblox**. The **Asset Configuration** window displays.
   1. Fill in the following fields:

      - **Title**: A name for your plugin.
      - **Description**: A description that describes what a potential user should expect the plugin to do.
      - **Creator**: The creator you'd like to attribute as the creator of the plugin.

   1. Click the **Submit** button. After a moment, the Asset Configuration dialog displays your mood's [Animation.AnimationID](../../../reference/engine/classes/Animation.md) that you can use to set the mood to characters within your games.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/moods/Animation-ID.png)

## Set moods

Every character with an animatable head has a child **Animate** [LocalScript](../../../reference/engine/classes/LocalScript.md) with a child **mood** [StringValue](../../../reference/engine/classes/StringValue.md) that contains the mood animation that plays on the character's head. The mood animation's default [Animation.AnimationID](../../../reference/engine/classes/Animation.md) plays a smiling animation, but you can change the character's mood to something else by either directly editing the [Animation.AnimationID](../../../reference/engine/classes/Animation.md) within the mood [StringValue](../../../reference/engine/classes/StringValue.md), or using the [HumanoidDescription](../../../reference/engine/classes/HumanoidDescription.md) system.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/dynamic-heads/moods/animate-localscript-hierarchy.jpg)



   The code for playing moods doesn't occur in the  **Animate** [LocalScript](../../../reference/engine/classes/LocalScript.md), but in a hidden, internal Roblox script. While you can't edit this internal script, the **mood** [StringValue](../../../reference/engine/classes/StringValue.md) allows you to interact with it in order to customize moods within your games.



### Edit AnimationIds

You can set a specific mood for each character within your game by editing their mood's [Animation.AnimationID](../../../reference/engine/classes/Animation.md) whenever a user triggers an event. For example, the following [Script](../../../reference/engine/classes/Script.md) edits any previously set mood to an animation that [opens the character's mouth](https://www.roblox.com/library/7715145252/moods-11-FaceAnimation) as soon as the user enters the game:

```lua
local Players = game:GetService("Players")

local function onCharacterAdded(character)
	local humanoid = character:WaitForChild("Humanoid")
	local animateScript = character:WaitForChild("Animate")
	animateScript.mood.Animation1.AnimationId = "rbxassetid://7715145252" -- Mood
end

local function onPlayerAdded(player)
	player.CharacterAppearanceLoaded:Connect(onCharacterAdded)
end

Players.PlayerAdded:Connect(onPlayerAdded)
```

### Use the HumanoidDescription

You can also use the [HumanoidDescription](../../../reference/engine/classes/HumanoidDescription.md) system to find user characters and edit their [AnimationIDs](../../../reference/engine/classes/Animation.md) for any default animation. For example, the following [Script](../../../reference/engine/classes/Script.md) edits any previously set mood to an animation that gives the character a [half-smile](https://www.roblox.com/catalog/10725833199/Chiseled-Good-Looks-Mood) on the left-side of their face whenever their character is idling:

```lua
local humanoid = player.Character and player.Character:FindFirstChildWhichIsA("Humanoid")
if humanoid then
	local descriptionClone = humanoid:GetAppliedDescription()
	descriptionClone.IdleAnimation = 10725833199
	-- Apply modified "descriptionClone" to humanoid
	humanoid:ApplyDescription(descriptionClone)
end
```

## Disable moods

To disable moods from your game, you can delete the mood object underneath the **Animate** [LocalScript](../../../reference/engine/classes/LocalScript.md). For example, the following [Script](../../../reference/engine/classes/Script.md) removes every character's **mood** [StringValue](../../../reference/engine/classes/StringValue.md) as soon as they join the game:

```lua
local Players = game:GetService("Players")

local function onCharacterAdded(character)
	local humanoid = character:WaitForChild("Humanoid")
	local animateScript = character:WaitForChild("Animate")
	animateScript.mood:Destroy()
end

local function onPlayerAdded(player)
	player.CharacterAppearanceLoaded:Connect(onCharacterAdded)
end

Players.PlayerAdded:Connect(onPlayerAdded)
```

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
