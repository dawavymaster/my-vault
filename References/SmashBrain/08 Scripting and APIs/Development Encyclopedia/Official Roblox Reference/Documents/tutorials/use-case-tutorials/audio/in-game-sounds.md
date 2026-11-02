---
title: In-game sounds — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/use-case-tutorials/audio/in-game-sounds.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/audio/in-game-sounds.md
license: CC-BY-4.0 prose; MIT code samples
---

# In-game sounds

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/use-case-tutorials/audio/in-game-sounds.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

In addition to background music, in-game audio can enhance a player's experience. This tutorial will cover two forms of in-game sounds: **positional** and **feedback** sounds.

For the first example, you'll create a positional sound for a waterfall. In the second example, a script will be used to play a jingle when players touch a collectable.

## Positional sounds

When a **Sound** object is parented to a part or attachment, it becomes positional. Audio will emit from its location and grow louder as players get closer, as in the case of this waterfall.


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-waterfall-web.mp4)



### Create a sound

1. In any desired part, create a new **Sound** object named **WaterfallSound**.

   <GridContainer numColumns="2">
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-waterfallExample.jpg)
     [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-waterfallSound.png)
   </GridContainer>

2. In the properties, find **SoundId** and change it to this waterfall ambience: `rbxassetid://6564308795`.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-soundID.png)

   

   Custom sounds can be imported using the [Asset Manager](../../../projects/assets/manager.md). Additionally, free sounds uploaded by Roblox and the community can be found using the [Toolbox](../../../projects/assets/toolbox.md).
   


3. For continuous playback when the game starts, toggle **Playing** and **Looped** to be **on**.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-looping.png)

4. Playtest the game to confirm you hear the waterfall ambience.

### Adjust sound distance

Notice when testing, the audio plays immediately, even if the player is far away from the object. Using the roll-off properties, you can modify the distance at which a player hears a sound to create fading effects.

1. Change the [RollOffMaxDistance](../../../reference/engine/classes/Sound.md) to **30**. This property is measured in studs.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-rollOffDistance.png)

2. For a smoother fade, change the **RollOffMode** to **InverseTapered**. This makes approaching the sound feel less sudden.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-rollOffMode.png)

3. Run the project. Notice how sound is only heard near the object.

   
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-waterfall-web.mp4)
   


### Fine tune the roll off

Depending on your needs, you may want to adjust different properties for special effects or increased realism. See the following properties:

- [RollOffMinDistance](../../../reference/engine/classes/Sound.md) - Minimum distance (in studs) a sound decreases in volume.
- [SoundGroup](../../../reference/engine/classes/SoundGroup.md) - Used to adjust and balance volume between groups of sounds, like background music and in-game effects.

## Feedback sounds

Sounds can be played on command using scripts. You can link sounds to events, such as players touching a part or interacting with a menu. Here, you'll create a script that plays a chime whenever players touch collectable objects.


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-collectables.mp4)



### Set up collectables

The remainder of this tutorial uses a pre-made model. This model includes parts and scripts so players can collect gemstones.

1. In a browser, open the [Collectable Gems Model](https://www.roblox.com/library/6564500052/Collectable-Gems) page, and click the **Get** button.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-collectablePage.png)

- From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../../projects/assets/toolbox.md) and select the **Inventory** tab.
- Make sure the dropdown is on **My Models**.
- Select the **Collectable Gems** model to add it into the game.

1. In **SoundService**, create a new **Sound** named **FeedbackSound**.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-createFeedbackSound.png)

2. In FeedbackSound, set the **SoundId** to `rbxassetid://4110925712`- the SoundId of the simple chime downloaded from the model page.

   [alt](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-createFeedbackSound.png)

### Set up the script

1. In **StarterPlayer** ⟩ **StarterPlayerScripts**, create a new local script named **CollectableSounds**.

2. The code below will run the `partTouched` function whenever the player touches a collectable. Copy the code into your script.

   ```lua
   local pickupObjects = workspace.Collectables.Objects
   local objectsArray = pickupObjects:GetChildren()

   local function partTouched(otherPart, objectPart)
   	local whichCharacter = otherPart.Parent
   	local humanoid = whichCharacter:FindFirstChildWhichIsA("Humanoid")

   	if humanoid and objectPart.CanCollide == true then

   	end
   end

   -- Binds every object part to the touch function so it works on all parts
   for objectIndex = 1, #objectsArray do
   	local objectPart = objectsArray[objectIndex]
   	objectPart.Touched:Connect(function(otherPart)
   		partTouched(otherPart, objectPart)
   	end)
   end
   ```

### Play a sound

1. Create a variable for **SoundService**, then another variable to store the **feedback sound**.

   ```lua
   local pickupObjects = workspace.Collectables.Objects
   local objectsArray = pickupObjects:GetChildren()

   local SoundService = game:GetService("SoundService")
   local feedbackSound = SoundService:FindFirstChild("FeedbackSound")

   local function partTouched(otherPart, objectPart)
   ```

2. To play the chime, find the function `partTouched`. Within the if statement, call `feedbackSound:Play()` to play the sound.

   ```lua
   local function partTouched(otherPart, objectPart)
   	local whichCharacter = otherPart.Parent
   	local humanoid = whichCharacter:FindFirstChildWhichIsA("Humanoid")

   	-- Play the sound, once finished, destroy the object
   	if humanoid and objectPart.CanCollide == true then
   		feedbackSound:Play()
   	end
   end
   ```

3. Playtest the game to confirm that when the player touches a collectable, it both disappears and plays a sound.

   
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/tutorials/in-game-sounds/ingameSounds-collectables.mp4)

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)
