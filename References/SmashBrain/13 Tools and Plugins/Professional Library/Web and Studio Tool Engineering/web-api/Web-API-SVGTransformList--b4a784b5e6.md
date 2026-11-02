---
title: MDN — SVGTransformList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 011c5402b698ed92afef5c62bf7286d612dcb8eb1e78242bef67ff053af7714c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 660
---

# MDN — SVGTransformList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTransform](Web-API-SVGTransform--7494702328.md) · [SVGTransformList: insertItemBefore() method](Web-API-SVGTransformList-insertItemBefore--f259ba8a0a.md) · [SVGTransformList: replaceItem() method](Web-API-SVGTransformList-replaceItem--699b1adb78.md) · [Property accessors](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgtransformlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGTransformList`

## Reference text

The **`SVGTransformList`** interface defines a list of [SVGTransform](Web-API-SVGTransform--7494702328.md) objects.

An `SVGTransformList` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

An `SVGTransformList` is indexable and can be accessed like an array using [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). Reading an index is equivalent to calling [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/getItem). Assigning to an index is equivalent to calling [replaceItem()](Web-API-SVGTransformList-replaceItem--699b1adb78.md), including the exceptions it throws.

## Instance properties

- [numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/numberOfItems) *[read-only]*
  - : The number of items in the list.
- [length](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/length) *[read-only]*
  - : The number of items in the list.

## Instance methods

- [clear()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/clear)
  - : Clears all existing current items from the list, with the result being an empty list.
- [initialize()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/initialize)
  - : Clears all existing current items from the list and re-initializes the list to hold the single item specified by the parameter. If the inserted item is already in a list, it is removed from its previous list before it is inserted into this list. The inserted item is the item itself and not a copy. The return value is the item inserted into the list.
- [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/getItem)
  - : Returns the specified item from the list. The returned item is the item itself and not a copy. Any changes made to the item are immediately reflected in the list. The first item is number `0`.
- [insertItemBefore()](Web-API-SVGTransformList-insertItemBefore--f259ba8a0a.md)
  - : Inserts a new item into the list at the specified position. The first item is number `0`. If `newItem` is already in a list, it is removed from its previous list before it is inserted into this list. The inserted item is the item itself and not a copy. If the item is already in this list, note that the index of the item to insert before is before the removal of the item. If the `index` is equal to 0, then the new item is inserted at the front of the list. If the index is greater than or equal to `numberOfItems`, then the new item is appended to the end of the list.
- [replaceItem()](Web-API-SVGTransformList-replaceItem--699b1adb78.md)
  - : Replaces an existing item in the list with a new item. If `newItem` is already in a list, it is removed from its previous list before it is inserted into this list. The inserted item is the item itself and not a copy. If the item is already in this list, note that the index of the item to replace is before the removal of the item.
- [removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/removeItem)
  - : Removes an existing item from the list.
- [appendItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/appendItem)
  - : Inserts a new item at the end of the list. If `newItem` is already in a list it is removed from its previous list before it is inserted into this list. The inserted item is the item itself and not a copy.
- [createSVGTransformFromMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/createSVGTransformFromMatrix)
  - : Creates an `SVGTransform` object which is initialized to transform of type `SVG_TRANSFORM_MATRIX` and whose values are the given matrix. The values from the parameter matrix are copied, the matrix parameter is not adopted as `SVGTransform::matrix`.
- [consolidate()](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList/consolidate)
  - : Consolidates the list of separate `SVGTransform` objects by multiplying the equivalent transformation matrices together to result in a list consisting of a single `SVGTransform` object of type `SVG_TRANSFORM_MATRIX`. The consolidation operation creates new `SVGTransform` object as the first and only item in the list. The returned item is the item itself and not a copy. Any changes made to the item are immediately reflected in the list.

## Examples

### Using multiple SVGTransform objects

In this example we create a function that will apply three different transformations to the SVG element that has been clicked on. In order to do this we create a separate [SVGTransform](Web-API-SVGTransform--7494702328.md) object for each transformation — such as `translate`, `rotate`, and `scale`. We apply multiple transformation by appending the transform object to the `SVGTransformList` associated with an SVG element.

```html
<svg
  id="my-svg"
  viewBox="0 0 300 280"
  xmlns="http://www.w3.org/2000/svg"
  version="1.1">
  <desc>
    Example showing how to transform svg elements that using SVGTransform
    objects
  </desc>
  <polygon
    fill="orange"
    stroke="black"
    stroke-width="5"
    points="100,225 100,115 130,115 70,15 70,15 10,115 40,115 40,225" />
  <rect
    x="200"
    y="100"
    width="100"
    height="100"
    fill="yellow"
    stroke="black"
    stroke-width="5" />
  <text x="40" y="250" font-family="Verdana" font-size="16" fill="green">
    Click on a shape to transform it
  </text>
</svg>
```

```js
function transformMe(evt) {
  // svg root element to access the createSVGTransform() function
  const svgRoot = evt.target.parentNode;
  // SVGTransformList of the element that has been clicked on
  const tfmList = evt.target.transform.baseVal;

  // Create a separate transform object for each transform
  const translate = svgRoot.createSVGTransform();
  translate.setTranslate(50, 5);
  const rotate = svgRoot.createSVGTransform();
  rotate.setRotate(10, 0, 0);
  const scale = svgRoot.createSVGTransform();
  scale.setScale(0.8, 0.8);

  // apply the transformations by appending the SVGTransform objects to the SVGTransformList associated with the element
  tfmList.appendItem(translate);
  tfmList.appendItem(rotate);
  tfmList.appendItem(scale);
}

document.querySelector("polygon").addEventListener("click", transformMe);
document.querySelector("rect").addEventListener("click", transformMe);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList)

### Replacing a transform using bracket notation

In this example, an item in the list is replaced using bracket notation instead of [replaceItem()](Web-API-SVGTransformList-replaceItem--699b1adb78.md). Each time the button is pressed, the code reads the current angle from `transformList[0]`, creates a [SVGTransform](Web-API-SVGTransform--7494702328.md) rotated a further 15 degrees, and assigns it back to `transformList[0]`.

```html
<svg
  id="my-svg"
  viewBox="0 0 100 100"
  width="150"
  height="150"
  xmlns="http://www.w3.org/2000/svg">
  <rect
    x="30"
    y="30"
    width="40"
    height="40"
    fill="blue"
    transform="rotate(0, 50, 50)" />
</svg>
<button id="rotate">Rotate by 15 degrees</button>
```

```js
const svg = document.getElementById("my-svg");
const rect = svg.querySelector("rect");
const transformList = rect.transform.baseVal;

document.getElementById("rotate").addEventListener("click", () => {
  const rotate = svg.createSVGTransform();
  rotate.setRotate(transformList[0].angle + 15, 50, 50);
  // Equivalent to transformList.replaceItem(rotate, 0)
  transformList[0] = rotate;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGTransformList)
