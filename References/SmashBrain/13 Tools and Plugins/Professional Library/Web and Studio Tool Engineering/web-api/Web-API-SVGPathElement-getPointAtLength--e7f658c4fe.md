---
title: 'MDN — SVGPathElement: getPointAtLength() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPointAtLength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 458e27e11f6147306a43578a1ef59f57b2ccd537a6859c7778aaf7393365a3fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — SVGPathElement: getPointAtLength() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [SVGPathElement](Web-API-SVGPathElement--a81470263c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPointAtLength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/getpointatlength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/getpointatlength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGPathElement.getPointAtLength`

## Reference text

The **`getPointAtLength()`** method of the [SVGPathElement](Web-API-SVGPathElement--a81470263c.md) interface returns the point at a given distance along the path.

## Syntax

```js-nolint
getPointAtLength(distance)
```

### Parameters

- `distance`
  - : A number indicating the distance along the path

### Return value

A [DOMPoint](Web-API-DOMPoint--d32220380e.md) indicating the point at a given distance along the path.

### Examples

#### Getting the midpoint of a `<path>`

In this example, we determine the midpoint of a path by getting the point that is half way along the length of the path.

We define an SVG that includes two paths: a basic line and a complex heart shape.

The path that creates the heart is approximately 275 units long.

```html
<svg width="200" height="100">
  <path
    id="heart"
    fill="red"
    d="M 10,30
           A 20,20 0,0,1 50,30
           A 20,20 0,0,1 90,30
           Q 90,60 50,90
           Q 10,60 10,30 z" />
  <path id="line" d="M 0,30 h100" stroke="black" />
</svg>
```

The line is horizontal, starting at `0, 30` and is 100 units long.
The path of the heart starts at `10, 30` and is approximately 275 units long.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 70px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

We know the length of the line is 100 units, and hence that `50` is the mid point.
We use the [SVGPathElement.getTotalLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getTotalLength) method to get the length of the heart's path, dividing it by `2` to get the mid-point distance.
We then use the `getPointAtLength()` method to return the mid point as a `DOMPoint`.
We display the `x` and `y` coordinates for each mid point.

```js
const basicPath = document.getElementById("line");
const complexPath = document.getElementById("heart");

// Get the length of the heart and divide by 2
const halfLength = complexPath.getTotalLength() / 2;

// Access the getPointAtLength property
const basicMidPoint = basicPath.getPointAtLength(50);
const complexMidPoint = complexPath.getPointAtLength(halfLength);

// The base value of the pathLength attribute
log(`Line mid point: ${basicMidPoint.x}, ${basicMidPoint.y}`);
log(`Heart mid point: ${complexMidPoint.x}, ${complexMidPoint.y}`);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPointAtLength)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPointAtLength)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPointAtLength)

## See also

- [SVGPathElement.getTotalLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getTotalLength)
- [DOMPoint.x](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/x)
- [DOMPoint.y](https://developer.mozilla.org/en-US/docs/Web/API/DOMPoint/y)
