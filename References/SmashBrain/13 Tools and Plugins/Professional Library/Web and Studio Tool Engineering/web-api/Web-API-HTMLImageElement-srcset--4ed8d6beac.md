---
title: 'MDN — HTMLImageElement: srcset property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/srcset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e759b5cf25cc02515faca87051591d5461d4217d8b40f26207f1ba7264e2c0dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — HTMLImageElement: srcset property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML images](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: currentSrc property](Web-API-HTMLImageElement-currentSrc--b98a808c45.md) · [HTMLImageElement: sizes property](Web-API-HTMLImageElement-sizes--ce4723257e.md) · [Using responsive images in HTML](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/srcset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/srcset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/srcset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.srcset`

## Reference text

The **`srcset`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface identifies one or more _image candidate strings_, separated using commas (`,`), each specifying image resources to use under given circumstances. Each image candidate string contains an image URL and an optional width or pixel density descriptor that indicates the conditions under which that candidate should be used instead of the image specified by the [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src) property. It reflects the `<img>` element's [`srcset`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) content attribute.

The `srcset` property, along with the [sizes](Web-API-HTMLImageElement-sizes--ce4723257e.md) property, are a crucial component in designing responsive websites, as they can be used together to make pages that use appropriate images for the rendering situation.

## Value

A string. For more information about the syntax of the `srcset` attribute, see the HTML [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) reference.

## Examples

### Setting the srcset attribute

```js
const img = new Image();
img.srcset =
  "/en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-400px.png 2x, /en-US/docs/Web/HTML/Reference/Elements/img/clock-demo-200px.png";
img.alt = "An example picture";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/srcset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/srcset)

## See also

- [HTML images](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_images--e7bc42efc0.md)
- [Responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
- [Image file type and format guide](../web-media/Web-Media-Guides-Formats-Image_types--b2b2d8995a.md)
- [HTMLImageElement.currentSrc](Web-API-HTMLImageElement-currentSrc--b98a808c45.md)
- [HTMLImageElement.sizes](Web-API-HTMLImageElement-sizes--ce4723257e.md)
- [HTMLImageElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src)
