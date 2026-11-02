---
title: UIGridStyleLayout:SetCustomSortFunction — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridStyleLayout/methods/UIGridStyleLayout:SetCustomSortFunction
owner: UIGridStyleLayout
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
source_sha256: ddbf9e453f12aeecc622b1ecb28c34f4d2db281b1e7469d7aec3eb5ba0163443
member_sha256: c42535305a987ca28019aef26b93cdf20cf539625d29fe0c28e253570d5790af
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridStyleLayout:SetCustomSortFunction — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridstylelayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [UILayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UILayout.md).

### Declaration

```text
UIGridStyleLayout:SetCustomSortFunction(function: Function = nil) -> ()
```

Sets the function used to determine the order of elements when SortOrder
is set to Custom.

This method is deprecated. Use [UIGridStyleLayout.SortOrder](SortOrder%20-%20property.md)
instead.

The function should take two arguments (each will be an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md)
child to compare), and return true if a comes before b, otherwise return
false. In other words, use this function the same way you would use a '
function. The sorting should be deterministic, otherwise sort will fail
and fall back to name order.

### Deprecation notice

This method is deprecated in favor of using other SortOrder means, such as
by Name or LayoutOrder.

### Parameters

**function** — `Function`

Default field: `"nil"`.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridStyleLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout#SetCustomSortFunction) · [Exact member record](../../../Records/Members/60894f44044dda0abccc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
