---
title: MarkerCurve — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MarkerCurve.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarkerCurve.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MarkerCurve

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarkerCurve.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a list of strings markers in chronological order.


The MarkerCurve instance lets you place markers as string values at certain
times on a timeline. The string at each marker cannot exceed 64 characters and
must only contain printable characters.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### MarkerCurve.Length

Returns the number of markers in the MarkerCurve.


Returns the number of markers in the MarkerCurve.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Animation"]

## Methods

### MarkerCurve:GetMarkerAtIndex

Returns the time and string value of the marker at the provided index.


Returns the time and string value of the marker at the provided index.


**Parameters**

- index (`int`): One-based index of the marker to retrieve, ordered chronologically.
Must be within range or the call throws.


**Returns**

- result (`Dictionary`): A table containing the time and value of the marker at the provided
index.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### MarkerCurve:GetMarkers

Returns the time and string value of all markers in the MarkerCurve.


Returns the time and string value of all markers in the MarkerCurve.


**Returns**

- result (`Array`): An array of tables containing the time and value of all markers in the
MarkerCurve.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### MarkerCurve:InsertMarkerAtTime

Inserts a marker with the provided string value at the provided time.


Inserts a marker with the provided string value at the provided time. The
provided string cannot exceed 64 characters and must only contain
printable characters.


**Parameters**

- time (`float`): Time at which the marker should be added.


- marker (`string`): String value associated with this marker.


**Returns**

- result (`Array`): A table containing a boolean and a number. The boolean is `true` if
the call adds a new marker and `false` if it modifies an existing
marker at the provided time. The number is the index of the added
marker.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### MarkerCurve:RemoveMarkerAtIndex

Remove several markers in the MarkerCurve starting at the provided index.


Remove several markers in the MarkerCurve starting at the provided index.


**Parameters**

- startingIndex (`int`): Index of the first marker to be removed in the MarkerCurve.


- count (`int`): How many markers to remove starting from the startingIndex.


**Returns**

- result (`int`): How many markers were actually removed (can be less than count if the
MarkerCurve was too few markers).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#markercurve) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
