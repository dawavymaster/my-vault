---
title: MDN — CSS images
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69bf085e412d1c08ce504485145c2d6e4c46d6ffd15d9cc6a76733306cd9ce7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — CSS images

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [Implementing image sprites in CSS](Web-CSS-Guides-Images-Implementing_image_sprites--838a1ef736.md) · [Styling replaced elements](Web-CSS-Guides-Images-Replaced_element_properties--abce622bbd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/images/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/images/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-images/', 'https://drafts.csswg.org/css-images-4/', 'https://drafts.csswg.org/css-images-5/']`

## Reference text

The **CSS images** module defines the types of images that can be used (the [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) type, containing URLs, gradients and other types of images), how to resize them and how they, and other replaced content, interact with the different layout models.

## Reference

### Properties

- [image-orientation](Web-CSS-Reference-Properties-image-orientation--d1074aa62d.md)
- [image-rendering](Web-CSS-Reference-Properties-image-rendering--8d1481c0b7.md)
- [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
- [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md)
- [object-view-box](Web-CSS-Reference-Properties-object-view-box--3f1b68a842.md)

The CSS images module also defines the [image-resolution](Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) property. Currently, no browsers support this feature.

### Functions

- [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md)
- [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md)
- [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
- [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md)
- [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
- [element()](Web-CSS-Reference-Values-element--e256d932b9.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)

The CSS images module also defines the [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md) function. Currently, no browsers support this feature.

### Data types

- [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)

## Guides

- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
  - : Presents a specific type of CSS images, _gradients_, and how to create and use these.

- [Implementing image sprites in CSS](Web-CSS-Guides-Images-Implementing_image_sprites--838a1ef736.md)
  - : Describes the common technique grouping several images in one single document to save download requests and speed up the availability of a page.

- [Styling replaced elements](Web-CSS-Guides-Images-Replaced_element_properties--abce622bbd.md)
  - : Introduces the properties that only apply to _replaced elements_.

- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
  - : Learn about the `aspect-ratio` property, discuss aspect ratios for replaced and non-replaced elements, and examine some common aspect ratio use cases.

- [Using the CSS `object-view-box` property](Web-CSS-Guides-Images-Using_object-view-box--8d7f2a791c.md)
  - : Learn the CSS `object-view-box` property, including how to zoom in, zoom out, and pan across images.

## Related concepts

- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)
- [url()](Web-CSS-Reference-Values-url_function--0d0626b266.md)
- [`<basic-shape-rect>`](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images)

## See also

- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- [CSS compositing and blending](Web-CSS-Guides-Compositing_and_blending--2215d667ae.md) module
- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
