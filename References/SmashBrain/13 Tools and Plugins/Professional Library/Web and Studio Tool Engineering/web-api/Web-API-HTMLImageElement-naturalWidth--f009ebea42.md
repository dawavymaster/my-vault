---
title: 'MDN — HTMLImageElement: naturalWidth property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalWidth
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cf1525b3bf30fac10679cd04977bff624edeb9df5a203d55e498f29e5dc63d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — HTMLImageElement: naturalWidth property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: naturalHeight property](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md) · [HTMLImageElement: width property](Web-API-HTMLImageElement-width--a9c3446ef3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalWidth) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/naturalwidth/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/naturalwidth/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.naturalWidth`

## Reference text

The read-only **`naturalWidth`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface returns the intrinsic (natural), density-corrected width of the image in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).

This is the width the image is if drawn with nothing constraining its width; if you neither specify a width for the image nor place the image inside a container that limits or expressly specifies the image width, it will be rendered this wide.

> [!NOTE]
> Most of the time the natural width is the actual width of the image sent by the server. Nevertheless, browsers can modify an image before pushing it to the renderer. For example, Chrome [degrades the resolution of images on low-end devices](https://crbug.com/1187043#c7). In such cases, `naturalWidth` will consider the width of the image modified by such browser interventions as the natural width, and returns this value.

## Value

An integer value indicating the intrinsic width of the image, in CSS pixels. This is the width at which the image is naturally drawn when no constraint or specific value is established for the image. This natural width is corrected for the pixel density of the device on which it's being presented, unlike [width](Web-API-HTMLImageElement-width--a9c3446ef3.md).

If the intrinsic width is not available—either because the image does not specify an intrinsic width or because the image data is not available in order to obtain this information, `naturalWidth` returns 0.

## Examples

See [`HTMLImageElement.naturalHeight`](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md) for example code that displays an image in both its natural "density-adjusted" size, and in its rendered size as altered by the page's CSS and other factors.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalWidth)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/naturalWidth)

## See also

- [HTMLImageElement.width](Web-API-HTMLImageElement-width--a9c3446ef3.md)
- [HTMLImageElement.naturalHeight](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md)
