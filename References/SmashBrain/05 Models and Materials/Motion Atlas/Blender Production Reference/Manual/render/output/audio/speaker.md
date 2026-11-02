---
title: "Speaker Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/output/audio/speaker.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/speaker.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/speaker.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.Speaker`. ^rst-c2a703ee46382b3d

Reference anchor: `bpy.ops.object.speaker`. ^rst-20566db54c530b6e

# Speaker Objects

Section anchor. ^rst-fddf24d17ed6e914

Speaker objects are used to play sound within the 3D Viewport.
They allow for spatial audio playback, making them useful for animations and interactive scenes.
Once added, a speaker's properties can be adjusted in the Properties editor.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_audio_speaker_objects.png).
Speaker object.

## Playback Time

Section anchor. ^rst-72f4cc9c085a83e9

Unlike other objects, speaker playback timing is not set directly in the properties.
Instead, the [NLA editor](../../../editors/nla/index.md) is used to manage when a speaker plays
using [bpy.ops.nla.soundclip_add](../../../editors/nla/strips.md#^rst-1b6467f0a9d60e2a):

- Sound strips in the NLA editor define when playback starts.
- Newly added speaker objects automatically receive a sound strip at the current frame.
- Multiple sound strips can be used to replay the same speaker at different times.
- Playback continues the length of audio file and does not take into account the length of the sound strip.

## Data Properties

Section anchor. ^rst-af8802f5d9b04123

**UI reference**
:Panel:     **Properties editor → Data**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_output_audio_speaker_properties.png).
> Figure option: :align: right
Speaker properties.

### Sound

Section anchor. ^rst-39597162b05d7aed

**Open**
The [Data-Block Menu](../../../interface/controls/templates/data_block.md) for loading audio files.
There are two properties you can check when loading a sound:

**Cache**
Decodes the sound and stores it in memory for faster playback.
Best suited for short, frequently played sound effects but not for long audio tracks.
**Mono**
Forces the sound to be single-channel.
Required for 3D audio and panning effects since multi-channel files assume premixed spatialization.

**Mute**
Disables the speaker's audio output.
**Volume**
Adjusts the overall loudness of the speaker.
**Pitch**
Alters the playback speed, raising or lowering the pitch.
Higher values speed up playback, while lower values slow it down.

### Distance

Section anchor. ^rst-53ee421e7218abc8

Distance-based volume attenuation controls how the loudness
of a speaker object decreases as the listener moves away.
This effect simulates real-world sound behavior,
making spatial audio more immersive by ensuring that
closer sounds are louder and distant sounds are quieter.

The following settings allow fine-tuning of how sound fades with distance:

**Volume Min, Max**
Defines the minimum and maximum volume based on distance.
The speaker's volume will not go below or above these values, regardless of distance.

**Attenuation**
Controls how strongly volume decreases with distance.
The effect depends on the scene's [Distance Model](../../../scene_layout/scene/properties.md#^rst-25bc9642f7d60ca9).

**Max Distance**
The maximum distance at which volume attenuation calculations apply.
Beyond this distance, the volume remains constant.

**Distance Reference**
The reference distance at which the volume is considered full (1.0).
This should match the distance at which the sound was recorded for accurate playback.

### Cone

Section anchor. ^rst-402833971f3f9f5d

Settings that define the speaker's directional sound behavior.

Imagine a cone with the top at the origin of the speaker object
and the main axis of it facing in the same direction as the speaker.
The speaker emits sound directionally using an inner and an outer cone.
The angles represent their opening angles,
so 360° mean the cone is fully open and there is no directionality anymore.

- **Inside the inner cone**: Full volume is maintained.
- **Between the inner and outer cone**: Volume is interpolated linearly.
- **Outside the outer cone**: Volume is reduced according to the *Outer Cone Volume* setting.

**Angle Outer**
The outer cone angle in degrees.
Outside this cone, the volume is determined by *Outer Cone Volume*.

**Angle Inner**
The inner cone angle in degrees.
Inside this cone, full volume is maintained.

**Outer Cone Volume**
The volume level outside the outer cone.
A lower value makes the sound more directional.

Reference anchor: `object-speaker-properties-animation`. ^rst-7e3769a182b43774

### Animation

Section anchor. ^rst-7460e6670d6d5b11

Controls animation data for scene-level properties, including active [Actions](../../../animation/actions.md)
and their assigned [Slot](../../../animation/actions.md#^rst-8be9d41ca67b8fb0).

See [animation-actions-slots-manual-assign](../../../animation/actions.md#^rst-ee6cfb3601c9bdd7) for more information.

### Custom Properties

Section anchor. ^rst-767d8b4eddbe1646

Create and manage your own properties to store data in the action's data block.
See the [Custom Properties](../../../files/custom_properties.md#^rst-180c031bb6ccd1fb) page for more information.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/output/audio/speaker.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/output/audio/speaker.html)
