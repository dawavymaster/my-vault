---
title: UserSettings — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UserSettings.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserSettings.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UserSettings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserSettings.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A singleton object that houses basic user settings, which persist across all
games on Roblox.


UserSettings is a singleton object that is used to house basic user settings,
which persist across all games. Currently, it only stores the
[UserGameSettings](UserGameSettings.md) object.

You can retrieve a reference to this object via the
[UserSettings()](UserSettings.md) function, which returns it.


**Inherits:** [GenericSettings](GenericSettings.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["IsUserFeatureEnabled-Sample", "Full-Screen-Mode-Detection", "UserGameSettings-Listener"]

## Methods

### UserSettings:IsUserFeatureEnabled

Returns true if the specified user feature is enabled. This will throw an
error if the user feature does not exist.


Returns true if the specified user feature is enabled. This will throw an
error if the user feature does not exist.

This function checks user features whose names start with `"User"`. It is
intended for Roblox-created scripts.


**Code Samples:** ["IsUserFeatureEnabled-Sample"]

**Parameters**

- name (`string`): The name of the user feature to check. Must begin with the `User`
prefix.


**Returns**

- result (`boolean`): `true` if the named user feature exists and is enabled; otherwise
`false`.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

### UserSettings:Reset

Erases the saved state of the UserSettings, and restores its default
values.


Erases the saved state of the UserSettings, and restores its values back
to default. This function will fail to run correctly from a LocalScript,
as it does not have permission to restore all of the properties in the
[UserGameSettings](UserGameSettings.md) class.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Players"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#usersettings) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
