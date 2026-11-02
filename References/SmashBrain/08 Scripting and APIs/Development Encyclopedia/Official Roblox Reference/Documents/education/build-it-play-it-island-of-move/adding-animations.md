---
title: Add animations — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: education/build-it-play-it-island-of-move/adding-animations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/adding-animations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Add animations

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/education/build-it-play-it-island-of-move/adding-animations.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

To implement animations in-game, use scripts. For this tutorial, you'll implement the previously made victory animation using a pre-made script. Once finished, this animation can be used to celebrate a player's accomplishment, like reaching the end of an obby or finding a secret.

## Script animations

Animations are triggered using **scripts**. One approach is to use events to play animations in a variety of situations, like a player finishing a level, defeating an enemy, or even making an in-game purchase.

### Set up the project

For this project, you'll create parts that when touched, trigger an animation for that player.

1. To organize all parts that will play the animation, add a folder in Workspace (hover over Workspace and click +) named TouchPartFolder.

2. In TouchPartFolder, add a part.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/bipi_t2_showPartsFolder.png)

   Make sure the part is placed where playing the animation would make sense, such as the end of a level or near an object players collect.

   <GridContainer numColumns="2">
     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/bipi_t2_touchedPartExamples_obby.jpg)
       
Example Victory Part

     

     

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/bipi_t2_touchedPartExamples_treasure.jpg)
       
Example Interaction Part

     

   </GridContainer>

3. In StarterPlayer > StarterCharacterScripts, create a LocalScript named TouchPartRegister. Then copy and paste the code below.

   ```lua
   -- Used with "PlayerAnimationFeedback" script to play animations on part touches

   -- Services
   local ReplicatedStorage = game:GetService("ReplicatedStorage")
   local Players = game:GetService("Players")

   local player = Players.LocalPlayer
   local character = player.Character or player.CharacterAdded:Wait()
   local humanoid = character:WaitForChild("Humanoid")
   local canTouch = false

   -- Include feedback animation module
   local PlayerAnimationFeedback = require(ReplicatedStorage:WaitForChild("PlayerAnimationFeedback"))

   -- Function called when a part is touched
   local function onPartTouch(otherPart)
   	if humanoid and canTouch == false then
   		canTouch = true
   		PlayerAnimationFeedback:PlayAnimation()
   		canTouch = false
   	end
   end

   -- On startup, call animation module load function
   PlayerAnimationFeedback:LoadAnimation(humanoid)
   -- Also bind a folder of parts to the "Touched" event to run "onPartTouch()"
   local touchPartFolder = workspace:WaitForChild("TouchPartFolder")
   local touchParts = touchPartFolder:GetChildren()

   for _, touchPart in touchParts do
   	touchPart.Touched:Connect(onPartTouch)
   end
   ```

   This script finds all parts in the TouchPartFolder and gives them `Touched()` events. When fired, the event runs a function that plays an animation for a player.

    

    While this script uses `Touched()`, different events like `MouseClick()` or `Changed()` can also be used. Additionally, your own game events, like awarding a player points can be fired from the TouchPartRegister script. To see an example that can be added, check out the article on Health Pickups for code.
    


4. The next script triggers animations for a player. In ReplicatedStorage, create a new ModuleScript named PlayerAnimationFeedback. Then, copy and paste the code below.

   ```lua
   -- Used with "TouchPartRegister" script to play animations for a player
   local PlayerAnimationFeedback = {}

   local feedbackAnimationTrack
   local ANIMATION_FADE = 0.3
   local ANIMATION_ID = "rbxassetid://YOUR_ANIMATION"

   -- Function to load animation onto player's character
   function PlayerAnimationFeedback:LoadAnimation(humanoid)
   	local feedbackAnimation = Instance.new("Animation")
   	feedbackAnimation.AnimationId = ANIMATION_ID
   	feedbackAnimationTrack = humanoid.Animator:LoadAnimation(feedbackAnimation)
   	feedbackAnimationTrack.Priority = Enum.AnimationPriority.Action
   	feedbackAnimationTrack.Looped = false
   end

   -- Function to play the animation
   function PlayerAnimationFeedback:PlayAnimation()
   	feedbackAnimationTrack:Play(ANIMATION_FADE)
   	task.wait(feedbackAnimationTrack.Length)
   end

   return PlayerAnimationFeedback
   ```

## Play animations

Animations must be identified in a script, loaded, and played.

### Set the animation

The script needs to know which animation to play. To use an exported animation, find its **asset ID** through a web browser. That ID will then allow that animation to be loaded in the script.

1. Open the <a href="https://www.roblox.com/develop?View=24" target="_blank" rel="noopener">Animations</a> section of the Create page.

2. Locate and click an exported animation.

3. Copy its ID from the URL in your browser.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/ccs2020_t2_exportedAnimationWeb_alt.png)

4. In the script, PlayerAnimationFeedback, replace the placeholder, `YOUR_ANIMATION` (Line 8), with the **ID** you copied.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/showAnimationIDScript.gif)

5. Run the project and test that once a player hits the part, you see the animation.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/victoryPose_finalSingleObbyExample_web.mp4)


## Next steps

Below are a few ways to continue learning

### Learn about animation

So far, you've learned how to create animations and add them into games. To continue learning, we recommend visiting the [Animation](../../animation/index.md) overview.

On that page, you'll find useful links to improving animations, such as using the curve editor for smooth movement, or tips in refining animations.

### Animate parts

Additionally, start the optional lesson [Animating Parts](animating-parts.md) to learn how to code tweens, a feature that lets you scale, rotate, and move parts. A sample of the final project is below.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/education/build-it-play-it-island-of-move-intermediate/exampleProject_tweeningButtonDoor.mp4)

Related: [Subject index](../../../Indexes/education.md) · [Reference home](../../../INDEX.md)
