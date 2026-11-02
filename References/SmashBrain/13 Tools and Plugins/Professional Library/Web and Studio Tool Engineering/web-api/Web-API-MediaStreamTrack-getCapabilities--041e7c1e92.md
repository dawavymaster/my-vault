---
title: 'MDN — MediaStreamTrack: getCapabilities() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getCapabilities
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e45210e288f56cb0230457c577c14e71879936115cefdef0099ecc62a7b2d1b5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 711
---

# MDN — MediaStreamTrack: getCapabilities() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [InputDeviceInfo: getCapabilities() method](Web-API-InputDeviceInfo-getCapabilities--26f343f5e2.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [MediaTrackConstraints: facingMode property](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md) · [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getCapabilities) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/getcapabilities/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/getcapabilities/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaStreamTrack.getCapabilities`

## Reference text

The **`getCapabilities()`** method of
the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface returns an object detailing the accepted values or value range for each constrainable property of the associated `MediaStreamTrack`, based upon the platform and [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).

Once you know what the browser's capabilities are, your script can use
[applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) to ask for the
track to be configured to match ideal or acceptable settings. See [Capabilities, constraints, and settings](Web-API-Media_Capture_and_Streams_API-Constraints--6ece2e7c33.md) for details of how to work with constrainable properties.

## Syntax

```js-nolint
getCapabilities()
```

### Parameters

None.

### Return value

A `MediaTrackCapabilities` object which specifies the accepted value or range of values supported for each of the user agent's constrainable properties. Note that not every property appears on every track, the available members depend on whether the track is audio or video. This can contain the following members:

For both audio and video tracks:

- `deviceId`
  - : A string that identifies the capture device.
- `groupId`
  - : A string that groups related devices.

> [!NOTE]
> For historical reasons, these two properties are strings instead of an array of strings like all other capabilities.

For audio tracks only:

- `autoGainControl`
  - : An array of booleans. If the source cannot do auto gain control, a single `false` is reported. If auto gain control cannot be turned off, a single `true` is reported. If the script can control the feature, the source reports both `true` and `false`.
- `channelCount`
  - : A range object, containing a `min` and a `max` property (both containing a non-negative integer), describing the supported number of channels.
- `echoCancellation`
  - : An array of booleans or strings indicating if echo cancellation is supported. If the source cannot do echo cancellation, a single `false` is reported. If the source can do echo cancellation, then the array starts with `true`. If the script can control the feature, then the array starts with `true, false`. Additionally, if the source allows controlling which audio sources will be canceled, the array also includes the values `"all"` and/or `"remote-only"`.
- `latency`
  - : A range object, containing a `min` and a `max` property (both containing a number), describing the expected amount of latency in seconds from when the sound starts to when data becomes available.
- `noiseSuppression`
  - : An array of booleans indicating whether noise suppression is available. If the source cannot do noise suppression, a single `false` is reported. If noise suppression cannot be turned off, a single `true` is reported. If the script can control the feature, the source reports both `true` and `false`.
- `sampleRate`
  - : A range object, containing a `min` and a `max` property (both containing a non-negative integer), describing the supported audio sample rate range.
- `sampleSize`
  - : A range object, containing a `min` and a `max` property (both containing a non-negative integer), describing the supported linear sample size range in bits.

For video tracks only:

- `aspectRatio`
  - : A range object, containing a `min` and a `max` property (both containing a number), describing the supported video aspect ratio range (width divided by height).
- `facingMode`
  - : An array of strings indicating the camera orientation. See [MediaTrackConstraints.facingMode](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md) for supported values. On some devices, more than one facing mode may be reported; for example, in a high-end telepresence solution with several cameras facing the user, a camera to the left of the user can report both `"left"` and `"user"`.
- `frameRate`
  - : A range object, containing a `min` and a `max` property (both containing a number), describing the supported frames per second range.
- `height`
  - : A range object, containing a `min` and a `max` property (both containing a non-negative integer), describing the supported height range in pixels.
- `width`
  - : A range object, containing a `min` and a `max` property (both containing a non-negative integer), describing the supported width range in pixels.
- `resizeMode`
  - : An array of strings that indicates how the user agent may derive the desired resolution from the camera resolution. See [MediaTrackConstraints.resizeMode](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/resizeMode) for supported values. The value `"none"` is always included.

For more information about what each property means, see [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md).

## Examples

The following snippet will result in the user being asked for permission to access their local camera and microphone. Once permission is granted, `MediaTrackCapabilities` objects will be logged to the console that detail the capabilities of each [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md):

```js
navigator.mediaDevices
  .getUserMedia({ video: true, audio: true })
  .then((stream) => {
    const tracks = stream.getTracks();
    tracks.map((t) => console.log(t.getCapabilities()));
  });
```

An example capabilities object looks like this:

```json
{
  "autoGainControl": [true, false],
  "channelCount": {
    "max": 1,
    "min": 1
  },
  "deviceId": "jjxEMqxIhGdryqbTjDrXPWrkjy55Vte70kWpMe3Lge8=",
  "echoCancellation": [true, false],
  "groupId": "o2tZiEj4MwOdG/LW3HwkjpLm1D8URat4C5kt742xrVQ=",
  "noiseSuppression": [true, false]
}
```

The exact contents of the object will depend on the browser and media hardware.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getCapabilities)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/getCapabilities)

## See also

- [InputDeviceInfo.getCapabilities()](Web-API-InputDeviceInfo-getCapabilities--26f343f5e2.md), which also return a `MediaTrackCapabilities` object.
