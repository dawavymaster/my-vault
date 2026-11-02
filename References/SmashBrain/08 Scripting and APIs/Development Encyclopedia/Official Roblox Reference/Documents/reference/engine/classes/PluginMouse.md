---
title: PluginMouse — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginMouse.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMouse.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginMouse

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginMouse.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The PluginMouse object gives [Plugins](Plugin.md) access to the mouse. It
works like the [Mouse](Mouse.md) object and can be obtained using the plugin
[Plugin:GetMouse()](Plugin.md) method.


The PluginMouse object gives [Plugins](Plugin.md) access to the mouse. It
works like the [Mouse](Mouse.md) object and can be obtained using the plugin
[Plugin:GetMouse()](Plugin.md) method.

Note the PluginMouse can only be used when the plugin has been activated using
[Plugin:Activate()](Plugin.md).

In addition to the functions from the [Mouse](Mouse.md) object, the PluginMouse
includes the [PluginMouse.DragEnter](PluginMouse.md) function which keeps track of items
being selected while the mouse is dragging.

For more information on how to use mouse objects, see the [Mouse](Mouse.md) page.


**Inherits:** [Mouse](Mouse.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

**Code Samples:** ["PluginMouse-Get"]

## Events

### PluginMouse.DragEnter

Fired when Instances are being selected while the mouse is dragging.


Fired when Instances are being selected while the mouse is dragging.


**Parameters**

- instances (`Instances`): An array of the [Instances](Instance.md) that were inserted into the
3D viewport by the drag-and-drop operation.


**Security:** PluginSecurity

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
