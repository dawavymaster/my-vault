---
title: 'MDN — HTMLLinkElement: imageSrcset property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSrcset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d267c3c64fff32c9cb940f7b67ef83a042b2fd213bda824aa0f1b834be67457
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — HTMLLinkElement: imageSrcset property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement: srcset property](Web-API-HTMLImageElement-srcset--4ed8d6beac.md) · [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) · [HTMLLinkElement: imageSizes property](Web-API-HTMLLinkElement-imageSizes--86c7b82e39.md) · [Using responsive images in HTML](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md) · [`rel="preload"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSrcset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/imagesrcset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/imagesrcset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLLinkElement.imageSrcset`

## Reference text

The **`imageSrcset`** property of the [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) interface is a string which identifies one or more comma-separated **image candidate strings**. This property reflects the value of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element's [`imagesrcset`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute. This property can retrieve or set the `imagesrcset` attribute value.

Each image candidate string contains an image URL and an optional width and/or pixel density descriptor indicating the conditions under which that candidate image should be used.

```plain
"images/team-photo.jpg, images/team-photo-retina.jpg 2x, images/team-photo-large.jpg 1400w"
```

For HTML [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) elements with [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) and [`as="image"`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) set, the `imagesrcset` attribute has similar syntax and semantics as the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's [`srcset`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute, which indicates to preload the appropriate resource used by an `<img>` element with corresponding values for its `srcset` and `sizes` attributes.

If the `imageSrcset` property includes width descriptors, the [imageSizes](Web-API-HTMLLinkElement-imageSizes--86c7b82e39.md) property must be non-null, or the `imageSrcset` value will be ignored.

## Value

A string composed of a comma-separated list of one or more image candidate strings, or the empty string `""` if unspecified.

## Examples

Given the following `<link>` element:

```html
<link
  rel="preload"
  as="image"
  imagesizes="50vw"
  imagesrcset="bg-narrow.png, bg-wide.png 800w" />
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

…we can access the `imagesrcset` attribute value, and update it, using the `imageSrcset` property:

```js
const link = document.querySelector("link");
log(`Original: ${link.imageSrcset}`);

// add an image candidate string
link.imageSrcset += ", bg-huge.png 1200w";
log(`Updated: ${link.imageSrcset}`);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSrcset)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSrcset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/imageSrcset)

## See also

- [HTMLLinkElement.imageSizes](Web-API-HTMLLinkElement-imageSizes--86c7b82e39.md)
- [HTMLImageElement.srcset](Web-API-HTMLImageElement-srcset--4ed8d6beac.md)
- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md)
- [Responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
