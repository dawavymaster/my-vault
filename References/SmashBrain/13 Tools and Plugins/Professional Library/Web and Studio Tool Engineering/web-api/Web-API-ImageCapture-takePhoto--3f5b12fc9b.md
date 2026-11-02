---
title: 'MDN — ImageCapture: takePhoto() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/takePhoto
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 596ebe5a77c5bff3960f5b6036f77ab2a48ddbe994895f58e66beecefc1dc2ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — ImageCapture: takePhoto() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/takePhoto) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/takephoto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/takephoto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ImageCapture.takePhoto`

## Reference text

The **`takePhoto()`** method of the
[ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) interface takes a single exposure using the video capture
device sourcing a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
that resolves with a [Blob](Web-API-Blob--ebae84163e.md) containing the data.

## Syntax

```js-nolint
takePhoto()
takePhoto(photoSettings)
```

### Parameters

- `photoSettings` *[optional]*
  - : An object that sets options for the photo to be taken. The available options are:
    - `fillLightMode`
      - : The flash setting of the capture device, one of
        `"auto"`, `"off"`, or `"flash"`.
    - `imageHeight`
      - : The desired image height as an integer. The user agent
        selects the closest height value to this setting if it only supports discrete
        heights.
    - `imageWidth`
      - : The desired image width as an integer. The user agent
        selects the closest width value to this setting if it only supports discrete
        widths.
    - `redEyeReduction`
      - : A boolean indicating whether the red-eye reduction
        should be used if it is available.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [Blob](Web-API-Blob--ebae84163e.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `readyState` property of the `MediaStreamTrack` passing in the constructor is not `live`.
- `UnknownError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the operation can't complete for any reason.

## Examples

This example is extracted from this [Simple Image Capture demo](https://simpl.info/imagecapture/). It shows how to use the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by
`takePhoto()` to copy the returned [Blob](Web-API-Blob--ebae84163e.md) to an
[img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element. For simplicity it does not show how to instantiate the
[ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) object.

```js
let takePhotoButton = document.querySelector("button#takePhoto");
let canvas = document.querySelector("canvas");

takePhotoButton.onclick = takePhoto;

function takePhoto() {
  imageCapture
    .takePhoto()
    .then((blob) => {
      console.log("Took photo:", blob);
      img.classList.remove("hidden");
      img.src = URL.createObjectURL(blob);
    })
    .catch((error) => {
      console.error("takePhoto() error: ", error);
    });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/takePhoto)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/takePhoto)
