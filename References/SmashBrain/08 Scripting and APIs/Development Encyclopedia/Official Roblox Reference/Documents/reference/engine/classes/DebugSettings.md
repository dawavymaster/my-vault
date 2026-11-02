---
title: DebugSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DebugSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DebugSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebugSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DebugSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Collection of various developer-facing diagnostics information.


The DebugSettings allows you to view diagnostics information regarding Roblox.
It is labeled as **Diagnostics** in the Roblox Studio Settings menu.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]

**Memory Category:** Instances

## Properties

### DebugSettings.DataModel

Describes whether a [DataModel](DataModel.md) is actively in memory, as an integer
(where 1 = true, and 0 = false).


Describes whether a [DataModel](DataModel.md) is actively in memory, as an integer
(where 1 = true, and 0 = false).


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Performance

**Serialization:** {"can_load": false, "can_save": true}

### DebugSettings.InstanceCount

The number of instances active in the simulation.


The number of instances active in the simulation.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Performance

**Serialization:** {"can_load": false, "can_save": true}

### DebugSettings.IsScriptStackTracingEnabled

Whether or not a stacktrace is displayed in the output for an error.


Whether or not a stacktrace is displayed in the output for an error.


**Type:** boolean

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Errors

**Serialization:** {"can_load": true, "can_save": true}

### DebugSettings.JobCount

Returns the number of internal DataModel jobs actively being processed.


Returns the number of internal DataModel jobs actively being processed.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Performance

**Serialization:** {"can_load": false, "can_save": true}

### DebugSettings.PlayerCount

The number of players currently in the active game-instance.


The number of players currently in the active game-instance.


**Type:** int

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Performance

**Serialization:** {"can_load": false, "can_save": true}

### DebugSettings.ReportSoundWarnings

Whether or not sound warnings should be reported.


Whether or not sound warnings should be reported.


**Type:** boolean

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Errors

**Serialization:** {"can_load": true, "can_save": true}

### DebugSettings.RobloxVersion

The current client version of Roblox. Can also be retrieved by using the
version() function.


The current client version of Roblox. Can also be retrieved by using the
version() function.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Profile

**Serialization:** {"can_load": false, "can_save": true}

### DebugSettings.TickCountPreciseOverride

Sets the internal sampling method used to measure elapsed time with
consistency across platforms.


Sets the internal sampling method used to measure elapsed time with
consistency across platforms.


**Type:** TickCountSampleMethod

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Benchmarking

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
