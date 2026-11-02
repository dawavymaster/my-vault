---
title: RollOffMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RollOffMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RollOffMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RollOffMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RollOffMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

How [Sounds](../classes/Sound.md) parented to a [BasePart](../classes/BasePart.md) or [Attachment](../classes/Attachment.md)
attenuate (fade out) as the distance between the listener and the parent
increases.


Enum which determines how [Sounds](../classes/Sound.md) parented to a [BasePart](../classes/BasePart.md)
or [Attachment](../classes/Attachment.md) attenuate (fade out) as the distance between the
listener and the parent increases.


## Items

### Inverse

Volume attenuates from [Sound.RollOffMinDistance](../classes/Sound.md) in an inverse
manner, mirroring how sounds attenuate in the real world. This is done
through [Sound.RollOffMinDistance](../classes/Sound.md)/`distance`, where `distance` is
the [Vector3.Magnitude](../datatypes/Vector3.md) between the audio source and the audio
listener.


**Value:** 0

### Linear

Volume attenuates between [Sound.RollOffMinDistance](../classes/Sound.md) and
[Sound.RollOffMaxDistance](../classes/Sound.md) with a linear relationship. This is done
through
([Sound.RollOffMaxDistance](https://create.roblox.com/docs/reference/engine/classes/Sound.md%29/%60distance%60%29/%28%5BSound.RollOffMaxDistance%5D%28../classes/Sound.md%29-%5BSound.RollOffMinDistance%5D%28../classes/Sound.md%29),
where `distance` is the [Vector3.Magnitude](../datatypes/Vector3.md) between the audio
source and the audio listener.


**Value:** 1

### LinearSquare

Volume attenuates between [Sound.RollOffMinDistance](../classes/Sound.md) and
[Sound.RollOffMaxDistance](../classes/Sound.md) with a linear squared relationship. This
is done through squaring `Linear`.


**Value:** 2

### InverseTapered

A hybrid model which follows the `Inverse` model when close to
[Sound.RollOffMinDistance](../classes/Sound.md) and the `LinearSquare` model when close
to [Sound.RollOffMaxDistance](../classes/Sound.md). This is done by taking the lesser of
`Inverse` and `LinearSquare`.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
