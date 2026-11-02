---
title: ServerScriptService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ServerScriptService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServerScriptService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ServerScriptService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ServerScriptService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A container service for server-only [Script](Script.md) objects.


**ServerScriptService** is a container service for [Script](Script.md),
[ModuleScript](ModuleScript.md) and other scripting-related assets that are only meant
for server use. The contents are never replicated to player clients at all,
which allows for a secure storage of important game logic. Script objects will
run if they are within this service and not
[Disabled](BaseScript.md).

This service houses just one property,
[LoadStringEnabled](ServerScriptService.md), which
determines whether the `loadstring` function in Luau is enabled. It's
recommended to keep this disabled for security reasons, as misusing this
function can lead to remote code execution vulnerabilities.

Scripts running in ServerScriptService may need access to various other assets
which are not scripting-related, such as prefabricated models to be
[cloned](Instance.md). Such assets should go in
[ServerStorage](ServerStorage.md), which behaves similarly to this service except that
[Script](Script.md) objects will not run even if they are not
[Disabled](BaseScript.md). Assets and [ModuleScript](ModuleScript.md) that are
useful to both the server and clients should go in [ReplicatedStorage](ReplicatedStorage.md)
instead. Finally, you can further organize objects within this service through
the use of [Folders](Folder.md) without affecting the way it behaves.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Properties

### ServerScriptService.LoadStringEnabled

Toggles whether or not the `loadstring` function can be used by server
scripts. Defaults to false.


Toggles whether or not the `loadstring` function can be used by server
scripts. Defaults to false.


**Type:** boolean

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
