---
title: 'MDN — HTMLVideoElement: videoHeight property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoHeight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1188b12981f07c6155434c9dd949c9bf68b388dc7e2e781a11b59f0b8273098
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — HTMLVideoElement: videoHeight property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement: readyState property](Web-API-HTMLMediaElement-readyState--7d8b248341.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoHeight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/videoheight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/videoheight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLVideoElement.videoHeight`

## Reference text

The [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) interface's read-only **`videoHeight`** property indicates the [intrinsic height](#about_intrinsic_width_and_height) of the video, expressed in CSS pixels.
In simple terms, this is the height of the media in its natural size.

## Value

An integer value specifying the intrinsic height of the video in CSS pixels.
If the element's [readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) is `HTMLMediaElement.HAVE_NOTHING`, then the value of this property is 0, because neither video nor poster frame size information is yet available.

### About intrinsic width and height

A [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) calculates the intrinsic width and height of the element's media by starting with the media's raw pixel width and height, then taking into account factors including:

- The media's [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
- The media's clean aperture (the sub-rectangle centered within the media that matches
  the target aspect ratio).
- The target device's resolution.
- Any other factors required by the media format.

If the element is currently displaying the poster frame rather than rendered video, the poster frame's intrinsic size is considered to be the size of the `<video>` element.

If at any time the intrinsic size of the media changes and the element's [readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) isn't `HAVE_NOTHING`, a [resize](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/resize_event) event will be sent to the `<video>` element.
This can happen when the element switches from displaying the poster frame to displaying video content, or when the displayed video track changes.

## Examples

This example creates a handler for the [resize](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/resize_event) event that resizes the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to match the intrinsic size of its contents.

```js
let v = document.getElementById("myVideo");

v.addEventListener("resize", (ev) => {
  let w = v.videoWidth;
  let h = v.videoHeight;

  if (w && h) {
    v.style.width = w;
    v.style.height = h;
  }
});
```

Note that this only applies the change if both the `videoWidth` and the `videoHeight` are non-zero.
This avoids applying invalid changes when there's no true information available yet for dimensions.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoHeight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoHeight)
