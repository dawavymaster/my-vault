---
title: 'MDN — SVGTransformList: insertItemBefore() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/insertItemBefore
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 65f1595ee3a9a6b608452c0c4b3ccda42ae6e5d2d1e466e08ca959267f514e6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — SVGTransformList: insertItemBefore() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGTransform](Web-API-SVGTransform--7494702328.md) · [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/insertItemBefore) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/insertitembefore/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/insertitembefore/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGTransformList.insertItemBefore`

## Reference text

The `insertItemBefore()` method of the [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md) interface inserts a new item into the list at the specified position.

The first item is indexed at `0`. The inserted item is the item itself and not a copy.

- If `newItem` is already in a list, it is removed from its previous list before it is inserted into this list.

- If the item is already in this list, note that the `index` of the item to insert before is before the removal of the item.

- If the `index` is equal to `0`, then the new item is inserted at the front of the list.

- If the `index` is greater than or equal to [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/numberOfItems), then the new item is appended to the end of the list.

## Syntax

```js-nolint
insertItemBefore(newItem, index)
```

### Parameters

- `newItem`
  - : An [SVGTransform](Web-API-SVGTransform--7494702328.md) item that is inserted into the list.
- `index`
  - : An `integer`; the index where the new item should be inserted as an unsigned long.

### Return value

An [SVGTransform](Web-API-SVGTransform--7494702328.md) object; the inserted item from the list.

### Exceptions

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md) corresponds to a read-only attribute or when the object itself is read-only.

## Examples

### Inserting a Transformation into the List

```html
<svg width="200" height="200" id="mySvg">
  <rect width="100" height="100" fill="blue" />
</svg>
```

```js
const svgElement = document.querySelector("svg");
const rectElement = svgElement.querySelector("rect");

// Access the transform list of the <rect> element
const transformList = rectElement.transform.baseVal;

// Create a new translate transformation
const translateTransform = svgElement.createSVGTransform();
translateTransform.setTranslate(50, 50);

// Insert the translation transformation at the beginning of the list
transformList.insertItemBefore(translateTransform, 0);

// The transformation list length and type
console.log(`Number of transformations: ${transformList.length}`); // Output: 1
console.log(`Transformation Type: ${transformList.getItem(0).type}`); // Output: 2 (e.g. SVG_TRANSFORM_TRANSLATE)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/insertItemBefore)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/insertItemBefore)

## See also

- [SVGTransform](Web-API-SVGTransform--7494702328.md)
