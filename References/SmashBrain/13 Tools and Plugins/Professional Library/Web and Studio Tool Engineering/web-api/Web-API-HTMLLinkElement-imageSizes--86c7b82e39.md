---
title: 'MDN — HTMLLinkElement: imageSizes property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSizes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9811b16c1c58c2d70bf93395751269f9c9468260cdba2d581c4dfaa493a2321b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — HTMLLinkElement: imageSizes property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement: sizes property](Web-API-HTMLImageElement-sizes--ce4723257e.md) · [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) · [HTMLLinkElement: imageSrcset property](Web-API-HTMLLinkElement-imageSrcset--b31a179d46.md) · [CSS media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) · [`<length>` CSS type](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSizes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/imagesizes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/imagesizes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLLinkElement.imageSizes`

## Reference text

The **`imageSizes`** property of the [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) interface indicates the size and conditions for the preloaded images defined by the [imageSrcset](Web-API-HTMLLinkElement-imageSrcset--b31a179d46.md) property. It reflects the value of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element's [`imagesizes`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute. This property can retrieve or set the `imagesizes` attribute value.

The `<link>` element's `imagesizes` attribute is the same as the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's `sizes` attribute: a comma-separated **source size** list. Each source size includes a [media condition](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md), the size of the image as a [length](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md), or the keyword `auto`, which must come first. For more information about the syntax of the `sizes` attribute, see [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md).

The `imagesrcset` and `imagesizes` attributes are only relevant on `<link>` elements that have both a `rel` attribute set to `preload` and the `as` attribute set to `image`.

## Value

A string composed of comma-separated source sizes, or the empty string `""` if unspecified.

## Examples

Given the following `<link>` element:

```html
<link
  rel="preload"
  as="image"
  imagesrcset="narrow.png, medium.png 600w, wide.png 1200w"
  imagesizes="(width < 400px) 200px, (400px <= width < 600px) 75vw, 50vw" />
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  padding: 0 0.25rem;
  font-size: 1.2em;
  line-height: 1.4;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

…we can retrieve and update the `imagesizes` attribute value with the `imageSizes` property:

```js
const link = document.querySelector("link");
log(`Original: ${link.imageSizes}`);

// Change the value
link.imageSizes = "50vw";
log(`Updated: ${link.imageSizes}`);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSizes)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSizes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSizes)

## See also

- [HTMLLinkElement.imageSrcset](Web-API-HTMLLinkElement-imageSrcset--b31a179d46.md)
- [HTMLImageElement.sizes](Web-API-HTMLImageElement-sizes--ce4723257e.md)
- [Media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md)
- [Using the `srcset` and `sizes` attributes](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
