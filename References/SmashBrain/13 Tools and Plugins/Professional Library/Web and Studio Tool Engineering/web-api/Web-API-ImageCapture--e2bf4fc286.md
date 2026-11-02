---
title: MDN — ImageCapture
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3653af5d7e82b29ebf2928e02d95e520a2e3f2dce1d125e5ba094db81265cef9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — ImageCapture

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [ImageCapture: getPhotoCapabilities() method](Web-API-ImageCapture-getPhotoCapabilities--fe73c304fb.md) · [ImageCapture: getPhotoSettings() method](Web-API-ImageCapture-getPhotoSettings--3b090ffa04.md) · [ImageCapture: takePhoto() method](Web-API-ImageCapture-takePhoto--3f5b12fc9b.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagecapture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ImageCapture`

## Reference text

The **`ImageCapture`** interface of the [MediaStream Image Capture API](Web-API-MediaStream_Image_Capture_API--852a51cc48.md) provides methods to enable the capture of images or photos from a camera or other photographic device. It provides an interface for capturing images from a photographic device referenced through a valid [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

## Constructor

- [ImageCapture()](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/ImageCapture)
  - : Creates a new `ImageCapture` object which can be used to capture still frames (photos) from a given [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) which represents a video stream.

## Instance properties

- [ImageCapture.track](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/track) *[read-only]*
  - : Returns a reference to the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) passed to the constructor.

## Instance methods

- [ImageCapture.takePhoto()](Web-API-ImageCapture-takePhoto--3f5b12fc9b.md)
  - : Takes a single exposure using the video capture device sourcing a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [Blob](Web-API-Blob--ebae84163e.md) containing the data.
- [ImageCapture.getPhotoCapabilities()](Web-API-ImageCapture-getPhotoCapabilities--fe73c304fb.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the ranges of available configuration options.
- [ImageCapture.getPhotoSettings()](Web-API-ImageCapture-getPhotoSettings--3b090ffa04.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the current photo configuration settings.
- [ImageCapture.grabFrame()](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture/grabFrame)
  - : Takes a snapshot of the live video in a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md), returning an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap), if successful.

## Example

The following code is taken from [Chrome's Grab Frame - Take Photo Sample](https://googlechrome.github.io/samples/image-capture/grab-frame-take-photo.html). Since `ImageCapture` requires some place to capture an image from, the example below starts with a device's media device (in other words a camera).

This example shows, roughly, a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) extracted from a device's [MediaStream](Web-API-MediaStream--61019d13ad.md). The track is then used to create an `ImageCapture` object so that `takePhoto()` and `grabFrame()` can be called. Finally, it shows how to apply the results of these calls to a canvas object.

```js
let imageCapture;

function onGetUserMediaButtonClick() {
  navigator.mediaDevices
    .getUserMedia({ video: true })
    .then((mediaStream) => {
      document.querySelector("video").srcObject = mediaStream;

      const track = mediaStream.getVideoTracks()[0];
      imageCapture = new ImageCapture(track);
    })
    .catch((error) => console.error(error));
}

function onGrabFrameButtonClick() {
  imageCapture
    .grabFrame()
    .then((imageBitmap) => {
      const canvas = document.querySelector("#grabFrameCanvas");
      drawCanvas(canvas, imageBitmap);
    })
    .catch((error) => console.error(error));
}

function onTakePhotoButtonClick() {
  imageCapture
    .takePhoto()
    .then((blob) => createImageBitmap(blob))
    .then((imageBitmap) => {
      const canvas = document.querySelector("#takePhotoCanvas");
      drawCanvas(canvas, imageBitmap);
    })
    .catch((error) => console.error(error));
}

/* Utils */

function drawCanvas(canvas, img) {
  canvas.width = getComputedStyle(canvas).width.split("px")[0];
  canvas.height = getComputedStyle(canvas).height.split("px")[0];
  let ratio = Math.min(canvas.width / img.width, canvas.height / img.height);
  let x = (canvas.width - img.width * ratio) / 2;
  let y = (canvas.height - img.height * ratio) / 2;
  canvas.getContext("2d").clearRect(0, 0, canvas.width, canvas.height);
  canvas
    .getContext("2d")
    .drawImage(
      img,
      0,
      0,
      img.width,
      img.height,
      x,
      y,
      img.width * ratio,
      img.height * ratio,
    );
}

document.querySelector("video").addEventListener("play", () => {
  document.querySelector("#grabFrameButton").disabled = false;
  document.querySelector("#takePhotoButton").disabled = false;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageCapture)
