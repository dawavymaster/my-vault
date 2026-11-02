---
title: 'MDN — SVGLengthList: insertItemBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/insertItemBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58bc56e2cba9fd6ddd7b39e34c7ddfd32bc8051601e916092401f97266bd3fa3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — SVGLengthList: insertItemBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGLength](Web-API-SVGLength--2a10c9d440.md) · [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/insertItemBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglengthlist/insertitembefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglengthlist/insertitembefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGLengthList.insertItemBefore`

## Reference text

The **`insertItemBefore()`** method of the [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md) interface inserts a new item into the list at the specified position. The first item is indexed 0. The inserted item is the item itself and not a copy.

- If the new item is already in a list, it is removed from its previous list before it is inserted into this list.
- If the item is already in this list, note that the index of the item to insert before is before the removal of the item.
- If the index is equal to 0, then the new item is inserted at the front of the list.
- If the index is greater than or equal to the [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/length), then the new item is appended to the end of the list.

## Syntax

```js-nolint
insertItemBefore(newItem, index)
```

### Parameters

- `newItem`
  - : The [SVGLength](Web-API-SVGLength--2a10c9d440.md) to add to the list.
- `index`
  - : A non-negative integer that specifies the index of the item to insert the new item before.

### Return value

The [SVGLength](Web-API-SVGLength--2a10c9d440.md) that was added to the list.

### Exceptions

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the list is read-only.

## Examples

See [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md) for a complete example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/insertItemBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLengthList/insertItemBefore)
