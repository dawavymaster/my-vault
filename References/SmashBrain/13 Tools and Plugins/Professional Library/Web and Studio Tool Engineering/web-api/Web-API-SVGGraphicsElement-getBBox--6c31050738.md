---
title: 'MDN — SVGGraphicsElement: getBBox() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f29b68a9b953613237838976695f9518410fdb1497b4d568264e46461e3332c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 493
---

# MDN — SVGGraphicsElement: getBBox() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [SVGRect](Web-API-SVGRect--859a360f57.md) · [`clip-path` CSS property](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`fill` CSS property](../web-css/Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`stroke` CSS property](../web-css/Web-CSS-Reference-Properties-stroke--f64804a01d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggraphicselement/getbbox/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svggraphicselement/getbbox/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGGraphicsElement.getBBox`

## Reference text

The **`getBBox()`** method of the [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement) interface returns the smallest rectangle that contains the element. The rectangle is measured in the user coordinate system of the element, with the geometry attributes of the element and its descendants applied.

By default, the rectangle covers only the shape of the element. The `options` parameter lets you include the stroke and the markers as well, and limit the rectangle to the part of the element that its clipping path leaves visible.

> [!NOTE]
> `getBBox()` returns the bounding box as it is at the time of the call, even if the element hasn't been rendered yet. It also doesn't account for any transformation applied to the element or its parents.

> [!NOTE]
> `getBBox()` returns different values than [getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md), because the latter returns values relative to the viewport.

## Syntax

```js-nolint
getBBox()
getBBox(options)
```

### Parameters

- `options` *[experimental]* *[optional]*
  - : An object that controls which parts of the element are included in the bounding box. It can have the following properties:
    - `fill` *[optional]*
      - : A boolean value indicating whether the shape of the element is included in the bounding box. Defaults to `true`. The shape is included even when the element has no fill, so an element with [fill](../web-css/Web-CSS-Reference-Properties-fill--2112d9f858.md) set to `none` still contributes to the bounding box.
    - `stroke` *[optional]*
      - : A boolean value indicating whether the stroke of the element is included in the bounding box, together with its line caps and line joins. Defaults to `false`. It has no effect when the [stroke](../web-css/Web-CSS-Reference-Properties-stroke--f64804a01d.md) property is `none`.
    - `markers` *[optional]*
      - : A boolean value indicating whether the markers of the element are included in the bounding box. Defaults to `false`. Each marker contributes the shapes drawn inside it, rather than the entire area defined by its [markerWidth](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/markerWidth) and [markerHeight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/markerHeight) attributes.
    - `clipped` *[optional]*
      - : A boolean value indicating whether the bounding box is limited to the part of the element that its [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) leaves visible. Defaults to `false`.

### Return value

A [DOMRect](Web-API-DOMRect--644afed58e.md) object describing the bounding box in the user coordinate system of the element, regardless of any transformation applied to the element or its parents.

> [!NOTE]
> Browsers currently return an [SVGRect](Web-API-SVGRect--859a360f57.md) object defined in SVG 1.1, which has the same `x`, `y`, `width`, and `height` properties, but isn't a `DOMRect` instance.

## Examples

### Comparing bounding boxes

This example outlines the same [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) element twice. The green outline is an SVG [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) placed with the rectangle returned by `getBBox()`, and the red one is an absolutely positioned [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) placed with the rectangle returned by [getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md). Both outlines cover the same text, but the values below them differ: `getBBox()` reports user units, while `getBoundingClientRect()` reports CSS pixels relative to the viewport.

#### HTML

```html
<svg viewBox="0 0 200 60" xmlns="http://www.w3.org/2000/svg">
  <g id="greeting">
    <text x="5" y="16" transform="scale(2, 2)">Hello World!</text>
    <text x="8" y="32" transform="translate(0 20) scale(1.25 1)">
      Hello World Again!
    </text>
  </g>
  <rect id="bbox" stroke="green" stroke-width="2" fill="none" />
</svg>

<div id="client-rect"></div>
<ul id="legend"></ul>
```

#### CSS

```css
svg {
  max-width: 400px;
}

#client-rect {
  position: absolute;
  box-sizing: border-box;
  border: 2px dashed red;
}

ul {
  padding-inline-start: 1em;
  font-family: monospace;
  line-height: 1.5;
}
```

#### JavaScript

```js
const greeting = document.querySelector("#greeting");
const legend = document.querySelector("#legend");

const bbox = greeting.getBBox();
const outline = document.querySelector("#bbox");
outline.setAttribute("x", bbox.x);
outline.setAttribute("y", bbox.y);
outline.setAttribute("width", bbox.width);
outline.setAttribute("height", bbox.height);

const clientRect = greeting.getBoundingClientRect();
const overlay = document.querySelector("#client-rect");
overlay.style.left = `${clientRect.x + window.scrollX}px`;
overlay.style.top = `${clientRect.y + window.scrollY}px`;
overlay.style.width = `${clientRect.width}px`;
overlay.style.height = `${clientRect.height}px`;

for (const [label, rect] of [
  ["getBBox()", bbox],
  ["getBoundingClientRect()", clientRect],
]) {
  const item = document.createElement("li");
  item.textContent = `${label} → ${rect.x.toFixed(1)}, ${rect.y.toFixed(1)}, ${rect.width.toFixed(1)}, ${rect.height.toFixed(1)}`;
  legend.append(item);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox)

### Bounding box options

This example draws a path with a thick stroke, a marker at each end, and a clipping path. Each call to `getBBox()` turns on one more option, and each resulting rectangle is outlined in a different color: the shape alone in red, the stroke added in green, the markers added in orange, and the result clipped in black.

#### HTML

```html
<svg viewBox="0 0 200 150" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker
      id="dot"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerUnits="userSpaceOnUse"
      markerWidth="30"
      markerHeight="30">
      <circle cx="5" cy="5" r="5" fill="rebeccapurple" />
    </marker>
    <clipPath id="clip">
      <rect x="40" y="40" width="120" height="80" />
    </clipPath>
  </defs>

  <path
    id="chevron"
    d="M 50 100 L 100 50 L 150 100"
    fill="none"
    stroke="cornflowerblue"
    stroke-width="20"
    marker-start="url(#dot)"
    marker-end="url(#dot)"
    clip-path="url(#clip)" />

  <g fill="none" stroke-width="1">
    <rect id="fill-box" stroke="red" />
    <rect id="stroke-box" stroke="green" />
    <rect id="markers-box" stroke="orange" />
    <rect id="clipped-box" stroke="black" />
  </g>
</svg>

<ul id="legend"></ul>
```

#### CSS

```css
svg {
  max-width: 400px;
}

ul {
  padding-inline-start: 1em;
  font-family: monospace;
  line-height: 1.5;
}
```

#### JavaScript

```js
const chevron = document.querySelector("#chevron");
const legend = document.querySelector("#legend");

const variants = [
  { id: "fill-box", label: "getBBox()", options: {} },
  {
    id: "stroke-box",
    label: "getBBox({ stroke: true })",
    options: { stroke: true },
  },
  {
    id: "markers-box",
    label: "getBBox({ stroke: true, markers: true })",
    options: { stroke: true, markers: true },
  },
  {
    id: "clipped-box",
    label: "getBBox({ stroke: true, markers: true, clipped: true })",
    options: { stroke: true, markers: true, clipped: true },
  },
];

for (const { id, label, options } of variants) {
  const box = chevron.getBBox(options);

  const outline = document.querySelector(`#${id}`);
  outline.setAttribute("x", box.x);
  outline.setAttribute("y", box.y);
  outline.setAttribute("width", box.width);
  outline.setAttribute("height", box.height);

  const item = document.createElement("li");
  item.style.color = outline.getAttribute("stroke");
  item.textContent = `${label} → ${box.x.toFixed(1)}, ${box.y.toFixed(1)}, ${box.width.toFixed(1)}, ${box.height.toFixed(1)}`;
  legend.append(item);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement/getBBox)

## See also

- [getBBox in SVG Primer](https://www.w3.org/Graphics/SVG/IG/resources/svgprimer.html#getBBox)
