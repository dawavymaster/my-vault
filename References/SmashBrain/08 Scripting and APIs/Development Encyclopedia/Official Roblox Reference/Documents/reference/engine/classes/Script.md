---
title: Script — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Script.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Script.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Script

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Script.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that contains and runs Luau code on the server.


A [Script](Script.md) is a Luau source container that can access server-side
objects, properties, and events, such as to award badges to players using
[BadgeService](BadgeService.md), while [LocalScripts](LocalScript.md) on the client
cannot.

The instant that the following conditions are met, a script's code is run in a
new thread:

- Its [Enabled](Script.md) property is `true`.
- The [Script](Script.md) object is a descendant of the [Workspace](Workspace.md) or
  [ServerScriptService](ServerScriptService.md).

The script will continue to run until the above conditions are **not** met, it
terminates, or it raises an error (unless that error is raised by a function
connected to some event that is firing). Additionally, the thread will be
stopped if the script or one of its ancestors is destroyed. A script will
continue to run even if the [Parent](Instance.md) property is set to
`nil` and the [Script](Script.md) is not destroyed.


**Inherits:** [BaseScript](BaseScript.md)

**Descendants:** [LocalScript](LocalScript.md)

**Memory Category:** Script

## Properties

### Script.Source

The code to be executed.


Represents the code to be executed. It's protected and discouraged for
editing directly. Attempting to access this property in a [Script](Script.md)
or [LocalScript](LocalScript.md) causes errors.

If you want to read or modify the source of a script that a user has open,
use [ScriptEditorService](ScriptEditorService.md) to interact with the
[Script Editor](../../../studio/script-editor.md) rather than directly
modifying this property. Both
[ScriptEditorService:UpdateSourceAsync()](ScriptEditorService.md) and
[ScriptEditorService:GetEditorSource()](ScriptEditorService.md) can read or modify script
content from the script editor if the script is opened. You can also read
the source from the
[command line](../../../studio/ui-overview.md#command-bar).


**Type:** ProtectedString

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["PluginOrOpenCloud"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#script) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
