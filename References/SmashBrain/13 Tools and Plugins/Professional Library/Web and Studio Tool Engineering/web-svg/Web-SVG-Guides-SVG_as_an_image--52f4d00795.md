---
title: MDN — SVG as an image
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd76976ddae417cd7e979f7e9d2443c4089f4c9f937d8193c88415520d7e83bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — SVG as an image

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using images](../web-api/Web-API-Canvas_API-Tutorial-Using_images--d6f6e31c49.md) · [`background-image` CSS property](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`content` CSS property](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`list-style-image` CSS property](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) · [`:visited` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md) · [`<embed>` HTML embed external content element](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/guides/svg_as_an_image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/guides/svg_as_an_image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-backgrounds/#the-background-image`

## Reference text

SVG can be used as an image format in HTML, CSS, certain SVG elements, and via the Canvas API.
This page lists the features where you can provide SVG as an image source.

## Features supporting SVG

Browsers support SVG images in:

- HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md) elements
- CSS [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- CSS [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md)
- CSS [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md)
- SVG [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md) element
- SVG [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage) element
- Canvas [`drawImage`](../web-api/Web-API-Canvas_API-Tutorial-Using_images--d6f6e31c49.md) function

## Restrictions

For security purposes, some browsers place restrictions on SVG content when it's being used as an image.
Specifically, the following limitations may apply:

- [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) is disabled.
- External resources (e.g., images, stylesheets) cannot be loaded, though they can be used if inlined through [`data:` URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md).
- [:visited](../web-css/Web-CSS-Reference-Selectors--visited--df4170ec5a.md)-link styles aren't rendered.
- Platform-native widget styling (based on OS theme) is disabled.

Note that the above restrictions are specific to image contexts; they don't apply when SVG content is viewed directly, or when it's embedded as a document via the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), or [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) elements.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image)
