---
title: 'MDN — Element: scrollWidth property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9d5dfa8f2d6c5ed39ea201691afcc708e375d6b2c7732130d254bfd4d3619a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Element: scrollWidth property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Element: scrollHeight property](Web-API-Element-scrollHeight--b28b5ce8db.md) · [Element: scrollLeft property](Web-API-Element-scrollLeft--90816433f1.md) · [Element: scrollTo() method](Web-API-Element-scrollTo--1ed48dd90c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollwidth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollwidth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.scrollWidth`

## Reference text

The **`scrollWidth`** read-only property of the [Element](Web-API-Element--269bf6482f.md) interface is a measurement of the width of an element's content, including content not visible on the screen due to overflow.

The `scrollWidth` value is equal to the minimum width the element would require in order to fit all the content in the viewport without using a horizontal scrollbar. The width is measured in the same way as [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth): it includes the element's padding, but not its border, margin or vertical scrollbar (if present). It can also include the width of pseudo-elements such as [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) or [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md). If the element's content can fit without a need for horizontal scrollbar, its `scrollWidth` is equal to [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth).

## Value

An integer.

## Examples

### Detecting overflowing content

In this example, we use the `scrollWidth` property to check if the content of an element is overflowing its boundaries. We have two `div` elements, the first with a width of `100px`, and the second without a fixed width. Their content is exactly the same, and we display a message about whether each one is overflowing its container.

#### HTML

```html
<div id="div1">FooBar-FooBar-FooBar-FooBar</div>
<button id="button1">Check for overflow</button>
<pre id="log1"></pre>
<div id="div2">FooBar-FooBar-FooBar-FooBar</div>
<button id="button2">Check for overflow</button>
<pre id="log2"></pre>
```

#### CSS

```css
div {
  padding: 0.15em;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

button {
  margin: 0.15em 0 0.5em 0;
}

pre {
  margin: 0.5em 0;
}

#div1 {
  width: 100px;
}

#log1 {
  margin-bottom: 2em;
}
```

#### JavaScript

```js
const button1 = document.getElementById("button1");
const button2 = document.getElementById("button2");

const div1 = document.getElementById("div1");
const div2 = document.getElementById("div2");

const log1 = document.getElementById("log1");
const log2 = document.getElementById("log2");

// Check if the scrollWidth is bigger than the clientWidth or not
function isOverflowing(element) {
  return element.scrollWidth > element.clientWidth;
}

function checkOverflow(element, log) {
  if (isOverflowing(element)) {
    log.innerText = `Content is overflowing, scrollWidth is ${element.scrollWidth}px`;
  } else {
    log.innerText = `No overflows, scrollWidth is ${element.scrollWidth}px`;
  }
}

button1.addEventListener("click", () => {
  checkOverflow(div1, log1);
});

button2.addEventListener("click", () => {
  checkOverflow(div2, log2);
});
```

#### Result

Click the buttons to check if the content is overflowing the containers.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollWidth)

## See also

- [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md)
- [HTMLElement.offsetWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetWidth)
- [Element.clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth)
- [Element.scrollHeight](Web-API-Element-scrollHeight--b28b5ce8db.md)
- [Element.scrollLeft](Web-API-Element-scrollLeft--90816433f1.md)
- [Element.scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md)
- [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
- [Element.scrollTo()](Web-API-Element-scrollTo--1ed48dd90c.md)
