---
title: UIPageLayout:Previous — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIPageLayout/methods/UIPageLayout:Previous
owner: UIPageLayout
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIPageLayout.yaml
source_sha256: e56a0c574c6c8519c3a8527ef8de18e5aef0c1224d6ea214ab0f63421f489034
member_sha256: 014375b5cfe0b72f295e98ba0249dfbb5b8fbd9292f89b6dac17f17726c906e8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIPageLayout:Previous — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIPageLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uipagelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIPageLayout:Previous() -> ()
```

Sets [UIPageLayout.CurrentPage](CurrentPage%20-%20property.md) to the page before the current page
and animates to it, or does nothing if there isn't a previous page.

Moves [UIPageLayout.CurrentPage](CurrentPage%20-%20property.md) to the previous page in layout
order and animates the transition (or jumps instantly if
[UIPageLayout.Animated](Animated%20-%20property.md) is false). If the current page is already
the first page and [UIPageLayout.Circular](Circular%20-%20property.md) is false, this method
does nothing. If [UIPageLayout.Circular](Circular%20-%20property.md) is true, it wraps from the
first page to the last.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout#Previous) · [Exact member record](../../../Records/Members/a427d477a859340dc642.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
