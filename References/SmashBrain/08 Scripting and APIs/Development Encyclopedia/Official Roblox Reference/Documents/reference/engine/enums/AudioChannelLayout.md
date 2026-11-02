---
title: AudioChannelLayout — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AudioChannelLayout.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioChannelLayout.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioChannelLayout

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AudioChannelLayout.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the channel layout of an audio stream.


The `AudioChannelLayout` enum describes the channel layout of an audio stream.
Audio streams contain one or more channels that are intended to be rendered
simultaneously with a particular arrangement of speakers. In general, more
channels impact performance but provide higher spatial quality.


## Items

### Mono

Monaural audio streams contain only one **Center** channel.

[Upstream media: Diagram showing position of channels for Mono layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Mono.jpg)


**Value:** 0

### Stereo

Stereophonic audio streams consist of two channels: **Left** and
**Right**.

[Upstream media: Diagram showing position of channels for Stereo layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Stereo.jpg)


**Value:** 1

### Quad

Quadrophonic audio streams consist of four channels: **Left**, **Right**,
**BackLeft**, and **BackRight**. Quadrophonic streams can encode
forward/backward spatial information that stereo streams might struggle
with.

[Upstream media: Diagram showing position of channels for Quad layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Quad.jpg)


**Value:** 2

### Surround_5

Surround sound audio streams consist of five channels: **Left**,
**Right**, **Center**, **BackLeft**, and **BackRight**. Surround sound
streams encode spatial information with better resolution front and
center.

[Upstream media: Diagram showing position of channels for Surround 5 layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Surround_5.jpg)


**Value:** 3

### Surround_5_1

5.1 surround sound consists of six channels: **Left**, **Right**,
**Center**, **BackLeft**, **BackRight**, and a **Sub** (subsonic)
low‑frequency channel. 5.1 surround sound benefits from low frequencies
being less directional in order to encode higher resolution spatial
information versus simple 5‑channel surround sound.

[Upstream media: Diagram showing position of channels for Surround 5.1 layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Surround_5_1.jpg)


**Value:** 4

### Surround_7_1

7.1 surround sound consists of eight channels: **Left**, **Right**,
**Center**, **SurroundLeft**, **SurroundRight**, **BackLeft**,
**BackRight**, and a **Sub** (subsonic) low‑frequency channel. 7.1
surround sound is an improvement over 5.1 surround sound, offering better
spatial resolution directly to the left and right as well.

[Upstream media: Diagram showing position of channels for Surround 7.1 layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Surround_7_1.jpg)


**Value:** 5

### Surround_7_1_4

7.1.4 surround sound consists of twelve channels: **Left**, **Right**,
**Center**, **SurroundLeft**, **SurroundRight**, **BackLeft**,
**BackRight**, **Sub**, **TopLeft**, **TopRight**, **TopBackLeft**, and
**TopBackRight**. 7.1.4 is the only currently supported channel layout
that encodes height information.

[Upstream media: Diagram showing position of channels for Surround 7.1.4 layout.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Surround_7_1_4.jpg)


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
