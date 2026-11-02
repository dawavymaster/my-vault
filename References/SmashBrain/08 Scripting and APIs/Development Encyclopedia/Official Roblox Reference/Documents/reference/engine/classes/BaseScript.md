---
title: BaseScript — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BaseScript.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BaseScript

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseScript.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The base class for all script objects which run automatically.


The base class for all script objects which run automatically.


**Inherits:** [LuaSourceContainer](LuaSourceContainer.md)

**Descendants:** [Script](Script.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Script

## Properties

### BaseScript.Disabled

Determines whether a [BaseScript](BaseScript.md) runs or not.


Determines whether a [BaseScript](BaseScript.md) runs or not.

Setting this property to true while the script is running drops its
references to the script's thread; a thread that is yielded (or that
yields later) is never resumed and becomes eligible for garbage
collection. A thread that is actively executing continues to run until it
next yields or returns.

If this property is changed from true to false, a fresh run of the script
is started. This means that [Disabled](BaseScript.md) can be
toggled to restart a script.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

### BaseScript.Enabled

Determines whether a [BaseScript](BaseScript.md) runs or not.


Determines whether a [BaseScript](BaseScript.md) runs or not. We recommend this
property over the similar but opposite
[Disabled](BaseScript.md).

Setting this property to false while the script is running drops its
references to the script's thread; a thread that is yielded (or that
yields later) is never resumed and becomes eligible for garbage
collection. A thread that is actively executing continues to run until it
next yields or returns.

If this property is changed from false to true, a fresh run of the script
is started. This means that [Enabled](BaseScript.md) can be
toggled to restart a script.


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": false, "can_save": false}

### BaseScript.LinkedSource

The content ID of an uploaded script. When set binds the uploaded code to
the script's [Script.Source](Script.md).


The content ID of an uploaded script. When set binds the uploaded code to
the script's [Script.Source](Script.md).

By default, this property is set to _'[Embedded]'_. This means the source
of the script is not linked to an upload script and is instead written in
the script.

```lua
script.LinkedSource = "http://www.roblox.com/asset/?id=1014476" -- link source
```

Developers should remove a linked source via the properties window, rather
than setting the property to _'[Embedded]'_.

For the LinkedSource property for [ModuleScripts](ModuleScript.md),
please see [ModuleScript.LinkedSource](ModuleScript.md).


**Type:** ContentId

**Tags:** ["Deprecated"]

**Deprecation Message:** This property is now replaced by
[packages](../../../projects/assets/packages.md) which has greater
functionality.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["LoadUnownedAsset"]

### BaseScript.RunContext

Determines the context under which the script runs.


Determines the context under which the script runs. Only available for
[Scripts](Script.md), not [LocalScripts](LocalScript.md).

When set to `Legacy`, [Scripts](Script.md) only run when parented to
certain containers. See
[Script types and locations](../../../scripting/locations.md).

If `RunContext` is assigned while the script is running, the engine drops
its references to that thread, and a fresh run of the script is started
under the new context (if possible). A thread that is actively executing
continues to run until it next yields or returns.


**Type:** RunContext

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#basescript) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
