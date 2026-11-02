---
title: SharedTableRegistry — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SharedTableRegistry.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SharedTableRegistry.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SharedTableRegistry

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SharedTableRegistry.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Provides a global registry of named [SharedTable](../datatypes/SharedTable.md) objects.


Provides a global registry of named [SharedTable](../datatypes/SharedTable.md) objects. It can be
used to store [SharedTable](../datatypes/SharedTable.md) objects that are used by multiple
scripts.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### SharedTableRegistry:GetSharedTable

Gets the registered [SharedTable](../datatypes/SharedTable.md) with the specified name.


Gets the registered [SharedTable](../datatypes/SharedTable.md) with the specified name. If no
[SharedTable](../datatypes/SharedTable.md) with that name exists, a new [SharedTable](../datatypes/SharedTable.md)
is created with that name and is returned.


**Code Samples:** ["SharedTableRegistry-GetSharedTable"]

**Parameters**

- name (`string`): The name of the registered [SharedTable](../datatypes/SharedTable.md).


**Returns**

- result (`SharedTable`): The registered [SharedTable](../datatypes/SharedTable.md) with the specified name, or a
newly created and registered [SharedTable](../datatypes/SharedTable.md) if no
[SharedTable](../datatypes/SharedTable.md) was previously registered under that name.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["ScriptGlobals"]

### SharedTableRegistry:SetSharedTable

Registers the provided [SharedTable](../datatypes/SharedTable.md) with the specified name.


Registers the provided [SharedTable](../datatypes/SharedTable.md) with the specified name. If
the provided [SharedTable](../datatypes/SharedTable.md) is `nil`, any existing
[SharedTable](../datatypes/SharedTable.md) with the specified name is unregistered.


**Code Samples:** ["SharedTableRegistry-SetSharedTable"]

**Parameters**

- name (`string`): The name of the registered [SharedTable](../datatypes/SharedTable.md).


- st (`SharedTable?`): The [SharedTable](../datatypes/SharedTable.md) object to register, or `nil` to unregister
any previously registered [SharedTable](../datatypes/SharedTable.md) object.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["ScriptGlobals"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#sharedtableregistry) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
