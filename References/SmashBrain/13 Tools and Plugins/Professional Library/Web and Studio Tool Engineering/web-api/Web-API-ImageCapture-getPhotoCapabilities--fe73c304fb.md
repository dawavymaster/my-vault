---
title: 'MDN — ImageCapture: getPhotoCapabilities() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/getPhotoCapabilities
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7708a8a60099741a797d68e07abaec3a21b84197f6ced078206a5b6269cdb9b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — ImageCapture: getPhotoCapabilities() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/getPhotoCapabilities) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/getphotocapabilities/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/getphotocapabilities/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ImageCapture.getPhotoCapabilities`

## Reference text

The **`getPhotoCapabilities()`**
method of the [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
that resolves with an object containing the ranges of
available configuration options.

## Syntax

```js-nolint
getPhotoCapabilities()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the following properties:

- `redEyeReduction`
  - : Returns one of `"never"`, `"always"`, or `"controllable"`. The `"controllable"` value means the device's red-eye reduction is controllable by the user.
- `imageHeight`
  - : Returns an object indicating the image height range supported by the user agent.
- `imageWidth`
  - : Returns an object indicating the image width range supported by the user agent.
- `fillLightMode`
  - : Returns an array of available fill light options. Options include `auto`, `off`, or `flash`.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `readyState` property of the `MediaStreamTrack` passing in the constructor is not `live`.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the operation can't complete for any reason.

## Examples

The following example, extracted from [Chrome's Image Capture / Photo Resolution Sample](https://googlechrome.github.io/samples/image-capture/photo-resolution.html), uses the results from
`getPhotoCapabilities()` to modify the size of an input range. This example
also shows how the [ImageCapture](Web-API-ImageCapture--e2bf4fc286.md) object is created using a
[MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) retrieved from a device's [MediaStream](Web-API-MediaStream--61019d13ad.md).

```js
const input = document.querySelector('input[type="range"]');

let imageCapture;

navigator.mediaDevices
  .getUserMedia({ video: true })
  .then((mediaStream) => {
    document.querySelector("video").srcObject = mediaStream;

    const track = mediaStream.getVideoTracks()[0];
    imageCapture = new ImageCapture(track);

    return imageCapture.getPhotoCapabilities();
  })
  .then((photoCapabilities) => {
    const settings = imageCapture.track.getSettings();

    input.min = photoCapabilities.imageWidth.min;
    input.max = photoCapabilities.imageWidth.max;
    input.step = photoCapabilities.imageWidth.step;

    return imageCapture.getPhotoSettings();
  })
  .then((photoSettings) => {
    input.value = photoSettings.imageWidth;
  })
  .catch((error) => console.error("Argh!", error.name || error));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/getPhotoCapabilities)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/getPhotoCapabilities)
