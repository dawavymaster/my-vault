---
title: 'MDN — FontFace: display property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FontFace/display
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df1f678dd99de6c4e37a63178deacd506ca4026bb700f0924cbef67631a95435
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — FontFace: display property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FontFace](Web-API-FontFace--fe6f71f7fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/display) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/display/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/fontface/display/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.FontFace.display`

## Reference text

*[worker availability: see upstream page]*

The **`display`** property of the [FontFace](Web-API-FontFace--fe6f71f7fa.md) interface determines how a font face is displayed based on whether and when it is downloaded and ready to use.
This property is equivalent to the CSS `font-display` descriptor.

When this property is used, font loading has a timeline with three periods.
The lengths of the first two periods depend on the value of the property and the user agent.
(See below.)

- block period
  - : The browser invisibly prepares a fallback font. If the font face loads during this time, it's used to display the text and display is complete.
- swap period
  - : If the font face is still not loaded, the fallback font will be shown.
    When the font face loads, the fallback will be swapped for the downloaded font.
- failure period
  - : If the font face still is not loaded, the fallback font will be shown and no swap will occur.

## Value

A string with one of the following values.

- `auto`
  - : Use the font display strategy provided by the user agent.
- `block`
  - : Gives the font face a short block period and an infinite swap period.
    The spec recommends 3 seconds for the block period, though this may vary from browser to browser.
- `fallback`
  - : Gives the font face a short block period and a short swap period.
    The spec recommends 100 ms or less for the block period and 3 seconds for the swap period, though these values may vary from browser to browser.
- `optional`
  - : Gives the font face a short block period and no swap period.
    The spec recommends 100 ms or less, though this may vary from browser to browser.
- `swap`
  - : Gives the font face a 0 second block period and an infinite swap period.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/display)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FontFace/display)
