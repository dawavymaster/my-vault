---
title: MDN — CSS viewport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Viewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 651bd53c5057fb7780359cd439d3717fb9c8bfc2935c63e976a97ce35eb8c1c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 377
---

# MDN — CSS viewport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md) · [Using the Viewport Segments API](../web-api/Web-API-Viewport_segments_API-Using--b47813bddb.md) · [WebGLRenderingContext: viewport() method](../web-api/Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [CSSOM view](Web-CSS-Guides-CSSOM_view--bb376b7a69.md) · [Viewport concepts](Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Viewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/viewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/viewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-viewport/`

## Reference text

The **CSS viewport** module enables specifying the size, zoom factor, and orientation of the user-agent's initial containing block, or _viewport_.

Content designed for large viewports may exhibit a variety of bugs when viewed in smaller viewports, including unintended wrapping, clipped content, and incorrectly sized [scroll containers](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container). HTML provides a [viewport meta tag](../web-html/Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md), `<meta name="viewport">`, to provide hints about the initial size of the viewport. If the site isn't designed to work well on small viewports and this tag is omitted, some mobile browsers render the site using a fixed initial containing block width, typically `980px`. The content is then scaled down, making the CSS pixel size smaller than an actual pixel. The resulting page fits into the available screen space but is illegible, requiring the user to zoom and pan to view the content.

The [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) initial containing block for continuous media has the dimensions of the viewport. Since the viewport is generally no larger than the display, devices with smaller displays, such as phones or tablets, typically present a smaller viewport than larger devices like desktops or laptops.

## Reference

### Properties

- [zoom](Web-CSS-Reference-Properties-zoom--59ec54421b.md)

### Interfaces

- [Window.Viewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/Viewport)
- [Viewport](../web-api/Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md)
  - [Viewport.segments](https://developer.mozilla.org/en-US/docs/Web/API/Viewport/segments)

### Glossary terms and definitions

- [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md)
- [Actual viewport](Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
- [Initial viewport](Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)

## Guides

- [Viewport concepts](Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
  - : The concept of the viewport — what it is, its impact in terms of CSS, SVG, and mobile devices — and the difference between the visual viewport and the layout viewport.

- [Using environment variables](Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md)
  - : An overview of what environment variables are, browser-defined environment variables, and how to use the `env()` function.

- [Using the Viewport Segments API](../web-api/Web-API-Viewport_segments_API-Using--b47813bddb.md)
  - : Create responsive designs optimized for different viewport segment sizes and arrangements with the API and environment variables.

## Related concepts

- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
  - [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
  - [horizontal-viewport-segments](Web-CSS-Reference-At-rules--media-horizontal-viewport-segments--75d36d9dbf.md) descriptor
  - [vertical-viewport-segments](Web-CSS-Reference-At-rules--media-vertical-viewport-segments--b91bdc521f.md) descriptor

- [CSS environment variables](Web-CSS-Guides-Environment_variables--552a595ac8.md)
  - [env()](Web-CSS-Reference-Values-env--659414c4d2.md)
  - [`<environment-variable-name>`](Web-CSS-Guides-Environment_variables-Using--52f8f4d8c7.md)

- [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Viewport)

## See also

- [CSSOM view](Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
