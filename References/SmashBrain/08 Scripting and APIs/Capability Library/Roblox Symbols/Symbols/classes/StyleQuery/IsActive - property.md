---
title: StyleQuery.IsActive — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StyleQuery/properties/StyleQuery.IsActive
owner: StyleQuery
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StyleQuery.yaml
source_sha256: 256431d737ec75e44cce3f0b9d3007c35a389381cc17d066d34957fb07523967
member_sha256: f215c59319c7aa281ea810aa6783961c781ee099b0175a704746c9568c15512e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StyleQuery.IsActive — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleQuery.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stylequery) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StyleQuery.IsActive: boolean
```

A boolean that determines whether a [StyleRule.Selector](../StyleRule/Selector%20-%20property.md) of `@` will
match the [StyleQuery](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleQuery.md) name.

A boolean that determines whether a [StyleRule.Selector](../StyleRule/Selector%20-%20property.md) of `@` will
match the `StyleQuery` name. For example, if a `StyleQuery` named
`SmGamepad` has conditions set for [UserInputService.PreferredInput](../UserInputService/PreferredInput%20-%20property.md)
of [Gamepad](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PreferredInput.md) and
[GuiService.ViewportDisplaySize](../GuiService/ViewportDisplaySize%20-%20property.md) of [Small](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DisplaySize.md)
and both of these conditions are `true` (player is playing on a small
display size and using a gamepad), the parent of the `StyleQuery` will
match any [StyleRule.Selector](../StyleRule/Selector%20-%20property.md) `@SmGamepad`.

#### Conditions

<table>
<thead>
  <tr>
    <th>Condition</th>
    <th>Type</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>AspectRatioRange</code></td>
    <td><code>Datatype.NumberRange</code></td>
    <td>Evaluates to <code>true</code> if the parent width-to-height ratio of <code>Class.GuiBase2d.AbsoluteSize</code> is greater than or equal to <code>AspectRatioRange.Min</code> and less than <code>AspectRatioRange.Max</code>.</td>
  </tr>
  <tr>
    <td><code>MaxSize</code></td>
    <td><code>Datatype.Vector2</code></td>
    <td>Evaluates to <code>true</code> if the parent <code>Class.GuiBase2d.AbsoluteSize</code> is less than <code>MaxSize</code>.</td>
  </tr>
  <tr>
    <td><code>MinSize</code></td>
    <td><code>Datatype.Vector2</code></td>
    <td>Evaluates to <code>true</code> if the parent <code>Class.GuiBase2d.AbsoluteSize</code> is greater than or equal to <code>MinSize</code>.</td>
  </tr>
  <tr>
    <td><code>PreferredInput</code></td>
    <td><code>Enum.PreferredInput</code></td>
    <td>Evaluates to <code>true</code> if <code>PreferredInput</code> matches <code>Class.UserInputService.PreferredInput</code>.</td>
  </tr>
  <tr>
    <td><code>PreferredTextSize</code></td>
    <td><code>Enum.PreferredTextSize</code></td>
    <td>Evaluates to <code>true</code> if <code>PreferredTextSize</code> matches <code>Class.GuiService.PreferredTextSize</code>.</td>
  </tr>
  <tr>
    <td><code>ReducedMotionEnabled</code></td>
    <td>boolean</td>
    <td>Evaluates to <code>true</code> if <code>ReducedMotionEnabled</code> matches <code>Class.GuiService.ReducedMotionEnabled</code>.</td>
  </tr>
  <tr>
    <td><code>ViewportDisplaySize</code></td>
    <td><code>Enum.DisplaySize</code></td>
    <td>Evaluates to <code>true</code> if <code>ViewportDisplaySize</code> matches <code>Class.GuiService.ViewportDisplaySize</code>.</td>
  </tr>
</tbody>
</table>

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleQuery.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StyleQuery#IsActive) · [Exact member record](../../../Records/Members/4e619c25edbf6f042bb6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
