---
title: AudioSearchParams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioSearchParams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioSearchParams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioSearchParams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioSearchParams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Instance to be passed to [AssetService:SearchAudioAsync()](AssetService.md) to search for
audio assets.


Instance to be passed to [AssetService:SearchAudioAsync()](AssetService.md) to search for
audio assets.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotReplicated"]

**Memory Category:** Instances

## Properties

### AudioSearchParams.Album

The album the audio asset belongs to.


Searches for audio which belongs to this album. Needs to be an exact
match.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.Artist

The artist that created the audio asset.


Searches for audio which was created by this artist. Needs to be an exact
match.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.AudioSubType

The subtype of the audio asset.


Searches for audio with this subtype, corresponding to the
[AudioSubType](../enums/AudioSubType.md) enum. Defaults to [AudioSubType.Music](../enums/AudioSubType.md).


**Type:** AudioSubType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.AudioSubtype

The subtype of the audio asset.


Searches for audio with this subtype, corresponding to the
[AudioSubType](../enums/AudioSubType.md) enum. Defaults to [AudioSubType.Music](../enums/AudioSubType.md).


**Type:** AudioSubType

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** Use `Class.AudioSearchParams.AudioSubType|AudioSubType` instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.MaxDuration

The maximum duration of the audio asset.


Searches for audio with a duration less than or equal to this value.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.MinDuration

The minimum duration of the audio asset.


Searches for audio with a duration greater than or equal to this value.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.SearchKeyword

The keyword to search for.


Searches for audio relevant to this keyword.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.Tag

The tag of the audio asset.


Searches for audio which has this tag. Needs to be an exact match.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

### AudioSearchParams.Title

The title of the audio asset.


Searches for audio with this title. Needs to be an exact match.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AssetRead"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiosearchparams) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
