---
title: ConfigSnapshot — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ConfigSnapshot.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigSnapshot.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ConfigSnapshot

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigSnapshot.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A snapshot of configuration values at a given version. Can be player-specific.


An object with the configuration values at a specific version. A snapshot can
be targeted to a single player to apply experimentation values. This is
returned by [ConfigService:GetConfigAsync()](ConfigService.md) and
[ConfigService:GetConfigForPlayerAsync()](ConfigService.md).

For more information, see
[Experience configs](../../../production/configs.md).


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### ConfigSnapshot.Error

Populated if snapshot was in an error state.


Populated if snapshot was in an error state.


**Type:** ConfigSnapshotErrorState

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### ConfigSnapshot.Outdated

If true, indicates the snapshot is outdated and can be refreshed to newer
values.


If true, indicates the snapshot is outdated and can be refreshed to newer
values.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### ConfigSnapshot:GetValue

Returns the value for the given key.


Returns the value for the provided key in the snapshot.


**Parameters**

- key (`string`): Key of the configuration to get the value for.


**Returns**

- result (`Variant`): The value of the configuration for the given key.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ConfigSnapshot:GetValueChangedSignal

Returns a signal that fires when the value for the given key changes due
to a refresh.


Returns a signal that fires when the value for the provided key changes
after calling [ConfigSnapshot:Refresh()](ConfigSnapshot.md).


**Parameters**

- key (`string`): Key of the configuration to get the change signal for.


**Returns**

- result (`RBXScriptSignal`): A `DataType.RBXScriptSignal` that fires when the value for the given
key changes upon refresh.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### ConfigSnapshot:Refresh

Refreshes the snapshot to the latest configuration values.


Refreshes the snapshot to the latest configuration values from the
service. If not called, the snapshot will continue to reflect the values
at the time it was created or last refreshed.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### ConfigSnapshot.UpdateAvailable

Fires when a newer version of the configuration is available.


Fires when a newer version of the configuration is available than the
current snapshot. You can perform validation and/or call
[ConfigSnapshot:Refresh()](ConfigSnapshot.md) to update to the latest values.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#configsnapshot) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
