---
title: UIPageLayout.Stopped — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIPageLayout/events/UIPageLayout.Stopped
owner: UIPageLayout
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIPageLayout.yaml
source_sha256: e56a0c574c6c8519c3a8527ef8de18e5aef0c1224d6ea214ab0f63421f489034
member_sha256: 112b3d76ce1fe74a772ba46a4981fae3bf22d62f607c72c54de945b794583158
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIPageLayout.Stopped — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIPageLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uipagelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIPageLayout.Stopped(currentPage: Instance)
```

Fires when an animation to [UIPageLayout.CurrentPage](CurrentPage%20-%20property.md) is completed
without being canceled, and the view stops scrolling.

Fires when a page-navigation animation reaches its target without being
interrupted by new input, and the view comes to rest. The `currentPage`
parameter is the [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) now displayed. This event does not fire
for programmatic transitions made while [UIPageLayout.Animated](Animated%20-%20property.md) is
false, since those snap to the target page instantly.

### Parameters

**currentPage** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [GuiObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) now displayed after the transition completed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIPageLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout#Stopped) · [Exact member record](../../../Records/Members/af90dde16ef3b7d576f1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
