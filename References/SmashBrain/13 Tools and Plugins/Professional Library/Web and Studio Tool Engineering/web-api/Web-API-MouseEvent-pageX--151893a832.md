---
title: 'MDN — MouseEvent: pageX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ccc0dbcb904e285e97d0cbdf3b2bdbec1aae6f80f261b8b97530086c441a7cfe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 507
---

# MDN — MouseEvent: pageX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [Element: mouseenter event](Web-API-Element-mouseenter_event--810d951d8f.md) · [Element: mouseleave event](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/pagex/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mouseevent/pagex/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MouseEvent.pageX`

## Reference text

The **`pageX`** read-only property of the [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md) interface returns the X (horizontal) coordinate (in pixels) at which the mouse was clicked, relative to the left edge of the entire document.
This includes any portion of the document not currently visible.

Being based on the edge of the document as it is, this property takes into account any horizontal scrolling of the page.
For example, if the page is scrolled such that 200 pixels of the left side of the document are scrolled out of view, and the mouse is clicked 100 pixels inward from the left edge of the view, the value returned by `pageX` will be 300.

Originally, this property was defined as a `long` integer. The [CSSOM View Module](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) redefined it as a
`double` float. See the [Browser compatibility](#browser_compatibility) section for
details.

See [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) for additional information about coordinates specified in this fashion.

## Value

A `double` floating-point number of pixels from the left edge of the _document_ at which the mouse was clicked, regardless of any scrolling or viewport positioning that may be in effect.

This property was originally specified in the Touch Events specification as a long integer, but was redefined in the CSSOM View Module to be a double-precision
floating-point number to allow for subpixel precision.
Even though numeric types both are represented by `Number` in JavaScript, they may be handled differently internally in the browser's code, resulting in potential behavior differences.

See [Browser compatibility](#browser_compatibility) to learn which browsers have been updated to use the revised data type.

## Examples

### Showing the mouse position relative to page origin

Let's take a look at an example that shows you the mouse's position relative to the page's origin.
Since this example is presented in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), that top-left corner is the top-left corner of the frame, not the browser window.

#### HTML

```html
<div class="box">
  <p>Move the mouse around in this box to watch its coordinates change.</p>
  <p><code>pageX</code>: <span id="x">n/a</span></p>
  <p><code>pageY</code>: <span id="y">n/a</span></p>
</div>
```

The HTML is simple; the box we'll be watching for mouse events on is given the class `"box"`.
It has two `<span>` elements, one with the ID `"x"` and one with the ID `"y"`.
Those will be updated each time an event occurs to contain the latest mouse coordinates relative to the page.

#### CSS

The CSS used for this example is shown below.

```css
.box {
  width: 400px;
  height: 250px;
  border: 2px solid darkblue;
  background-color: blue;
  color: white;
  font:
    16px "Zilla",
    "Open Sans",
    "Helvetica",
    "Arial",
    sans-serif;
}
```

#### JavaScript

```js
const box = document.querySelector(".box");
const pageX = document.getElementById("x");
const pageY = document.getElementById("y");

function updateDisplay(event) {
  pageX.innerText = event.pageX;
  pageY.innerText = event.pageY;
}

box.addEventListener("mousemove", updateDisplay);
box.addEventListener("mouseenter", updateDisplay);
box.addEventListener("mouseleave", updateDisplay);
```

The JavaScript code uses [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to register the function `updateDisplay()` as the event handler for the [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [mouseenter](Web-API-Element-mouseenter_event--810d951d8f.md), and [mouseleave](Web-API-Element-mouseleave_event--1ecb9a2bd3.md) events.

`updateDisplay()` replaces the contents of the [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements meant to contain the X and Y coordinates with the values of `pageX`
and [pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY).

#### Result

Try this out here:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageX)

### More examples

You can also see an example that demonstrates [how to access the mouse position](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) information in every available coordinate system.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageX)

Prior to being added to the CSSOM View specification, `pageX` and `pageY` were available on the [UIEvent](Web-API-UIEvent--e4c2b9104f.md) interface in a limited subset of browsers for a short time.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageX)

## See also

- [MouseEvent.pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY)
- [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md)
