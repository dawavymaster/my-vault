---
title: DistanceAttenuationMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DistanceAttenuationMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DistanceAttenuationMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DistanceAttenuationMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DistanceAttenuationMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how an [AudioEmitter](../classes/AudioEmitter.md) attenuates (fades out) as the distance
between the [AudioEmitter](../classes/AudioEmitter.md) and an interacting [AudioListener](../classes/AudioListener.md)
increases.


Determines how an [AudioEmitter](../classes/AudioEmitter.md) attenuates (fades out) as the distance
between the [AudioEmitter](../classes/AudioEmitter.md) and an interacting [AudioListener](../classes/AudioListener.md)
increases. Most values refer to a preset rolloff curve that the
[AudioEmitter](../classes/AudioEmitter.md) will apply over the range given by
[DistanceAttenuationBounds](../classes/AudioEmitter.md). When
set to [DistanceAttenuationMode.Custom](DistanceAttenuationMode.md), the emitter instead uses a
developer-supplied curve given by
[AudioEmitter:SetDistanceAttenuation()](../classes/AudioEmitter.md).


## Items

### Custom

Uses the developer-supplied
[DistanceAttenuation](../classes/AudioEmitter.md) curve for
gain rolloff.


**Value:** 0

### InverseTapered

Volume attenuates according to a hybrid model which follows the
[DistanceAttenuationMode.Inverse](DistanceAttenuationMode.md) model when close to the lower bound
of [AudioEmitter.DistanceAttenuationBounds](../classes/AudioEmitter.md) and the
[DistanceAttenuationMode.LinearSquared](DistanceAttenuationMode.md) model when close to the upper
bound of [AudioEmitter.DistanceAttenuationBounds](../classes/AudioEmitter.md). This is done by
taking the lesser of these two curves, such that the curve mostly follows
an inverse relationship but tapers to silence at the maximum distance.


**Value:** 1

### Linear

Volume attenuates between the bounds of
[AudioEmitter.DistanceAttenuationBounds](../classes/AudioEmitter.md) with a linear relationship.
This is done by computing (`maxDistance` - `distance`) / (`maxDistance` -
`minDistance`), where distance is the `Vector3.Magnitude` between
the [AudioEmitter](../classes/AudioEmitter.md)'s position and the [AudioListener](../classes/AudioListener.md)'s
position.


**Value:** 2

### LinearSquared

Volume attenuates between the bounds of
[AudioEmitter.DistanceAttenuationBounds](../classes/AudioEmitter.md) with a linear-squared
relationship. This is done by squaring the formula used to determine the
volume when using [DistanceAttenuationMode.Linear](DistanceAttenuationMode.md), which creates a
parabolic curve with a steeper fade.


**Value:** 3

### Inverse

Volume attenuates from the lower bound of
[AudioEmitter.DistanceAttenuationBounds](../classes/AudioEmitter.md) in an inverse manner,
mirroring how sounds attenuate in the real world. This is done by
computing (`minDistance`/`distance`), where `distance` is the
`Vector2.Magnitude` between the [AudioEmitter](../classes/AudioEmitter.md)'s position and
the [AudioListener](../classes/AudioListener.md)'s position.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
