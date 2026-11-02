---
title: MatchmakingService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MatchmakingService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MatchmakingService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MatchmakingService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MatchmakingService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The service responsible for managing custom matchmaking data.


[MatchmakingService](MatchmakingService.md) is responsible for managing custom matchmaking
attributes. Use it to read and write matchmaking data.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MatchmakingService:GetServerAttribute

Retrieves the value of a specific server attribute.


Retrieves the value of a specific server attribute.


**Parameters**

- name (`string`): The name of the server attribute. Limited to a maximum of 50
characters.


**Returns**

- result (`Tuple`): Returns the server attribute value if the attribute is found and if
the error is `nil`. Otherwise, returns `nil` for the attribute value
and an error message.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### MatchmakingService:InitializeServerAttributesForStudio

Initiates the server attribute schema and its values to test in Studio.


Initiates the server attribute schema and its values to test in Studio.
This method is optional and has no effect when running outside of Studio.


**Parameters**

- serverAttributes (`Dictionary`): An array of attribute name-value pairs.


**Returns**

- result (`Tuple`): Returns `true` if the call succeeded. Otherwise, returns `false` and
an error message.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### MatchmakingService:SetServerAttribute

Assigns a value to a specific server attribute.


Assigns a value to a specific server attribute.


**Code Samples:** ["Matchmaking-Service-Code-Sample"]

**Parameters**

- name (`string`): The name of the server attribute. Limited to a maximum of 50
characters.


- value (`Variant`): The value of the server attribute. Limited to a maximum of 50
characters.


**Returns**

- result (`Tuple`): Returns `true` if the call succeeded. Otherwise, returns `false` and
an error message.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#matchmakingservice) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
