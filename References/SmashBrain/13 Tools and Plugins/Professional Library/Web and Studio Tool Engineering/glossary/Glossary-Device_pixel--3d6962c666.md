---
title: MDN — Device pixel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Device_pixel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57705197e1eaa4a5b63f3eaf440fc07fbaf02bb102a20c0360f742c27e7329eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — Device pixel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: devicePixelRatio property](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md) · [`image-resolution` CSS property](../web-css/Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) · [`<resolution>` CSS type](../web-css/Web-CSS-Reference-Values-resolution--7a1bd99706.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Device_pixel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/device_pixel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/device_pixel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **device pixel** is the smallest physical display unit capable of displaying a full color independent of its neighbor. It is the smallest physical unit of a display (such as a monitor or mobile phone screen), also known as a _hardware pixel_ or _physical pixel_. Each device pixel is an individual dot that composes the output of the display. Device pixels are fixed and do not scale based on the viewport or CSS.

A device pixel is density-dependent, varying based on the display resolution. The _device-pixel-ratio_ is the ratio of the resolution in physical device pixels to the resolution in CSS pixels for the display. It usually differs from a [CSS pixel](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel), which is an absolute length defined as being exactly 1/96th of 1 CSS inch. Devices considered Hi-DPI have more than one device pixel per CSS pixel in the same physical area, while low-DPI devices have less than a 1-to-1 ratio.

## See also

- CSS [&lt;resolution&gt;](../web-css/Web-CSS-Reference-Values-resolution--7a1bd99706.md) data type
- CSS [resolution](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/resolution) @media feature
- CSS [image-resolution](../web-css/Web-CSS-Reference-Properties-image-resolution--54d6d2ccd5.md) property
- [Window.devicePixelRatio](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md) API
