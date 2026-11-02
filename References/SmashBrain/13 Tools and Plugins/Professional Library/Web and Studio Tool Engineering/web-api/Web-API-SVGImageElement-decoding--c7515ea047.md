---
title: 'MDN — SVGImageElement: decoding property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement/decoding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9442c1c3b534720c4ae31ad640ecbf586b8bc1af52f380673a4296bc1b28df0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — SVGImageElement: decoding property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGImageElement: decode() method](Web-API-SVGImageElement-decode--5e59c9aa03.md) · [decoding](../web-svg/Web-SVG-Reference-Attribute-decoding--2810f5f4c2.md) · [<image>](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement/decoding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgimageelement/decoding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgimageelement/decoding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGImageElement.decoding`

## Reference text

The **`decoding`** property of the [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement) interface provides a hint to the browser as to whether it should perform image decoding synchronously or asynchronously.

## Value

A string representing the decoding hint. Possible values are:

- `"sync"`
  - : Decode the image synchronously for atomic presentation with other content.
- `"async"`
  - : Decode the image asynchronously and allow other content to be rendered before this completes.
- `"auto"`
  - : No preference for the decoding mode; the browser decides what is best for the user. This is the default value, but different browsers have different defaults:
    - Chromium defaults to `"sync"`.
    - Firefox defaults to `"async"`.
    - Safari defaults to `"sync"` except in a small number of circumstances.

## Usage notes

The `decoding` property provides a hint to the browser as to whether it should perform image decoding along with other tasks in a single step (`"sync"`), or allow other content to be rendered before this completes (`"async"`). In reality, the differences between the two values are often difficult to perceive and, where there are differences, there is often a better way.

For images that are inserted into the DOM inside the viewport, `"async"` can result in flashes of unstyled content, while `"sync"` can result in small amounts of [jank](https://developer.mozilla.org/en-US/docs/Glossary/Jank). Using the [SVGImageElement.decode()](Web-API-SVGImageElement-decode--5e59c9aa03.md) method is usually a better way to achieve atomic presentation without holding up other content.

For images inserted into the DOM outside of the viewport, modern browsers will usually decode them before they are scrolled into view and there will be no noticeable difference using either value.

## Examples

In the below example, you'll likely get an empty image shown on the page as the image is downloaded. Setting `decoding` won't prevent that.

```js
const SVG_NS = "http://www.w3.org/2000/svg";
const svg = document.querySelector("svg");

const img = document.createElementNS(SVG_NS, "image");
img.decoding = "sync";
img.setAttribute("href", "img/logo.svg");
svg.appendChild(img);
```

Inserting an image after download can make the `decoding` property more relevant:

```js
async function loadImage(url, elem) {
  return new Promise((resolve, reject) => {
    elem.onload = () => resolve(elem);
    elem.onerror = reject;
    elem.src = url;
  });
}

const SVG_NS = "http://www.w3.org/2000/svg";
const svg = document.querySelector("svg");

const img = document.createElementNS(SVG_NS, "image");
await loadImage("img/logo.svg", img);
// Using `sync` can ensure other content is only updated with the image
img.decoding = "sync";
svg.appendChild(img);
const text = document.createElementNS(SVG_NS, "text");
text.textContent = "Image is fully loaded!";
svg.appendChild(text);
```

A better solution, however, is to use the [SVGImageElement.decode()](Web-API-SVGImageElement-decode--5e59c9aa03.md) method to solve this problem. It provides a way to asynchronously decode an image, delaying inserting it into the DOM until it is fully downloaded and decoded, thereby avoiding the empty image problem mentioned above. This is particularly useful if you're dynamically swapping an existing image for a new one, and also prevents unrelated paints outside of this code from being held up while the image is decoding.

Using `img.decoding = "async"` may avoid holding up other content from displaying if the decoding time is long:

```js
const SVG_NS = "http://www.w3.org/2000/svg";
const svg = document.querySelector("svg");

const img = document.createElementNS(SVG_NS, "image");
img.decoding = "async";
img.setAttribute("href", "img/logo.svg");
svg.appendChild(img);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement/decoding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement/decoding)

## See also

- The [SVGImageElement.decode()](Web-API-SVGImageElement-decode--5e59c9aa03.md) method
- The SVG [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) element [decoding](../web-svg/Web-SVG-Reference-Attribute-decoding--2810f5f4c2.md) attribute.
