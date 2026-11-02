---
title: 'MDN — SVGStringList: insertItemBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/insertItemBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b97f230a075d517a04fd4da619cb781dbaa49410ea335ba0f8bfeab8a54c93e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — SVGStringList: insertItemBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/insertItemBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstringlist/insertitembefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgstringlist/insertitembefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGStringList.insertItemBefore`

## Reference text

The **`insertItemBefore()`** method of the [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md) interface inserts a new item into the list at the specified position. The first item is indexed 0. The inserted item is the item itself and not a copy.

- If the new item is already in a list, it is removed from its previous list before it is inserted into this list.
- If the item is already in this list, note that the index of the item to insert before is before the removal of the item.
- If the index is equal to 0, then the new item is inserted at the front of the list.
- If the index is greater than or equal to the [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/length), then the new item is appended to the end of the list.

## Syntax

```js-nolint
insertItemBefore(newItem, index)
```

### Parameters

- `newItem`
  - : The string to add to the list.
- `index`
  - : A non-negative integer that specifies the index of the item to insert the new item before.

### Return value

The string that was added to the list.

### Exceptions

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md) corresponds to a read-only attribute or when the object itself is read-only.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/insertItemBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGStringList/insertItemBefore)
