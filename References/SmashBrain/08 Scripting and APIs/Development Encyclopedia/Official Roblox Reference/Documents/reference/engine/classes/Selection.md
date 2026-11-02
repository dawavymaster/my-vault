---
title: Selection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Selection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Selection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Selection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Selection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Selection service controls the [Instances](Instance.md) that are
selected in Roblox Studio.


The Selection service controls the [Instances](Instance.md) that are
selected in Roblox Studio.

This service is particularly useful when developing [Plugins](Plugin.md), as
it allows the developer to access and manipulate the current selection.

Currently selected [Instances](Instance.md) can be obtained and set using
the [Selection:Get()](Selection.md) and [Selection:Set()](Selection.md) functions. The
[Selection.SelectionChanged](Selection.md) event fires whenever the current selection
changes.

For more information on using [Selection](Selection.md) and [Plugins](Plugin.md),
see [Plugin](Plugin.md).

Selection is also often used in the command bar, to set hidden properties or
run functions for selected [Instances](Instance.md).

Note this class only applies to Roblox Studio and has no applicability to
games.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

**Code Samples:** ["Selection1"]

## Properties

### Selection.SelectionThickness

The thickness of the selection highlight outline drawn around selected
[Instances](Instance.md) in Roblox Studio's viewport.


The thickness of the selection highlight outline drawn around selected
[Instances](Instance.md) in Roblox Studio's viewport.

This read-only property returns the current outline thickness as a float.
The default value is `0.02`. The value is controlled by Roblox Studio and
cannot be changed through the scripting API.

This property can be read in [Plugins](Plugin.md) to query the current
selection visualization setting, such as when drawing custom overlays that
need to match the built-in selection appearance.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

## Methods

### Selection:Add

Adds the given [Instances](Instance.md) to the current selection in
Roblox Studio.


Adds the [Instances](Instance.md) in the given array to the current
selection. [Instances](Instance.md) that are already selected remain
selected.

Calling this function fires the [Selection.SelectionChanged](Selection.md) event
if any new [Instances](Instance.md) are added to the selection.

Note this function can only be used in [Plugins](Plugin.md) or the
command bar. For setting the selection to an entirely new set of
instances, see [Selection:Set()](Selection.md). For removing instances from the
current selection, see [Selection:Remove()](Selection.md).


**Parameters**

- instancesToAdd (`Instances`): An array of [Instances](Instance.md) to add to the current
selection.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Selection:Get

Returns an array of currently selected [Instances](Instance.md) in
Roblox Studio.


Returns an array of currently selected [Instances](Instance.md) in
Roblox Studio.

If no [Instances](Instance.md) are selected, the array returned will be
empty. This function can be used in conjunction with the
[Selection.SelectionChanged](Selection.md) event to get the selection whenever it
changes.

Note, this function can only be used in [Plugins](Plugin.md) or the
command line.

For changing the current selection, please see [Selection:Set()](Selection.md).


**Code Samples:** ["Selection1", "Selection-SelectionChanged1"]

**Returns**

- result (`Instances`): An array of currently selected [Instances](Instance.md).


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Selection:Remove

Removes the given [Instances](Instance.md) from the current selection in
Roblox Studio.


Removes the [Instances](Instance.md) in the given array from the current
selection. [Instances](Instance.md) that are not currently selected are
ignored.

Calling this function fires the [Selection.SelectionChanged](Selection.md) event
if any [Instances](Instance.md) are removed from the selection.

Note this function can only be used in [Plugins](Plugin.md) or the
command bar. For adding instances to the current selection, see
[Selection:Add()](Selection.md). For replacing the selection entirely, see
[Selection:Set()](Selection.md).


**Parameters**

- instancesToRemove (`Instances`): An array of [Instances](Instance.md) to remove from the current
selection.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

### Selection:Set

Sets the currently selected objects in Roblox Studio to
[Instances](Instance.md) in the given array.


Sets the currently selected objects in Roblox Studio to
[Instances](Instance.md) in the given array.

Calling this function will cause the [Selection.SelectionChanged](Selection.md)
event to fire, unless the new selection set is identical to the previous
selection.

Note this function overwrites the existing selection. However, using
[Selection:Get()](Selection.md) an [Instance](Instance.md) can be added to the existing
selection like so:


**Code Samples:** ["SelectionSet1", "Selection-Set"]

**Parameters**

- selection (`Instances`): An array of [Instances](Instance.md) to set the current selection
to.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### Selection.SelectionChanged

Fires when the [Instances](Instance.md) selected in Roblox Studio
changes.


Fires when the [Instances](Instance.md) selected in Roblox Studio
changes.

Note this event does not give the new selection. Developers will need to
use the [Selection:Get()](Selection.md) function to obtain the current selection.

Although this event can be used outside of plugins and the command bar, it
only applies to the selection in Roblox Studio and therefore has no
functionality outside of Studio.

To change the selection use the [Selection:Set()](Selection.md) function.


**Code Samples:** ["Selection-SelectionChanged1"]

**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#selection) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
