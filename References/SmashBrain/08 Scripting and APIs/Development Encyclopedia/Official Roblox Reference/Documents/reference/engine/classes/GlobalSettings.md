---
title: GlobalSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GlobalSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GlobalSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GlobalSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Collection of menu settings for Roblox Studio.


The base object used for Roblox Studio's settings menu. Can be accessed by
using the `settings()` function, which requires the Plugin capability.

## Settings classes under the GlobalSettings

- [DebugSettings](DebugSettings.md)
- [GameSettings](GameSettings.md)
- [LuaSettings](LuaSettings.md)
- [NetworkSettings](NetworkSettings.md)
- [PhysicsSettings](PhysicsSettings.md)
- [RenderSettings](RenderSettings.md)
- [Studio](Studio.md)


**Inherits:** [GenericSettings](GenericSettings.md)

**Tags:** ["NotCreatable", "NotBrowsable"]

**Memory Category:** Instances

## Methods

### GlobalSettings:GetFFlag

Returns the value of an FFlag if it exists.


Looks up the fast flag registered under `name` and returns its current
value as a boolean: `true` when the flag's value is `true`, and `false`
otherwise. Provide the flag's registered name without its type prefix, for
example `MyFeature` rather than `FFlagMyFeature`. If no flag with that
name is defined in the engine, the method raises an error instead of
returning a value, so avoid querying flags that might not exist. Access it
through the `settings()` global (requires the Plugin capability), as in
`settings():GetFFlag("MyFeature")`.


**Parameters**

- name (`string`): The registered name of the fast flag to query, without its type prefix
(for example, `MyFeature` rather than `FFlagMyFeature`).


**Returns**

- result (`boolean`): `true` when the named flag's value is `true`, and `false` otherwise;
raises an error if no flag with that name is defined.


**Security:** None

**Thread Safety:** Unsafe

### GlobalSettings:GetFVariable

Returns the value of an FVariable, if it exists.


Looks up the fast variable registered under `name` and returns its current
value as a string. Provide the variable's registered name without its type
prefix. As with [GlobalSettings:GetFFlag()](GlobalSettings.md), if no variable with
that name is defined in the engine, the method raises an error rather than
returning a value. Access it through the `settings()` global (requires the
Plugin capability), as in `settings():GetFVariable("MyValue")`.


**Parameters**

- name (`string`): The registered name of the fast variable to query, without its type
prefix (for example, `MyValue` rather than `FIntMyValue`).


**Returns**

- result (`string`): The current value of the named fast variable as a string; raises an
error if no variable with that name is defined.


**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#globalsettings) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
