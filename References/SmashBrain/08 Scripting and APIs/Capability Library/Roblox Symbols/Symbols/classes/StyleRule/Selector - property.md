---
title: StyleRule.Selector — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StyleRule/properties/StyleRule.Selector
owner: StyleRule
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StyleRule.yaml
source_sha256: d344792bdc508bb370ac1cc1aea63c47ed0886ae3871c01ccb434eb7d22b29cc
member_sha256: 855fac4f80d4c5c951bcb7971136e1f901d341869716b11ea8bfcf8c6f63c8ce
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StyleRule.Selector — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleRule.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stylerule) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [StyleBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleBase.md).

### Declaration

```text
StyleRule.Selector: string
```

A string specifying which instances the `StyleRule` should affect.

A string specifying which instances the `StyleRule` should affect. This
can be a mix of selectors and combinators to match characteristics such as
the class name, instance name, and hierarchy relationships.

For example, `".Container > ImageLabel.BlueOnHover:Hover"` effectively
means the style rule overrides every [ImageLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md) that's a child of
an instance tagged with `Container` (`.Container > ImageLabel`) **and** is
tagged with `BlueOnHover` (`.BlueOnHover`) **and** is in the
[GuiState.Hover](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/GuiState.md) state (`:Hover`).

#### Selectors

<table>
<thead>
  <tr>
    <th>Selector</th>
    <th>Description</th>
    <th>Examples</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>[class]</code></td>
    <td>Matches instances of a <code>Class.GuiObject</code> or <code>Class.UIComponent</code> class.</td>
    <td><code>"Frame"</code>
<code>"ImageButton"</code>
<code>"UICorner"</code></td>
  </tr>
  <tr>
    <td><code>.[tag]</code></td>
    <td>Matches instances <a href="../../../studio/properties.md#instance-tags">tagged</a> with a <code>Class.CollectionService</code> tag.</td>
    <td><code>".Container"</code>
<code>".BlueOnHover"</code></td>
  </tr>
  <tr>
    <td><code>#[name]</code></td>
    <td>Matches instances of a specific <code>Class.Instance.Name</code>.</td>
    <td><code>"#ModalFrame"</code>
<code>"#CloseButton"</code></td>
  </tr>
  <tr>
    <td><code>:[state]</code></td>
    <td>Matches instances currently in a <code>Enum.GuiState</code>.</td>
    <td><code>":Hover"</code></td>
  </tr>
  <tr>
    <td><code>@[StyleQuery name]</code></td>
    <td>Matches instances with child <code>Class.StyleQuery</code> that has <code>Class.StyleQuery.IsActive|IsActive</code> set to <code>true</code>.


    There are also built-in selectors for <code>"@ReducedMotionEnabledFalse"</code>, <code>"@ReducedMotionEnabledTrue"</code>, <code>"@PreferredInputGamepad"</code>, <code>"@PreferredInputKeyboardAndMouse"</code>, <code>"@PreferredInputTouch"</code>, <code>"@PreferredTextSizeMedium"</code>, <code>"@PreferredTextSizeLarge"</code>, <code>"@PreferredTextSizeLarger"</code>, <code>"@PreferredTextSizeLargest"</code>, <code>"@ViewportDisplaySizeSmall"</code>, <code>"@ViewportDisplaySizeMedium"</code>, and <code>"@ViewportDisplaySizeLarge"</code> that can match an instance without a <code>Class.StyleQuery</code> instance.</td>
    <td><code>"@StyleQuerySmall"</code></td>
  </tr>
</tbody>
</table>

#### Combinators

<table>
<thead>
  <tr>
    <th>Combinator</th>
    <th>Description</th>
    <th>Examples</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>&gt;</code></td>
    <td>Matches instances that are <b>direct children</b> of the previous filter matches.</td>
    <td width="40%"><code>"Frame &gt; .Inventory"</code></td>
  </tr>
  <tr>
    <td><code>&gt;&gt;</code></td>
    <td>Matches instances that are <b>descendants</b> of the previous filter matches.</td>
    <td><code>"ImageButton &gt;&gt; .BlueOnHover"</code></td>
  </tr>
  <tr>
    <td><code>,</code></td>
    <td>Specifies a list of multiple independent selectors for the style rule.</td>
    <td><code>"Frame.TagA, TextLabel.TagA"</code></td>
  </tr>
  <tr>
    <td><code>::</code></td>
    <td>Creates a phantom <code>Class.UIComponent</code> instance under the previous filter matches and applies the style rule's properties to it.


    Multiple instances can be created for <code>Class.StyleQuery</code> and <code>Class.UIStroke</code> by aliasing the instance with a name selector.
    Some nested instances are supported, including <code>Class.UIGradient</code> under <code>Class.UIStroke</code> or <code>Class.UIConstraint</code> under a <code>Class.UIGridLayout</code>.</td>
    <td><code>"Frame::UICorner" "::UIStroke #Outer"</code></td>
  </tr>
</tbody>
</table>

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "UI-Styling-Class",
  "UI-Styling-Tag",
  "UI-Styling-Modifier",
  "UI-Styling-StyleQuery"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StyleRule.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StyleRule#Selector) · [Exact member record](../../../Records/Members/e5f5ad789cb1c2a0c85b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
