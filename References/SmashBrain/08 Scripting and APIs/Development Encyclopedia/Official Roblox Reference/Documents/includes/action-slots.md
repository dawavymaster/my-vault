---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/action-slots.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/action-slots.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/action-slots.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Several action slot input bindings are predefined by Roblox and, in the future, the [Input Action Manager](../input/input-action-system.md#input-action-manager) will allow you to reconfigure default input bindings for action slots as desired. Setting `ActionSlot` to `0` will choose the next available empty slot. On mobile devices, slots `1`-`7` populate to buttons on the screen (see diagram below).

<table size="small">
<thead>
  <tr>
    <th>Slot</th>
    <th>Keyboard & Mouse</th>
    <th>Gamepad</th>
    <th>Touch</th>
    <th>Default Assignment</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>`1`</td>
    <td>[Space](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonA](../reference/engine/enums/KeyCode.md)</td>
    <td>①</td>
    <td>Jump</td>
  </tr>
  <tr>
    <td>`2`</td>
    <td>[LeftShift](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonL1](../reference/engine/enums/KeyCode.md)</td>
    <td>②</td>
    <td>Sprint</td>
  </tr>
  <tr>
    <td>`3`</td>
    <td>[LeftControl](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonB](../reference/engine/enums/KeyCode.md)</td>
    <td>③</td>
    <td>Crouch</td>
  </tr>
  <tr>
    <td>`4`</td>
    <td>[R](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonX](../reference/engine/enums/KeyCode.md)</td>
    <td>④</td>
    <td></td>
  </tr>
  <tr>
    <td>`5`</td>
    <td>[MouseLeftButton](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonR2](../reference/engine/enums/KeyCode.md)</td>
    <td>⑤</td>
    <td></td>
  </tr>
  <tr>
    <td>`6`</td>
    <td>[Q](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonY](../reference/engine/enums/KeyCode.md)</td>
    <td>⑥</td>
    <td></td>
  </tr>
  <tr>
    <td>`7`</td>
    <td>[X](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonR1](../reference/engine/enums/KeyCode.md)</td>
    <td>⑦</td>
    <td></td>
  </tr>
  <tr>
    <td>`8`</td>
    <td>[C](../reference/engine/enums/KeyCode.md)</td>
    <td>[ButtonL2](../reference/engine/enums/KeyCode.md)</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>`9`</td>
    <td>[F](../reference/engine/enums/KeyCode.md)</td>
    <td>[DPadLeft](../reference/engine/enums/KeyCode.md)</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>`10`</td>
    <td>[G](../reference/engine/enums/KeyCode.md)</td>
    <td>[DPadRight](../reference/engine/enums/KeyCode.md)</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td>`11`</td>
    <td>[V](../reference/engine/enums/KeyCode.md)</td>
    <td>[DPadDown](../reference/engine/enums/KeyCode.md)</td>
    <td></td>
    <td></td>
  </tr>
</tbody>
</table>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/scripting/input/Action-Slots-Diagram.png)

Related: [Subject index](../../Indexes/includes.md) · [Reference home](../../INDEX.md)
