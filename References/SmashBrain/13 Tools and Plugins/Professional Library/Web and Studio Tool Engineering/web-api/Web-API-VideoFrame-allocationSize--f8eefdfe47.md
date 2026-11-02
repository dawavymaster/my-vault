---
title: 'MDN — VideoFrame: allocationSize() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/allocationSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8e0f0e9068e9a8d570c8aa315505e055d6677bed32d97437ff48c17068600f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — VideoFrame: allocationSize() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [VideoFrame: format property](Web-API-VideoFrame-format--f14ef23b4b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/allocationSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/allocationsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/allocationsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.VideoFrame.allocationSize`

## Reference text

*[worker availability: see upstream page]*

The **`allocationSize()`** method of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) interface returns the number of bytes required to hold the video as filtered by options passed into the method.

## Syntax

```js-nolint
allocationSize()
allocationSize(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing the following:
    - `rect` *[optional]*
      - : The rectangle of pixels to copy from the `VideoFrame`. If unspecified the [visibleRect](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/visibleRect) will be used. This is in the format of a dictionary object containing:
        - `x`: The x-coordinate.
        - `y`: The y-coordinate.
        - `width`: The width of the frame.
        - `height`: The height of the frame.
    - `layout` *[optional]*
      - : A list containing the following values for each plane in the `VideoFrame`. Planes may not overlap. If unspecified the planes will be tightly packed:
        - `offset`
          - : An integer representing the offset in bytes where the given plane begins.
        - `stride`
          - : An integer representing the number of bytes, including padding, used by each row of the plane.
    - `format` *[optional]*
      - : A pixel format for the pixel data in the `destination`. Can be set to `"RGBA"`, `"RGBX"`, `"BGRA"`, `"BGRX"`. If unspecified, the [format](Web-API-VideoFrame-format--f14ef23b4b.md) will be used.
    - `colorSpace` *[optional]*
      - : Specifies the color space of the pixel data in the `destination`. Can be set to `"srgb"` for the [sRGB color space](https://en.wikipedia.org/wiki/SRGB) or `"display-p3"` for the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3). Only applicable for RGB pixel formats. If unspecified, `"srgb` will be used.

### Return value

An integer containing the number of bytes needed to hold the frame as specified by `options`.

## Examples

In the following example the `allocationSize` is returned for the rectangle at top left with dimensions of 800 by 600.

```js
const videoRect = {
  x: 0,
  y: 0,
  width: 800,
  height: 600,
};
let size = VideoFrame.allocationSize({ rect: videoRect });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/allocationSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/allocationSize)
