---
title: 'MDN — Element: getBoundingClientRect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ca1a1ab8b94931be49e81140db7a88d2765921c43891deaa550463e2fae465d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — Element: getBoundingClientRect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [Element: getClientRects() method](Web-API-Element-getClientRects--359330b661.md) · [Window: scrollX property](Web-API-Window-scrollX--0f6030106d.md) · [Window: scrollY property](Web-API-Window-scrollY--5acf7278f3.md) · [`box-sizing` CSS property](../web-css/Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getboundingclientrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getboundingclientrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getBoundingClientRect`

## Reference text

The **`Element.getBoundingClientRect()`** method returns a
[DOMRect](Web-API-DOMRect--644afed58e.md) object providing information about the size of an element and its
position relative to the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md).

## Syntax

```js-nolint
getBoundingClientRect()
```

### Parameters

None.

### Return value

The returned value is a [DOMRect](Web-API-DOMRect--644afed58e.md) object which is the smallest rectangle
which contains the entire element, including its padding and border-width. The
`left`, `top`, `right`, `bottom`,
`x`, `y`, `width`, and `height` properties
describe the position and size of the overall rectangle in pixels. Properties other than
`width` and `height` are relative to the top-left of the viewport.

[Source image: DOMRect object that is the smallest rectangle containing the entire element.](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect/element-box-diagram.png)

The `width` and `height` properties of the [DOMRect](Web-API-DOMRect--644afed58e.md)
object returned by the method include the `padding` and
`border-width`, not only the content width/height. In the standard box model,
this would be equal to the `width` or `height` property of the
element + `padding` + `border-width`. But
if [`box-sizing: border-box`](../web-css/Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) is
set for the element this would be directly equal to its `width` or
`height`.

The returned value can be thought of as the union of the rectangles returned by
[getClientRects()](Web-API-Element-getClientRects--359330b661.md) for the element, i.e., the CSS
border-boxes associated with the element.

Empty border-boxes are completely ignored. If all the element's border-boxes are empty,
then a rectangle is returned with a `width` and `height` of zero
and where the `top` and `left` are the top-left of the border-box
for the first CSS box (in content order) for the element.

The amount of scrolling that has been done of the viewport area (or any other
scrollable element) is taken into account when computing the bounding rectangle. This
means that the rectangle's boundary edges (`top`, `right`,
`bottom`, `left`) change their values every time the scrolling
position changes (because their values are relative to the viewport and not absolute).

If you need the bounding rectangle relative to the top-left corner of the document,
just add the current scrolling position to the `top` and `left`
properties (these can be obtained using [window.scrollY](Web-API-Window-scrollY--5acf7278f3.md) and
[window.scrollX](Web-API-Window-scrollX--0f6030106d.md)) to get a bounding rectangle which is independent from the
current scrolling position.

## Examples

### Basic

This simple example retrieves the `DOMRect` object representing the bounding
client rect of a simple `<div>` element, and prints out its properties
below it.

```html
<div></div>
```

```css
div {
  width: 400px;
  height: 200px;
  padding: 20px;
  margin: 50px auto;
  background: purple;
}
```

```js
let elem = document.querySelector("div");
let rect = elem.getBoundingClientRect();
for (const key in rect) {
  if (typeof rect[key] !== "function") {
    let para = document.createElement("p");
    para.textContent = `${key} : ${rect[key]}`;
    document.body.appendChild(para);
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)

Notice how the `width`/`height` are equal to its
`width`/`height` + `padding`.

Also note how the values of `x`/`left`,
`y`/`top`, `right`, and `bottom` are equal
to the absolute distance from the relevant edge of the viewport to that side of the
element, in each case.

### Scrolling

This example demonstrates how bounding client rect is changing when document is scrolled.

```html
<div id="example"></div>
<div id="controls"></div>
```

```css
div#example {
  width: 400px;
  height: 200px;
  padding: 20px;
  margin: 50px auto;
  background: purple;
}

body {
  padding-bottom: 1000px;
}
p {
  margin: 0;
}
```

```js
function update() {
  const container = document.getElementById("controls");
  const elem = document.getElementById("example");
  const rect = elem.getBoundingClientRect();

  container.textContent = "";
  for (const key in rect) {
    if (typeof rect[key] !== "function") {
      let para = document.createElement("p");
      para.textContent = `${key} : ${rect[key]}`;
      container.appendChild(para);
    }
  }
}

document.addEventListener("scroll", update);
update();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect)

## See also

- [getClientRects()](Web-API-Element-getClientRects--359330b661.md)
