---
title: MDN — SVGPointList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28c555ee27e6f9ec26534dba1ed9377c46d4853532aa17ad8429d461234416b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — SVGPointList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [Property accessors](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpointlist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpointlist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGPointList`

## Reference text

The **`SVGPointList`** interface represents a list of [DOMPoint](Web-API-DOMPoint--d32220380e.md) objects.

An `SVGPointList` can be designated as read-only, which means that attempts to modify the object will result in an exception being thrown.

An `SVGPointList` object is indexable and can be accessed like an array using [bracket notation](../web-javascript/Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). Reading an index is equivalent to calling [getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/getItem). Assigning to an index is equivalent to calling [replaceItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/replaceItem), including the exceptions it throws.

## Instance properties

- [SVGPointList.length](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/length) *[read-only]*
  - : Returns the number of points in the list.
- [SVGPointList.numberOfItems](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/numberOfItems) *[read-only]*
  - : Returns the number of points in the list.

## Instance methods

- [SVGPointList.clear()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/clear)
  - : Removes all items in the list.
- [SVGPointList.initialize()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/initialize)
  - : First removes all items in the list, then adds a single value to the list.
- [SVGPointList.getItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/getItem)
  - : Gets an item from the list at a specified position.
- [SVGPointList.insertItemBefore()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/insertItemBefore)
  - : Inserts an element into the list at a specified position.
- [SVGPointList.replaceItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/replaceItem)
  - : Replaces an item in the list with a new item.
- [SVGPointList.removeItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/removeItem)
  - : Removes an item from the list.
- [SVGPointList.appendItem()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList/appendItem)
  - : Adds an item to the end of the list.

## Examples

The following example shows an SVG which contains a [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline) with five coordinate pairs. The `points` property returns an `SVGPointList`.

```html
<svg viewBox="-10 -10 120 120" xmlns="http://www.w3.org/2000/svg">
  <polyline
    id="example"
    stroke="black"
    fill="none"
    points="50,0 21,90 98,35 2,35 79,90" />
</svg>
```

```js
const example = document.getElementById("example");
console.log(example.points); // An SVGPointList
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPointList)
