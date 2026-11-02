---
title: Plugin:StartDrag — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Plugin/methods/Plugin:StartDrag
owner: Plugin
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Plugin.yaml
source_sha256: 89a91bfee8b616b48648789c5cf32f4902d227d674ae37d1a1a1b1c20cc8d876
member_sha256: 765690d518e0179f2828eff336a3cc36d51dd6c3c9b047eb89673ca924cac6d6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Plugin:StartDrag — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Plugin.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#plugin) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Plugin:StartDrag(dragData: Dictionary) -> ()
```

Starts a drag action given a dictionary of parameters.

This method initiates a drag action using a dictionary of parameters. The
parameters are as follows:

<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Type</th>
            <th>Default</th>
            <th>Description</th>
        </tr>
    </thead>
    <tbody>
      <tr>
        <td><code>Sender</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            Identifies the source of the drag action to the drop target
        </td>
        </tr>
        <tr>
        <td><code>MimeType</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            The MIME type of <code>Data</code>.
        </td>
        </tr>
        <tr>
        <td><code>Data</code></td>
        <td>string</td>
        <td><code>""</code></td>
        <td>
            Information about the drag action, for example what is being dragged. Should be used by the drop target.
        </td>
        </tr>
        <tr>
        <td><code>MouseIcon</code></td>
        <td><code>Datatype.Content</code></td>
        <td><code>""</code></td>
        <td>
            The icon to use for the mouse cursor during the drag. If empty, uses the default cursor.
        </td>
        </tr>
        <tr>
        <td><code>DragIcon</code></td>
        <td><code>Datatype.Content</code></td>
        <td><code>""</code></td>
        <td>
        	An image to render under the mouse cursor during the drag. This should represent the item being dragged.
        </td>
        </tr>
        <tr>
        <td><code>HotSpot</code></td>
        <td><code>Datatype.Vector2</code></td>
        <td><code>Datatype.Vector2.new(0, 0)</code></td>
        <td>
        	The pixel offset from the top-left where the cursor should "hold" the <code>DragIcon</code>.
        </td>
        </tr>
    </tbody>
</table>

See also [PluginGui.PluginDragEntered](../PluginGui/PluginDragEntered%20-%20event.md),
[PluginGui.PluginDragMoved](../PluginGui/PluginDragMoved%20-%20event.md), [PluginGui.PluginDragDropped](../PluginGui/PluginDragDropped%20-%20event.md),
and [PluginGui.PluginDragLeft](../PluginGui/PluginDragLeft%20-%20event.md).

### Parameters

**dragData** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary describing the drag, including fields such as `Sender`,
`MimeType`, `Data`, `MouseIcon`, `DragIcon`, and `HotSpot`.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "plugin-drag-and-drop"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Plugin.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Plugin#StartDrag) · [Exact member record](../../../Records/Members/35b6243917507b813f74.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
