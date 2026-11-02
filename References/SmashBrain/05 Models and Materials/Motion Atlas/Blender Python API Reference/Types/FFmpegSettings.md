---
title: "bpy.types.FFmpegSettings"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.FFmpegSettings.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.FFmpegSettings

[Archive index](../INDEX.md) · [Subject route](../Subjects/RNA%20Collections%20and%20Supporting%20Types.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [FFmpegSettings](https://docs.blender.org/api/4.4/bpy.types.FFmpegSettings.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `FFmpegSettings`
- Python name exposed in `bpy.types`: `FFmpegSettings`
- RNA display name: FFmpeg Settings

FFmpeg related settings for the scene

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_scene.cc:6525](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6525) · [preserved source](../Sources/source/blender/makesrna/intern/rna_scene.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property format

Output file container

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"MKV"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MPEG4` | MPEG-4 |  | 2 |
| `MKV` | Matroska |  | 9 |
| `WEBM` | WebM |  | 12 |
| `AVI` | AVI |  | 3 |
| `DV` | DV |  | 5 |
| `FLASH` | Flash |  | 8 |
| `MPEG1` | MPEG-1 |  | 0 |
| `MPEG2` | MPEG-2 |  | 1 |
| `OGG` | Ogg |  | 10 |
| `QUICKTIME` | QuickTime |  | 4 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property codec

FFmpeg codec to use for video output

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"H264"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | No Video | Disables video output, for audio-only renders | 0 |
| `AV1` | AV1 |  | 226 |
| `H264` | H.264 |  | 27 |
| `H265` | H.265 / HEVC |  | 173 |
| `WEBM` | WebM / VP9 |  | 167 |
| `DNXHD` | DNxHD |  | 99 |
| `DV` | DV |  | 24 |
| `FFV1` | FFmpeg video codec #1 |  | 33 |
| `FLASH` | Flash Video |  | 21 |
| `HUFFYUV` | HuffYUV |  | 25 |
| `MPEG1` | MPEG-1 |  | 1 |
| `MPEG2` | MPEG-2 |  | 2 |
| `MPEG4` | MPEG-4 (divx) |  | 12 |
| `PNG` | PNG |  | 61 |
| `QTRLE` | QuickTime Animation |  | 55 |
| `THEORA` | Theora |  | 30 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property video_bitrate

Video bitrate (kbit/s)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property minrate

Rate control: min rate (kbit/s)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property maxrate

Rate control: max rate (kbit/s)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `-2147483648`
- `hard_max`: `2147483647`
- `soft_min`: `-10000`
- `soft_max`: `10000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property muxrate

Mux rate (bits/second)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `100000000`
- `soft_min`: `0`
- `soft_max`: `100000000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property gopsize

Distance between key frames, also known as GOP size; influences file size and seekability

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `500`
- `soft_min`: `0`
- `soft_max`: `500`
- `step`: `1`
- `default`: `25`
- `default_array`: `[]`

### property max_b_frames

Maximum number of B-frames between non-B-frames; influences file size and seekability

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `16`
- `soft_min`: `0`
- `soft_max`: `16`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property use_max_b_frames

Set a maximum number of B-frames

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property buffersize

Rate control: buffer size (kb)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `2000`
- `soft_min`: `0`
- `soft_max`: `2000`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property packetsize

Mux packet size (byte)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `16384`
- `soft_min`: `0`
- `soft_max`: `16384`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property constant_rate_factor

Constant Rate Factor (CRF); tradeoff between video quality and file size

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"MEDIUM"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | Constant Bitrate | Configure constant bit rate, rather than constant output quality | -1 |
| `LOSSLESS` | Lossless |  | 0 |
| `PERC_LOSSLESS` | Perceptually Lossless |  | 17 |
| `HIGH` | High Quality |  | 20 |
| `MEDIUM` | Medium Quality |  | 23 |
| `LOW` | Low Quality |  | 26 |
| `VERYLOW` | Very Low Quality |  | 29 |
| `LOWEST` | Lowest Quality |  | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property ffmpeg_preset

Tradeoff between encoding speed and compression ratio

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"GOOD"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BEST` | Slowest | Recommended if you have lots of time and want the best compression efficiency | 11 |
| `GOOD` | Good | The default and recommended for most applications | 10 |
| `REALTIME` | Realtime | Recommended for fast encoding | 12 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_autosplit

Autosplit output at 2GB boundary

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_lossless_output

Use lossless output for video streams

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property audio_codec

FFmpeg audio codec to use

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | No Audio | Disables audio output, for video-only renders | 0 |
| `AAC` | AAC |  | 86018 |
| `AC3` | AC3 |  | 86019 |
| `FLAC` | FLAC |  | 86028 |
| `MP2` | MP2 |  | 86016 |
| `MP3` | MP3 |  | 86017 |
| `OPUS` | Opus |  | 86076 |
| `PCM` | PCM |  | 65536 |
| `VORBIS` | Vorbis |  | 86021 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property audio_bitrate

Audio bitrate (kb/s)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `32`
- `hard_max`: `384`
- `soft_min`: `32`
- `soft_max`: `384`
- `step`: `1`
- `default`: `192`
- `default_array`: `[]`

### property audio_volume

Audio volume

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[]`

### property audio_mixrate

Audio sample rate (samples/s)

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `8000`
- `hard_max`: `192000`
- `soft_min`: `8000`
- `soft_max`: `192000`
- `step`: `1`
- `default`: `48000`
- `default_array`: `[]`

### property audio_channels

Audio channel count

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"STEREO"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `MONO` | Mono | Set audio channels to mono | 1 |
| `STEREO` | Stereo | Set audio channels to stereo | 2 |
| `SURROUND4` | 4 Channels | Set audio channels to 4 channels | 4 |
| `SURROUND51` | 5.1 Surround | Set audio channels to 5.1 surround sound | 6 |
| `SURROUND71` | 7.1 Surround | Set audio channels to 7.1 surround sound | 8 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [RenderSettings](RenderSettings.md) — property `ffmpeg`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of FFmpegSettings](../../../Capability%20Library/Blender%20Members/Types/FFmpegSettings/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
