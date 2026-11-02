---
title: UIGridStyleLayout:ApplyLayout — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridStyleLayout/methods/UIGridStyleLayout:ApplyLayout
owner: UIGridStyleLayout
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
source_sha256: ddbf9e453f12aeecc622b1ecb28c34f4d2db281b1e7469d7aec3eb5ba0163443
member_sha256: 2dd270b5083cc9209d79ee54839dc384eac5495c42506402d082692febf43d48
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridStyleLayout:ApplyLayout — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridstylelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [UILayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UILayout.md).

### Declaration

```text
UIGridStyleLayout:ApplyLayout() -> ()
```

Force re-layout of sibling UI elements.

The ApplyLayout method forces sibling UI elements to be re-laid out in
case the sorting criteria may have changed (such as when
[UIGridStyleLayout.SortOrder](SortOrder%20-%20property.md) is set to Custom, and the
[UIGridStyleLayout:SetCustomSortFunction()](SetCustomSortFunction%20-%20method.md) behavior changed).
Re-layouts automatically happen when UI elements are added/removed, or
their [Instance.Name](../Instance/Name%20-%20property.md) or [GuiObject.LayoutOrder](../GuiObject/LayoutOrder%20-%20property.md) change.

The manner in which sibling UI elements are laid out is dependent on the
implementation of this abstract class. In other words, a concrete class
like [UIListLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIListLayout.md) or [UIGridLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridLayout.md) is responsible for the
actual element positioning.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "UI-Sort-Order"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout#ApplyLayout) · [Exact member record](../../../Records/Members/301b5627d24f07bcd011.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
