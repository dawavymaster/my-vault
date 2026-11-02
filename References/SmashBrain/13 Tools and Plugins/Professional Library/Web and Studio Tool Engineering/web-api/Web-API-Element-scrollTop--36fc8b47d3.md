---
title: 'MDN — Element: scrollTop property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95efb8ea6d14ee22971f2f0a46dc9ece5b023952e41769d91517b3efdd44d9da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — Element: scrollTop property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: clientTop property](Web-API-Element-clientTop--cb6fb8fa83.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Element: scroll() method](Web-API-Element-scroll--f9f1a15513.md) · [Element: scrollHeight property](Web-API-Element-scrollHeight--b28b5ce8db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrolltop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrolltop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.scrollTop`

## Reference text

The **`scrollTop`** property of the [Element](Web-API-Element--269bf6482f.md) interface gets or sets the number of pixels by which an element's content is scrolled from its top edge. This value is subpixel precise in modern browsers, meaning that it isn't necessarily a whole number.

## Value

A double-precision floating-point value indicating the number of pixels by which the element is currently scrolled vertically from the origin, where a positive value means the element is scrolled down (to reveal more content to the bottom). If the element isn't scrolled at all up or down, then `scrollTop` is 0. If the document is not the active document, the returned value is 0. If the document is rendered on a subpixel-precise device, then the returned value is also subpixel-precise and may contain a decimal component.

It's possible for `scrollTop` to be negative if the element can be scrolled up from the initial containing block. For example, if the element's [flex-direction](../web-css/Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) is `column-reverse` and content grows upwards, then `scrollTop` is `0` when the scrollbar is at its bottommost position (at the start of the scrolled content), and then increasingly negative as you scroll towards the end of the content.

Safari responds to overscrolling by updating `scrollTop` beyond the maximum scroll position (unless the default "bounce" effect is disabled, such as by setting [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) to `none`), while Chrome and Firefox do not. For example, `scrollTop` may be negative on Safari just by continuing to scroll up when the element is already at the top.

The `scrollTop` property can be set, which causes the element to scroll to the specified vertical position, in the same way as using [Element.scroll()](Web-API-Element-scroll--f9f1a15513.md) with `behavior: "auto"`.

## Examples

### Scrolling an element

In this example, try scrolling the container with the dashed border, and see how the value of `scrollTop` changes.

#### HTML

```html
<div id="container">
  <p>
    Far out in the uncharted backwaters of the unfashionable end of the western
    spiral arm of the Galaxy lies a small unregarded yellow sun. Orbiting this
    at a distance of roughly ninety-two million miles is an utterly
    insignificant little blue green planet whose ape-descended life forms are so
    amazingly primitive that they still think digital watches are a pretty neat
    idea.
  </p>
</div>

<div id="output">scrollTop: 0</div>
```

#### CSS

```css
#container {
  overflow: scroll;
  height: 150px;
  width: 150px;
  border: 5px dashed orange;
}

#output {
  padding: 1rem 0;
}
```

#### JavaScript

```js
const container = document.querySelector("#container");
const output = document.querySelector("#output");

container.addEventListener("scroll", (event) => {
  output.textContent = `scrollTop: ${container.scrollTop}`;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTop)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollTop)

## See also

- [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md)
- [HTMLElement.offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetTop)
- [Element.clientTop](Web-API-Element-clientTop--cb6fb8fa83.md)
- [Element.scrollHeight](Web-API-Element-scrollHeight--b28b5ce8db.md)
- [Element.scrollWidth](Web-API-Element-scrollWidth--f423a006c0.md)
- [Element.scrollLeft](Web-API-Element-scrollLeft--90816433f1.md)
- [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
- [Element.scrollTo()](Web-API-Element-scrollTo--1ed48dd90c.md)
