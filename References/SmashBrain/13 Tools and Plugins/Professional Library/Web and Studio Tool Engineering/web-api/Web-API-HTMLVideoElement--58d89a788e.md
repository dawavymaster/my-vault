---
title: MDN — HTMLVideoElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 866ed2b2015a0db8f90250a3d50585899de94125a01764a7c17361c82076039e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 506
---

# MDN — HTMLVideoElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLVideoElement: requestPictureInPicture() method](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) · [HTMLVideoElement: requestVideoFrameCallback() method](Web-API-HTMLVideoElement-requestVideoFrameCallback--9461b9f1e8.md) · [HTMLVideoElement: videoHeight property](Web-API-HTMLVideoElement-videoHeight--d94dd29e19.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlvideoelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLVideoElement`

## Reference text

Implemented by the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the **`HTMLVideoElement`** interface provides special properties and methods for manipulating video objects. It also inherits properties and methods of [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) and [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

The list of [supported media formats](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) varies from one browser to the other. You should either provide your video in a single format that all the relevant browsers supports, or provide multiple video sources in enough different formats that all the browsers you need to support are covered.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement)

## Instance properties

_Inherits properties from its parent interface, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
  - : Indicates if the user agent should suggest the picture-in-picture to users, or not.
- [HTMLVideoElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/height)
  - : A string that reflects the [`height`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which specifies the height of the display area, in CSS pixels.
- [HTMLVideoElement.poster](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/poster)
  - : A string that reflects the [`poster`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which specifies an image to show while no video data is available.
- [HTMLVideoElement.videoHeight](Web-API-HTMLVideoElement-videoHeight--d94dd29e19.md) *[read-only]*
  - : Returns an unsigned integer value indicating the intrinsic height of the resource in CSS pixels, or 0 if no media is available yet.
- [HTMLVideoElement.videoWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoWidth) *[read-only]*
  - : Returns an unsigned integer value indicating the intrinsic width of the resource in CSS pixels, or 0 if no media is available yet.
- [HTMLVideoElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/width)
  - : A string that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which specifies the width of the display area, in CSS pixels.

### Firefox-specific properties

- [HTMLVideoElement.mozParsedFrames](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozParsedFrames) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns an `unsigned long` with the count of video frames that have been parsed from the media resource.
- [HTMLVideoElement.mozDecodedFrames](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozDecodedFrames) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns an `unsigned long` with the count of parsed video frames that have been decoded into images.
- [HTMLVideoElement.mozPresentedFrames](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozPresentedFrames) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns an `unsigned long` with the count of decoded frames that have been presented to the rendering pipeline for painting.
- [HTMLVideoElement.mozPaintedFrames](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozPaintedFrames) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns an `unsigned long` with the count of presented frames which were painted on the screen.
- [HTMLVideoElement.mozFrameDelay](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozFrameDelay) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns a `double` with the time which the last painted video frame was late by, in seconds.
- [HTMLVideoElement.mozHasAudio](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/mozHasAudio) [Upstream template: Non-standard_Inline] *[read-only]* *[deprecated]*
  - : Returns a boolean indicating if there is some audio associated with the video.

## Instance methods

_Inherits methods from its parent interface, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLVideoElement.cancelVideoFrameCallback()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/cancelVideoFrameCallback)
  - : Cancels a previously-registered video frame callback (see [requestVideoFrameCallback()](Web-API-HTMLVideoElement-requestVideoFrameCallback--9461b9f1e8.md)).
- [HTMLVideoElement.getVideoPlaybackQuality()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/getVideoPlaybackQuality)
  - : Returns a [VideoPlaybackQuality](Web-API-VideoPlaybackQuality--03ef783027.md) object that contains the current playback metrics. This information includes things like the number of dropped or corrupted frames, as well as the total number of frames.
- [HTMLVideoElement.requestPictureInPicture()](Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
  - : Requests that the user agent enters the video into picture-in-picture mode.
- [HTMLVideoElement.requestVideoFrameCallback()](Web-API-HTMLVideoElement-requestVideoFrameCallback--9461b9f1e8.md)
  - : Registers a callback function that runs when a new video frame is sent to the compositor. This enables developers to perform efficient operations on each video frame.

## Events

_Inherits events from its parent interface, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [enterpictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/enterpictureinpicture_event)
  - : Fired when the `HTMLVideoElement` enters picture-in-picture mode successfully.
- [leavepictureinpicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/leavepictureinpicture_event)
  - : Fired when the `HTMLVideoElement` leaves picture-in-picture mode successfully.
- [resize](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/resize_event)
  - : Fires when one or both of the [videoWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/videoWidth) and [videoHeight](Web-API-HTMLVideoElement-videoHeight--d94dd29e19.md) properties have just been updated.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement)

## See also

- HTML element implementing this interface: [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md).
- [Supported media formats](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
