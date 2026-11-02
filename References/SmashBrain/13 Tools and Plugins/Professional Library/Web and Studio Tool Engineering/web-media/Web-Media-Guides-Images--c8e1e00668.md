---
title: MDN — Using images in HTML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Images
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 284e754bf98893bbc03001f6e3d2490a21f31130ce4e3953f94b0862365b2eec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
---

# MDN — Using images in HTML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Multimedia: Images](../learn_web_development/Learn_web_development-Extensions-Performance-Multimedia--39138e06e3.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [`background-image` CSS property](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`object-fit` CSS property](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`object-position` CSS property](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Images) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/images/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/guides/images/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The [HTML](../glossary/Glossary-HTML--e5274ed210.md) [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element lets you embed images into an HTML document, while the [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) element enables [responsive images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md). In this guide you'll find links to resources that deal with adding images to websites.
These articles provide guidance on selecting and configuring image types.

- [Image file type and format guide](Web-Media-Guides-Formats-Image_types--b2b2d8995a.md)
  - : A guide to the various image file types commonly supported by web browsers including details about their individual use cases, capabilities, and compatibility factors. Additionally, this article provides guidance for selecting the best image file type for a given situation.
- [Including `width` and `height` attributes helps avoid jank](../learn_web_development/Learn_web_development-Extensions-Performance-Multimedia--39138e06e3.md)
  - : This changes how browsers load images so their [aspect ratios](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) are calculated by the browser early on and can later be used to reserve the display size of an image before it's loaded.

## References

These articles cover some of the HTML elements and CSS properties that are used to control how images are displayed on the web.

### HTML

- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
  - : The **HTML `<img>` element** is used to embed an image in a webpage. It supports a wide range of attributes that control how the image behaves and allows you to add important information like [`alt`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) text for people who don't see the image.
- [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md)
  - : The **HTML `<picture>` element** contains zero or more [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements and one [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element which provides versions of an image for different display/device scenarios. The browser considers each child `<source>` element and chooses the best match among them.

### CSS

- [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
  - : The **`object-fit`** [CSS](../web-css/Web-CSS--2f6ea8623d.md) property sets how the content of a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements), such as an [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) or [`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), should be resized to fit its container.
- [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md)
  - : The **`object-position`** [CSS](../web-css/Web-CSS--2f6ea8623d.md) property specifies the alignment of content in a selected [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements) within the element's box. Areas of the box which aren't covered by the replaced element's object will show the element's background.
- [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
  - : The **`background-image`** [CSS](../web-css/Web-CSS--2f6ea8623d.md) property sets one or more background images for an element.

## See also

- [Responsive Images](../web-html/Web-HTML-Guides-Responsive_images--7a568dc8f4.md)
  - : In this article, we'll learn about the concept of responsive images — images that work well on devices with widely differing screen sizes, resolutions, and other such features — and look at what tools HTML provides to help implement them.
