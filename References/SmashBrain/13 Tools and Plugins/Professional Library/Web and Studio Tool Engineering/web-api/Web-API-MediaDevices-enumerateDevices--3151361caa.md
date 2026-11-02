---
title: 'MDN — MediaDevices: enumerateDevices() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcd9e765a53e9c01fd0f161984c61a5f80cefdb00b78291113317873a0b1081d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 354
---

# MDN — MediaDevices: enumerateDevices() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) · [Taking still photos with getUserMedia()](Web-API-Media_Capture_and_Streams_API-Taking_still_photos--cee505b1ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/enumeratedevices/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/enumeratedevices/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaDevices.enumerateDevices`

## Reference text

*[secure context required]*

The **`enumerateDevices()`** method of the [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) interface requests a list of the currently available media input and output devices, such as microphones, cameras, headsets, and so forth.
The returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is resolved with an array of [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) objects describing the devices.

The returned list will omit any devices that are blocked by the document [Permission Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md): [`microphone`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/microphone), [`camera`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/camera), [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) (for output devices), and so on.
Access to particular non-default devices is also gated by the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md), and the list will omit devices for which the user has not granted explicit permission.

## Syntax

```js-nolint
enumerateDevices()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled with an array of [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) objects.
Each object in the array describes one of the available media input and output devices.
The order is significant — the default capture devices will be listed first.

Other than default devices, only devices for which permission has been granted are "available".

If the media device is an input device, an [InputDeviceInfo](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceInfo) object will be returned instead.

If enumeration fails, the promise is rejected.

## Security requirements

Access to the API is subject to the following constraints:

- The method must be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- The document must be fully active and its visibility must be "visible".

## Examples

Here's an example of using `enumerateDevices()`. It outputs a list of the [device IDs](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId), with their labels if available.

```js
if (!navigator.mediaDevices?.enumerateDevices) {
  console.log("enumerateDevices() not supported.");
} else {
  // List cameras and microphones.
  navigator.mediaDevices
    .enumerateDevices()
    .then((devices) => {
      devices.forEach((device) => {
        console.log(`${device.kind}: ${device.label} id = ${device.deviceId}`);
      });
    })
    .catch((err) => {
      console.error(`${err.name}: ${err.message}`);
    });
}
```

This might produce:

```plain
videoinput: id = csO9c0YpAf274OuCPUA53CNE0YHlIr2yXCi+SqfBZZ8=
audioinput: id = RKxXByjnabbADGQNNZqLVLdmXlS0YkETYCIbg+XxnvM=
audioinput: id = r2/xw1xUPIyZunfV1lGrKOma5wTOvCkWfZ368XCndm0=
```

or if one or more [MediaStream](Web-API-MediaStream--61019d13ad.md)s are active or persistent permissions are
granted:

```plain
videoinput: FaceTime HD Camera (Built-in) id=csO9c0YpAf274OuCPUA53CNE0YHlIr2yXCi+SqfBZZ8=
audioinput: default (Built-in Microphone) id=RKxXByjnabbADGQNNZqLVLdmXlS0YkETYCIbg+XxnvM=
audioinput: Built-in Microphone id=r2/xw1xUPIyZunfV1lGrKOma5wTOvCkWfZ368XCndm0=
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices)

## See also

- [MediaDevices.getUserMedia](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md) - the introductory page to the API
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) - the API for the media stream objects
- [Taking webcam photos](Web-API-Media_Capture_and_Streams_API-Taking_still_photos--cee505b1ec.md) - a
  tutorial on using `getUserMedia()` for taking photos rather than video.
