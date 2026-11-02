---
title: 'MDN — Element: currentCSSZoom property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/currentCSSZoom
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f20b2a5d958d44b6323dfd141bf5ae7044f32db1b17572941fc999957048550a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
---

# MDN — Element: currentCSSZoom property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Element: scroll() method](Web-API-Element-scroll--f9f1a15513.md) · [HTMLElement: offsetHeight property](Web-API-HTMLElement-offsetHeight--703207bce1.md) · [`zoom` CSS property](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/currentCSSZoom) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/currentcsszoom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/currentcsszoom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.currentCSSZoom`

## Reference text

The **`currentCSSZoom`** read-only property of the [Element](Web-API-Element--269bf6482f.md) interface provides the "effective" [CSS `zoom`](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md) of an element, taking into account the zoom applied to the element and all its parent elements.

The value calculated by multiplying the CSS `zoom` values of the element and all of its parents.
For example, if three elements with zoom values of 2, 1.5, and 3, are nested within each other, the most deeply nested element will have a `currentCSSZoom` value of 9.
If the element doesn't have a CSS box, for example because `display: none` is set on the element or one of its parents, then the `currentCSSZoom` is set to 1.

Note that some methods, such as [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md), return dimensions and position that are relative to the viewport, and hence include the effects of CSS `zoom`.
Other properties and methods return values that are relative to the element itself, and do not include the effects of zooming.
These include, for example, `client*` properties such as [Element.clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight), `scroll*()` methods like [Element.scroll()](Web-API-Element-scroll--f9f1a15513.md), and `offset*` properties such as [HTMLElement.offsetHeight](Web-API-HTMLElement-offsetHeight--703207bce1.md).
The `currentCSSZoom` property can be used to scale these values to adjust for the effects of zooming.

## Value

A number indicating the effective CSS zoom on the element, or 1 if the element is not rendered.

## Examples

This example demonstrates how the `currentCSSZoom` is calculated.

First we define a nested structure of `<div>` elements where the "parent" is unzoomed and contains a nested element "child1" that has `zoom: 2` applied, which in turn contains a nested element "child2" with `zoom: 3` applied.
The "child2" element contains two nested elements, one of which is not rendered, and neither of which have the zoom property applied.

```html
<div id="parent">
  parent
  <div style="zoom: 2" id="child1">
    child1 (zoom: 2)
    <div style="zoom: 3" id="child2">
      child2 (zoom: 3)
      <div id="child3-rendered">child3-rendered</div>
      <div style="display: none" id="child3-not-rendered">
        child3-not-rendered
      </div>
    </div>
  </div>
</div>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 95px;
  overflow: scroll;
  margin: 10px;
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

The JavaScript code logs the zoom value applied at each level along with its `currentCSSZoom` value.

```js
if ("currentCSSZoom" in Element.prototype) {
  const parent = document.querySelector("#parent");
  log(`parent (unzoomed). currentCSSZoom: ${parent.currentCSSZoom}`);
  const child1 = document.querySelector("#child1");
  log(`child1 (zoom: 2). currentCSSZoom: ${child1.currentCSSZoom}`);
  const child2 = document.querySelector("#child2");
  log(`child2 (zoom: 2). currentCSSZoom: ${child2.currentCSSZoom}`);
  const child3Rendered = document.querySelector("#child3-rendered");
  log(
    `child3-rendered (unzoomed). currentCSSZoom: ${child3Rendered.currentCSSZoom}`,
  );
  const child3NotRendered = document.querySelector("#child3-not-rendered");
  log(
    `child3-not-rendered (not rendered): ${child3NotRendered.currentCSSZoom}`,
  );
} else {
  log("Element.currentCSSZoom not supported in this browser");
}
```

The resulting rendered `<div>` structure and log are shown below.
First note that the parent, child1 and child2 have zoom levels 1, 2, and 3, respectively, and render at 1, 2 and 6 times the size of the parent text.
This is reflected by the logged `currentCSSZoom` values.

The `<div>` with id `child3-rendered` does not have `zoom` set but inherits the `currentCSSZoom` value of 6 as shown in the log.
The final `<div>` is not rendered and therefore has a `currentCSSZoom` value of 1.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/currentCSSZoom)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/currentCSSZoom)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/currentCSSZoom)

## See also

- [CSS `zoom`](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md)
