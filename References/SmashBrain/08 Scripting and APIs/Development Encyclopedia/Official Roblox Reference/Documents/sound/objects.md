---
title: Sound objects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: sound/objects.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/sound/objects.md
license: CC-BY-4.0 prose; MIT code samples
---

# Sound objects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/sound/objects.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

There is a newer set of [audio objects](../audio/objects.md) that offer more control and address robust use cases. For more information, see [Audio](../audio/index.md).



Audio playback occurs through [Sound](../reference/engine/classes/Sound.md) objects which emit audio within a game. Roblox assigns each [audio asset](../audio/assets.md) a unique ID that you can assign to [Sound](../reference/engine/classes/Sound.md) objects to play a specific sound effect or music track. You can either set this audio to play automatically at runtime, or trigger it to [play from scripts](#script-sound-objects).

To modify playback of multiple [Sound](../reference/engine/classes/Sound.md) objects, you can assign them to a [sound group](groups.md) and control the entire group's volume, as well as apply [dynamic effects](dynamic-effects.md).

## Create sound objects

There are three locations you can create a [Sound](../reference/engine/classes/Sound.md) object, and each location determines how audio emits and volume changes in relation to the user's position within the game.

<table>
<thead>
  <tr>
    <th>Location</th>
    <th>How audio emits</th>
    <th>How volume changes</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Child of a block, sphere, or cylinder [BasePart](../reference/engine/classes/BasePart.md).</td>
    <td>Audio emits outward from the entire surface of the part.</td>
    <td>Volume changes depending on the distance between the user's sound listener and the position of the part, as well as its size.</td>
  </tr>
  <tr>
    <td>Child of an [Attachment](../reference/engine/classes/Attachment.md), [MeshPart](../reference/engine/classes/MeshPart.md), [TrussPart](../reference/engine/classes/TrussPart.md), [WedgePart](../reference/engine/classes/WedgePart.md), or [CornerWedgePart](../reference/engine/classes/CornerWedgePart.md).</td>
    <td>Audio emits outward from the single attachment point or part center.</td>
    <td>Volume changes depending on the distance between the user's sound listener and the attachment/part position.</td>
  </tr>
  <tr>
    <td>Within [SoundService](../reference/engine/classes/SoundService.md) or [Workspace](../reference/engine/classes/Workspace.md).</td>
    <td>Audio emits throughout the game.</td>
    <td>Volume and pan position remain the same regardless of the user's sound listener position or rotation.</td>
  </tr>
</tbody>
</table>

### Positional audio

Positional audio is audio that users can only hear near a specific position within the game. There are two types of positional audio you can utilize: volumetric and point source.

#### Volumetric

Volumetric audio is the most realistic audio option, as it dynamically changes depending on the user's position to the audio source. For example, if the user is within a [BasePart](../reference/engine/classes/BasePart.md) with a child [Sound](../reference/engine/classes/Sound.md) object, audio plays all around the user, similar to music in headphones playing at the same volume in each speaker. When the user exits the part, audio gradually decreases in volume and becomes more directional per speaker, moving around the user's head when their listener rotates. For information on the properties that control how loud your audio is at different distances from the part, see [RollOffMinDistance and RollOffMaxDistance](#rolloffmindistance-and-rolloffmaxdistance).

The size of the [BasePart](../reference/engine/classes/BasePart.md) also affects the audio's volume, as larger [BaseParts](../reference/engine/classes/BasePart.md) produce a wider area in which users can hear the audio and when a user navigates away from a large [BasePart](../reference/engine/classes/BasePart.md), volume decreases slower. The following example displays a [BasePart](../reference/engine/classes/BasePart.md) that is the size of a city with a [Sound](../reference/engine/classes/Sound.md) object playing ambient audio. Users A and B experience the audio differently: user B is closer to the large [BasePart](../reference/engine/classes/BasePart.md), and they mostly hear the audio around the same loudness in both speakers. Conversely, user A is further away from the city, so the audio they hear is quieter and more directional than user B, playing at differing loudness in each of their speakers.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/Volumetric-Sound-Diagram.jpg)

Volumetric audio is useful for any audio that needs to be immersive around a user and change dynamically depending on the user's position, such as a concert stage or ambience zones like rainfall. When you experiment with placing a [Sound](../reference/engine/classes/Sound.md) object on [BaseParts](../reference/engine/classes/BasePart.md) of different sizes and positions from users, you can hear how immersive volumetric audio can be.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/Volumetric-Demo.mp4)


To create a [Sound](../reference/engine/classes/Sound.md) object for volumetric audio:

1. In the **Explorer** window, select **SoundService**.
2. In the **Properties** window, navigate to the **VolumetricAudio** property, then set it to **Enabled**.
3. In the **Explorer** window, hover over a [BasePart](../reference/engine/classes/BasePart.md), then click the ⊕ button. A contextual menu displays.
4. From the menu, insert a **Sound**.
5. In the **Properties** window, navigate to the **SoundId** property and input a valid [audio asset ID](../audio/assets.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Sound-SoundId.png)

6. <Chip label="OPTIONAL" size="small" variant="outlined" /> If you want the audio to start playing when the game begins, enable the **Playing** property.

#### Point source

Contrary to volumetric audio, point source audio only emits from a single point source. This type of audio is useful for explosions, impact noises, electronic devices, and dialogue.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/Sound-Point-Source.mp4)


To create a [Sound](../reference/engine/classes/Sound.md) object for point source audio:

1. In the **Explorer** window, hover over an attachment, truss, wedge, or corner wedge, then click the ⊕ button. A contextual menu displays.
2. From the menu, insert a **Sound**.
3. In the **Properties** window, navigate to the **SoundId** property and input a valid [audio asset ID](../audio/assets.md).
4. <Chip label="OPTIONAL" size="small" variant="outlined" /> If you want the audio to start playing when the game begins, enable the **Playing** property.

### Background audio

Background audio plays at the same volume no matter where the user travels within your game. This type of audio is useful for music that you want to play for users, especially when you want to create a soundtrack of multiple audio files.

It's best to keep all [Sound](../reference/engine/classes/Sound.md) objects for background audio in a single location of the Workspace for organization purposes as you continue to add and edit audio within your game. The following example stores the new [Sound](../reference/engine/classes/Sound.md) object under the [SoundService](../reference/engine/classes/SoundService.md) container, as this service determines how [Sound](../reference/engine/classes/Sound.md) objects play in games.

To create a [Sound](../reference/engine/classes/Sound.md) object for background audio:

1. In the **Explorer** window, hover over **SoundService**, then click the ⊕ button. A contextual menu displays.
2. From the menu, insert a **Sound**.
3. In the **Properties** window, navigate to the **SoundId** property and input a valid [audio asset ID](../audio/assets.md).
4. <Chip label="OPTIONAL" size="small" variant="outlined" /> If you want the audio to start playing when the game begins, enable the **Playing** property.
5. <Chip label="OPTIONAL" size="small" variant="outlined" /> If this [Sound](../reference/engine/classes/Sound.md) object is the only track you want to play in the place, enable its **Looped** property.

## Customize sound objects

[Sound](../reference/engine/classes/Sound.md) object properties work together to influence how users experience your audio, such as:

- How loud they hear specific audio individually and in relation to one another ([Volume](#volume)).
- How they perceive volume when they move away from the audio source ([RollOffMinDistance](#rolloffmindistance-and-rolloffmaxdistance), [RollOffMaxDistance](#rolloffmindistance-and-rolloffmaxdistance), and [RollOffMode](#rolloffmode))
- What part of the audio they can listen to ([TimePosition](#timeposition)).
- How fast and at what pitch they hear it ([PlaybackSpeed](#playbackspeed)).
- If the audio automatically replays upon completion ([Looped](#looped)).

### Volume

The [Volume](../reference/engine/classes/Sound.md) property allows you to set the volume of your audio anywhere from `0` (silence) to `10` (booming). If you want to change the volume of multiple [Sound](../reference/engine/classes/Sound.md) objects at once, parent them under a [sound group](groups.md).



  If your source audio is sufficiently loud, you likely don't need to increase the volume to more than `2`, as this property is multiplicative. For example: a [Volume](../reference/engine/classes/Sound.md) value of `4` is four times as loud than a [Volume](../reference/engine/classes/Sound.md) value of `1`, so if your source audio was already loud, the audio might become overwhelming to users.



### RollOffMinDistance and RollOffMaxDistance

[RollOffMinDistance](../reference/engine/classes/Sound.md) and [RollOffMaxDistance](../reference/engine/classes/Sound.md) determine the range of how a user perceives volume from positional audio. For volumetric audio, [RollOffMinDistance](../reference/engine/classes/Sound.md) is the minimum distance in studs that audio begins to decrease in volume when the client's listener **moves away** from the parent [BasePart](../reference/engine/classes/BasePart.md), and [RollOffMaxDistance](../reference/engine/classes/Sound.md) property is the maximum distance in studs that a client's listener can hear audio from the surface of the object.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/Sound-Volumetric-RollOff.jpg)

For point source audio, [RollOffMinDistance](../reference/engine/classes/Sound.md) and [RollOffMaxDistance](../reference/engine/classes/Sound.md) work similarly to volumetric audio, but the roll off distance these properties control doesn't surround the object, it only influences the distance outward from the point source.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/Sound-Point-RollOff.jpg)

### RollOffMode

The [RollOffMode](../reference/engine/classes/Sound.md) property allows you to decide how audio fades as the distance between the user's listener and the [Sound](../reference/engine/classes/Sound.md) object's parent increases. You can set this property to one of four values of the [RollOffMode](../reference/engine/enums/RollOffMode.md) enum.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/RollOffMode-Chart.png)

<table>
<thead>
  <tr>
    <th>RollOffMode</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>`Inverse` (default)</td>
    <td>Volume initially fades abruptly from [RollOffMinDistance](../reference/engine/classes/Sound.md), but volume fading becomes more gradual the closer a user is to reaching the [RollOffMaxDistance](../reference/engine/classes/Sound.md). Once they reach the [RollOffMaxDistance](../reference/engine/classes/Sound.md), the audio falls silent.</td>
  </tr>
  <tr>
    <td>`Linear`</td>
    <td>Volume fades linearly between [RollOffMinDistance](../reference/engine/classes/Sound.md) and [RollOffMaxDistance](../reference/engine/classes/Sound.md). Once a user reaches the [RollOffMaxDistance](../reference/engine/classes/Sound.md), the audio falls silent.</td>
  </tr>
  <tr>
    <td>`InverseTapered`</td>
    <td>Volume follows the inverse model when close to [RollOffMinDistance](../reference/engine/classes/Sound.md) and the linear square model when a user is close to [RollOffMaxDistance](../reference/engine/classes/Sound.md). Audio approaches silence at the maximum distance point.</td>
  </tr>
  <tr>
    <td>`LinearSquare`</td>
    <td>Volume fades between [RollOffMinDistance](../reference/engine/classes/Sound.md) and [RollOffMaxDistance](../reference/engine/classes/Sound.md) with a linear squared relationship. Audio approaches silence at the maximum distance point.</td>
  </tr>
</tbody>
</table>



  For most `Inverse` and `Linear` [RollOffMode](../reference/engine/classes/Sound.md) types, low [RollOffMaxDistance](../reference/engine/classes/Sound.md) values cause audio to abruptly cut off when the listener reaches the [RollOffMaxDistance](../reference/engine/classes/Sound.md). If you want your audio to gradually decrease in volume, set a higher [RollOffMaxDistance](../reference/engine/classes/Sound.md) value.



### PlaybackSpeed

The [PlaybackSpeed](../reference/engine/classes/Sound.md) property allows you to determine the speed your audio plays. For example, if you set the [PlaybackSpeed](../reference/engine/classes/Sound.md) to a value of **2**, your audio plays twice as fast and one octave higher in pitch. Similarly, if you set it to a value of **0.5**, your audio plays twice as slow and one octave lower in pitch.

<table>
<tbody>
  <tr>
    <td><audio controls>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/CarHorn_HalfSpeed.mp3)

</audio></td>
    <td><audio controls>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/CarHorn_NormalSpeed.mp3)
</audio></td>
    <td><audio controls>
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/sound-objects/CarHorn_DoubleSpeed.mp3)

</audio></td>
  </tr>
  <tr>
    <td>[PlaybackSpeed](../reference/engine/classes/Sound.md) = 0.5</td>
    <td>[PlaybackSpeed](../reference/engine/classes/Sound.md) = 1.0</td>
    <td>[PlaybackSpeed](../reference/engine/classes/Sound.md) = 2.0</td>
  </tr>
</tbody>
</table>

### TimePosition

The [TimePosition](../reference/engine/classes/Sound.md) property displays, in seconds, what position within the audio sample a user is currently hearing. This property is useful for either only playing a section of the audio sample, or triggering an event to occur once audio reaches a specific position. For example, the following code sample causes a particle emitter to emit a white ring particle above a part within a limited time range of an audio track.

```lua
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

-- Create a new part
local part = Instance.new("Part")
part.Anchored = true
part.Color = Color3.new(0.75, 0.2, 0.5)
part.Size = Vector3.new(2, 1, 2)
part.Material = Enum.Material.Neon
part.Position = Vector3.new(0, 4, 0)
part.Parent = Workspace

-- Create an attachment on the part
local attachment = Instance.new("Attachment")
attachment.Position = Vector3.new(0, 0.5, 0)
attachment.Parent = part

-- Create a particle emitter on the attachment
local emitter = Instance.new("ParticleEmitter")
emitter.Rate = 5
emitter.Lifetime = NumberRange.new(1.5, 1.5)
emitter.Texture = "rbxassetid://1266170131"
emitter.Speed = NumberRange.new(1, 1)
emitter.Size = NumberSequence.new{NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(1, 6)}
emitter.Transparency = NumberSequence.new{NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.25, 0), NumberSequenceKeypoint.new(1, 1)}
emitter.Orientation = Enum.ParticleOrientation.VelocityPerpendicular
emitter.Parent = attachment

-- Create a sound on the attachment
local sound = Instance.new("Sound")
sound.SoundId = "rbxassetid://1835405646"
sound.Parent = attachment

-- Play the sound
sound:Play()

-- Start checking if emitter should be enabled
RunService.Heartbeat:Connect(function()
	-- Enable the emitter within a time range of the audio; otherwise disable it
	emitter.Enabled = sound.TimePosition >= 5 and sound.TimePosition < 20
end)
```

### Looped

The [Looped](../reference/engine/classes/Sound.md) property allows you to repeat audio after it has finished playing. When set to `true`, the [Sound](../reference/engine/classes/Sound.md) object's audio plays again. This is useful to apply to [background audio](#background-audio) to ensure your game never has abrupt silence.

## Script sound objects

### Play audio contextually

Aside from auto-playing audio through the [Sound](../reference/engine/classes/Sound.md) object's [Playing](../reference/engine/classes/Sound.md) property, you can play audio contextually from a [LocalScript](../reference/engine/classes/LocalScript.md) by calling [Play()](../reference/engine/classes/Sound.md) on the corresponding [Sound](../reference/engine/classes/Sound.md) object. For example:

```lua
local Workspace = game:GetService("Workspace")

local sound = Instance.new("Sound")
sound.SoundId = "rbxassetid://9120386436"
sound.Looped = true
sound.Parent = Workspace
sound:Play()
```

Alternatively, if the place will feature multiple tracks, you can play a specific track from a client script:

```lua
local SoundService = game:GetService("SoundService")

local musicTrack = SoundService:FindFirstChild("LucidDream")
if musicTrack not musicTrack.IsPlaying then
	musicTrack:Play()
end
```

### Play interface audio

You can play interface audio for [GuiObjects](../reference/engine/classes/GuiObject.md) such as [buttons](../ui/buttons.md) by hooking up a [Sound](../reference/engine/classes/Sound.md) object to the [Activated](../reference/engine/classes/GuiButton.md) event listener. This lets you provide auditory feedback to users, such as when they hover over or press it.

To play a [Sound](../reference/engine/classes/Sound.md) object's audio when a user activates a [TextButton](../reference/engine/classes/TextButton.md) or [ImageButton](../reference/engine/classes/ImageButton.md):

1. In the [Explorer](../studio/explorer.md) window, hover over the [TextButton](../reference/engine/classes/TextButton.md) or [ImageButton](../reference/engine/classes/ImageButton.md), then click the ⊕ button. A contextual menu displays.
2. From the menu, insert either a [LocalScript](../reference/engine/classes/LocalScript.md) or a [Script](../reference/engine/classes/Script.md) with [RunContext](../reference/engine/classes/BaseScript.md) set to [RunContext.Client](../reference/engine/enums/RunContext.md).
3. Paste the following code into the script, then replace `SOUND_NAME` with the name of a [Sound](../reference/engine/classes/Sound.md) object located inside the [SoundService](../reference/engine/classes/SoundService.md) container.

```lua
local SoundService = game:GetService("SoundService")

local button = script.Parent
local sound = SoundService:FindFirstChild("SOUND_NAME")

if not sound.isLoaded then
	sound.Loaded:Wait()
end

local function onButtonActivated()
	if sound and not sound.IsPlaying then
		sound:Play()
	end
end

button.Activated:Connect(onButtonActivated)
```

Related: [Subject index](../../Indexes/sound.md) · [Reference home](../../INDEX.md)
