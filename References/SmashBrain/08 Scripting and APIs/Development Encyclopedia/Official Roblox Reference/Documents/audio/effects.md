---
title: Audio effects — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: audio/effects.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/audio/effects.md
license: CC-BY-4.0 prose; MIT code samples
---

# Audio effects

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/audio/effects.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Audio effects non-destructively modify or enhance audio streams. You can apply these effects to make your audio more immersive within your game, such as using an [AudioEqualizer](../reference/engine/classes/AudioEqualizer.md) object to make rain sound muffled, [AudioCompressor](../reference/engine/classes/AudioCompressor.md) object to control a sound's maximum volume, or [AudioReverb](../reference/engine/classes/AudioReverb.md) to add more realistic reflections of sound in interior spaces.

## Apply audio effects

You can apply audio effects to your audio streams by wiring up the effect within your 2D audio or 3D audio setup before it reaches the player's ears. For example, to review the setup instructions in [Audio objects](objects.md#2d-audio), 2D audio requires an audio player to produce the stream, a physical hardware device like a speaker or headphones, and a wire to carry the audio stream from the audio player to the output device.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/audio-objects/2D-Audio-Diagram.png)

If you keep this setup the way it is, the audio stream from the asset ID plays as it was originally recorded. However, if you want to apply an audio effect to this audio stream, you must introduce the audio effect in the middle of the configuration so that the audio stream transmits through the effect before it transmits to the output device.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/effects/AudioEffect-Single.png)

Roblox's modular audio objects also allow you to wire multiple audio players through an audio effect, meaning that you don't have to have multiple audio effect objects with the same settings. This provides a lot of flexibility in how you customize multiple audio sources at once.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/effects/AudioEffect-Multiple.png)

In addition, you can apply multiple audio effects to the same audio stream to further customize your audio. As the audio stream transmits from the audio player to the device output, it's important to note that the order of the audio effects impacts the custom sound. For example, if you were to apply an [AudioChorus](../reference/engine/classes/AudioChorus.md) effect first, then an [AudioDistortion](../reference/engine/classes/AudioDistortion.md) effect second, your custom sound may sound different from a configuration that applies the [AudioDistortion](../reference/engine/classes/AudioDistortion.md) effect before the [AudioChorus](../reference/engine/classes/AudioChorus.md) effect.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/effects/AudioEffect-Layered.png)

Each audio effect you apply has additional properties you can adjust until you achieve the type of sound you desire. For more information on these properties, see each audio effect's API page.

## Types

### Equalizer

[AudioEqualizer](../reference/engine/classes/AudioEqualizer.md) allows for control of the volume of various frequency ranges. This audio effect is useful to highlight or minimize particular elements of audio, such as muffling all audio in your game when a player goes underwater.

<GridContainer numColumns="2">


	
Without [AudioEqualizer](../reference/engine/classes/AudioEqualizer.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioEqualizer](../reference/engine/classes/AudioEqualizer.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/equalizer.mp3)

	</audio>


</GridContainer>

### Compressor

[AudioCompressor](../reference/engine/classes/AudioCompressor.md) reduces the dynamic range of audio by lowering the volume of the highest parts of a source while at the same time raising the overall volume. This audio effect is useful to set a consistent volume for players to hear even if you record audio while whispering or speaking loudly. You can also use this dynamic effect to prioritize audio streams over another through the process of ducking.

<GridContainer numColumns="2">


	
Without [AudioCompressor](../reference/engine/classes/AudioCompressor.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioCompressor](../reference/engine/classes/AudioCompressor.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/compressor.mp3)

	</audio>


</GridContainer>

### Reverb

[AudioReverb](../reference/engine/classes/AudioReverb.md) simulates the effect of sounds bouncing off of several surfaces. This audio effect is useful to simulate more realistic reflections of sounds in interior spaces, such as bouncing a basketball inside a gymnasium, or playing rock music in a stadium.

<GridContainer numColumns="2">


	
Without [AudioReverb](../reference/engine/classes/AudioReverb.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioReverb](../reference/engine/classes/AudioReverb.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/reverb.mp3)

	</audio>


</GridContainer>

### Chorus

[AudioChorus](../reference/engine/classes/AudioChorus.md) simulates the effect of multiple vocals or instruments playing simultaneously by taking the original sound and overlaying copies, each with slight variations in pitch. This audio effect is useful for simulating a robotic or futuristic quality to your audio.

<GridContainer numColumns="2">


	
Without [AudioChorus](../reference/engine/classes/AudioChorus.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioChorus](../reference/engine/classes/AudioChorus.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/chorus.mp3)

	</audio>


</GridContainer>

### Distortion

[AudioDistortion](../reference/engine/classes/AudioDistortion.md) simulates the effect that would occur when overdriving older style audio equipment. This audio effect causes clipping in the sound and adds a general "fuzziness," which is useful for either adding intensity and character to musical instruments.

<GridContainer numColumns="2">


	
Without [AudioDistortion](../reference/engine/classes/AudioDistortion.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioDistortion](../reference/engine/classes/AudioDistortion.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/distortion.mp3)

	</audio>


</GridContainer>

### Echo

[AudioEcho](../reference/engine/classes/AudioEcho.md) causes a sound to repeat on a delay with diminishing volume, simulating the real effect of an echo that bounces off of hard surfaces, such as walls and caves.

<GridContainer numColumns="2">


	
Without [AudioEcho](../reference/engine/classes/AudioEcho.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioEcho](../reference/engine/classes/AudioEcho.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/echo.mp3)

	</audio>


</GridContainer>

### Flanger

[AudioFlanger](../reference/engine/classes/AudioFlanger.md) creates a sweeping or whooshing effect by copying the original audio signal and playing it slightly offset and modulated on top of the original. This audio effect is useful for adding strange, otherworldly digital quality to your audio. For example, you can use it on an air conditioner recording to make a sci‑fi spaceship engine rumble.

<GridContainer numColumns="2">


	
Without [AudioFlanger](../reference/engine/classes/AudioFlanger.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioFlanger](../reference/engine/classes/AudioFlanger.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/flange.mp3)

	</audio>


</GridContainer>

### Pitch Shift

[AudioPitchShifter](../reference/engine/classes/AudioPitchShifter.md) raises or lowers pitch without changing the playback speed. This audio effect is useful for changing the scale of your sounds. You can use it to make small sounds feel huge by pitching them down or conversely pitch sounds up to make an explosion sound more like a balloon pop.

<GridContainer numColumns="2">


	
Without [AudioPitchShifter](../reference/engine/classes/AudioPitchShifter.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioPitchShifter](../reference/engine/classes/AudioPitchShifter.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/pitch-shift.mp3)

	</audio>


</GridContainer>

### Tremolo

[AudioTremolo](../reference/engine/classes/AudioTremolo.md) creates a trembling effect on a sound by varying its volume up and down. This dynamic effect is useful to transform instrument sounds into a wavy, dreamlike quality, or to create swells and dips in weather‑related audio.

<GridContainer numColumns="2">


	
Without [AudioTremolo](../reference/engine/classes/AudioTremolo.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/no-effect.mp3)

	</audio>




  
With [AudioTremolo](../reference/engine/classes/AudioTremolo.md) effect

	

	<audio controls>
	[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/audio/dynamic-effects/tremolo.mp3)

	</audio>


</GridContainer>

### Fader

The [AudioFader](../reference/engine/classes/AudioFader.md) adjusts the volume of audio streams to be either higher or lower. This audio effect is useful to control the volume and audio effects properties of multiple audio streams at once.

### Analyzer

The [AudioAnalyzer](../reference/engine/classes/AudioAnalyzer.md) analyzes volume and frequency contents. This audio effect is useful for getting information to understanding how your audio is working together, both in volume and frequency content.

Related: [Subject index](../../Indexes/audio.md) · [Reference home](../../INDEX.md)
