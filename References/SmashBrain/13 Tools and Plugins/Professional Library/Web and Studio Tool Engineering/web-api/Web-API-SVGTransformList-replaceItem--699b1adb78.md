---
title: 'MDN — SVGTransformList: replaceItem() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/replaceItem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b285b53ae433f7c16f00b54c7e8a1de10024f75625757f0bb9105591a1236e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — SVGTransformList: replaceItem() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGTransform](Web-API-SVGTransform--7494702328.md) · [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/replaceItem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/replaceitem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/replaceitem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGTransformList.replaceItem`

## Reference text

The `replaceItem()` method of the [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md) interface replaces an existing item in the list with a new item.

The inserted item is the item itself and not a copy.

- If `newItem` is already in a list, it is removed from its previous list before it is inserted into this list.

- If the item is already in this list, note that the `index` of the item to replace is before the removal of the item.

Assigning to an index of the list has the same effect as calling this method, except that there is no return value.

## Syntax

```js-nolint
replaceItem(newItem, index)
```

### Parameters

- `newItem`
  - : A [SVGTransform](Web-API-SVGTransform--7494702328.md) item that is inserted into the list.
- `index`
  - : An `integer`; the index where the new item should replace the existing one, as an unsigned long.

### Return value

An [SVGTransform](Web-API-SVGTransform--7494702328.md) object; the inserted item from the list.

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md) corresponds to a read-only attribute or when the object itself is read-only.

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the index number is greater than or equal to [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/numberOfItems).

## Examples

### Replacing a Transformation in the List

```html
<svg width="200" height="200" id="mySvg">
  <rect width="100" height="100" fill="blue" transform="translate(50,50)" />
</svg>
```

```js
const svgElement = document.querySelector("svg");
const rectElement = svgElement.querySelector("rect");

// Access the transform list of the <rect> element
const transformList = rectElement.transform.baseVal;

// Create a new rotation transformation
const rotateTransform = svgElement.createSVGTransform();
rotateTransform.setRotate(45, 50, 50);

transformList.replaceItem(rotateTransform, 0);

// Log the details of the new transformation
console.log(`New Transformation Type: ${transformList.getItem(0).type}`); // Output: 4 (e.g. SVG_TRANSFORM_ROTATE)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/replaceItem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/replaceItem)

## See also

- [SVGTransform](Web-API-SVGTransform--7494702328.md)
- [SVGTransformList.numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/numberOfItems)
