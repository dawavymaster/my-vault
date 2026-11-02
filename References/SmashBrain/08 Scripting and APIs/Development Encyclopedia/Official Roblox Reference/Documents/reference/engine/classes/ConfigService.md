---
title: ConfigService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ConfigService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ConfigService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A game service that gives access to in-experience configuration with updates
in real time.


**ConfigService** exposes methods for getting [ConfigSnapshot](ConfigSnapshot.md) objects.
Configs can only be accessed by game servers, so you can't use
[ConfigService](ConfigService.md) within client scripts.

See [Experience configs](../../../production/configs.md) for an in-depth guide
on managing keys, deploying real-time updates, error handling, limits, and
more.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### ConfigService:ClearTestingValue

Clears current testing value for the given key.


Removes a testing override created by the
[SetTestingValue()](ConfigService.md) function. The
actual configured value will be returned after calling this function.


**Parameters**

- key (`string`): Key of the configuration to clear testing value for.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

### ConfigService:GetConfigAsync

Retrieves a snapshot of the latest configuration.


This function retrieves the latest available configuration as a
[ConfigSnapshot](ConfigSnapshot.md) instance without player targeting. Snapshots can be
refreshed to the latest values by calling
[ConfigSnapshot:Refresh()](ConfigSnapshot.md).

Experiments are not applied since there is no player context.

If configuration fails to load and there is no previously available
configuration, this function throws an error.


**Returns**

- result (`ConfigSnapshot`): A [ConfigSnapshot](ConfigSnapshot.md) instance with the latest configuration.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### ConfigService:GetConfigForPlayerAsync

Retrieves a snapshot of the latest configuration for a specific player.


Retrieves the latest available configuration as a [ConfigSnapshot](ConfigSnapshot.md)
instance targeting to the given player. Snapshots can be refreshed to the
latest values by calling [ConfigSnapshot:Refresh()](ConfigSnapshot.md).

This function applies all experiments running for the player.

If configuration fails to load and there is no previously available
configuration, this function throws an error.


**Parameters**

- player (`Player`): The player to get the configuration for.


**Returns**

- result (`ConfigSnapshot`): A [ConfigSnapshot](ConfigSnapshot.md) instance with the latest configuration
targeted to the player.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

### ConfigService:SetTestingValue

Sets a testing override for the given key.


Sets a testing override for the specified configuration key in the current
server instance. When a testing value is set, calls to
[ConfigSnapshot:GetValue()](ConfigSnapshot.md) for that key will return the testing
value instead of the actual configured value.

Testing values can be cleared by calling the
[ClearTestingValue()](ConfigService.md) function.


**Parameters**

- key (`string`): Key of the configuration to override with a testing value.


- value (`Variant`): Value to set as the testing override.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#configservice) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
