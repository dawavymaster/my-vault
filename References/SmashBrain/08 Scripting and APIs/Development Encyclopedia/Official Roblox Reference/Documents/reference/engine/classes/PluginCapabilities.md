---
title: PluginCapabilities — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginCapabilities.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginCapabilities.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginCapabilities

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginCapabilities.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Declares a plugin's capabilities (the data models it targets and the
permissions it requests) through a JSON manifest.


[PluginCapabilities](PluginCapabilities.md) describes what a plugin is allowed to do. Its
[Manifest](PluginCapabilities.md) property holds a JSON string that
declares which data models the plugin targets (such as `Edit`, `Server`, and
`Client`) and the permissions the plugin requests. It's used by built-in and
standalone plugins to record their declared capabilities.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### PluginCapabilities.Manifest

A JSON string declaring the plugin's target data models and requested
permissions.


A JSON-encoded string describing the plugin's declared capabilities. It
contains a `Metadata` object whose `TargetDataModels` array names the data
models the plugin runs against (`Edit`, `Server`, and `Client`), and a
`Permissions` object listing the permissions the plugin requests. Defaults
to
`{"Metadata":{"TargetDataModels": ["Edit", "Server", "Client"]},"Permissions":{}}`,
which targets all three data models and requests no additional
permissions.


**Type:** string

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxScriptSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#plugincapabilities) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
