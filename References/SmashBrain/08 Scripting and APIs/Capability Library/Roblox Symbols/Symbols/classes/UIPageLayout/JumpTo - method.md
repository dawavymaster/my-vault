---
title: UIPageLayout:JumpTo — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIPageLayout/methods/UIPageLayout:JumpTo
owner: UIPageLayout
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIPageLayout.yaml
source_sha256: e56a0c574c6c8519c3a8527ef8de18e5aef0c1224d6ea214ab0f63421f489034
member_sha256: d2048401f9bebc521fa9a7eb2d8d7e8ba3391b3d0cbc0dd6405558bd6e3ccd61
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIPageLayout:JumpTo — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIPageLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uipagelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIPageLayout:JumpTo(page: Instance) -> ()
```

If the `page` is in the UIPageLayout, then it sets
[UIPageLayout.CurrentPage](CurrentPage%20-%20property.md) to it and animates to it. If the circular
layout is enabled, it will take the shortest path to this page.

Navigates to a specific page within the layout. The `page` argument must
be a [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) that is a visible sibling managed by this layout;
passing `nil` or an instance that is not part of the layout throws an
error. Sets [UIPageLayout.CurrentPage](CurrentPage%20-%20property.md) to the target and animates
the transition (or jumps instantly if [UIPageLayout.Animated](Animated%20-%20property.md) is
false). When [UIPageLayout.Circular](Circular%20-%20property.md) is true, the animation takes
the shortest rotational path to the target page.

### Parameters

**page** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) sibling to navigate to.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout#JumpTo) · [Exact member record](../../../Records/Members/6ad66860f8a444c6cb55.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
