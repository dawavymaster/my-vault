---
title: MDN — MediaDeviceInfo
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a98ed77cfd0283449486e0e493ff80058ad069e70567f2797f6755b48ad542b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — MediaDeviceInfo

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [MediaDeviceInfo: groupId property](Web-API-MediaDeviceInfo-groupId--a2cd2285a8.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadeviceinfo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadeviceinfo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaDeviceInfo`

## Reference text

*[secure context required]*

The **`MediaDeviceInfo`** interface of the [Media Capture and Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Capture%20and%20Streams%20API) contains information that describes a single media input or output device.

The list of devices obtained by calling [navigator.mediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) is an array of `MediaDeviceInfo` objects, one per media device.

## Instance properties

- [MediaDeviceInfo.deviceId](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId) *[read-only]*
  - : Returns a string that is an identifier for the represented device that is persisted across sessions. It is un-guessable by other applications and unique to the origin of the calling application. It is reset when the user clears cookies (for Private Browsing, a different identifier is used that is not persisted across sessions).
- [MediaDeviceInfo.groupId](Web-API-MediaDeviceInfo-groupId--a2cd2285a8.md) *[read-only]*
  - : Returns a string that is a group identifier. Two devices have the same group identifier if they belong to the same physical device — for example a monitor with both a built-in camera and a microphone.
- [MediaDeviceInfo.kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/kind) *[read-only]*
  - : Returns an enumerated value that is either `"videoinput"`, `"audioinput"` or `"audiooutput"`.
- [MediaDeviceInfo.label](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/label) *[read-only]*
  - : Returns a string describing this device (for example "External USB Webcam").

> [!NOTE]
> For security reasons, the `label` field is always blank unless an active media stream exists _or_ the user has granted persistent permission for media device access. The set of device labels could otherwise be used as part of a [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) mechanism to identify a user.

## Instance methods

- [MediaDeviceInfo.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/toJSON)
  - : Returns a JSON-serializable plain object representing the `MediaDeviceInfo` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Example

Here's an example that uses [enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) to get a list of devices.

```js
if (!navigator.mediaDevices || !navigator.mediaDevices.enumerateDevices) {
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
      console.log(`${err.name}: ${err.message}`);
    });
}
```

This might produce:

```bash
videoinput: id = csO9c0YpAf274OuCPUA53CNE0YHlIr2yXCi+SqfBZZ8=
audioinput: id = RKxXByjnabbADGQNNZqLVLdmXlS0YkETYCIbg+XxnvM=
audioinput: id = r2/xw1xUPIyZunfV1lGrKOma5wTOvCkWfZ368XCndm0=
```

or if one or more media streams are active, or if persistent permissions have been granted:

```bash
videoinput: FaceTime HD Camera (Built-in) id=csO9c0YpAf274OuCPUA53CNE0YHlIr2yXCi+SqfBZZ8=
audioinput: default (Built-in Microphone) id=RKxXByjnabbADGQNNZqLVLdmXlS0YkETYCIbg+XxnvM=
audioinput: Built-in Microphone id=r2/xw1xUPIyZunfV1lGrKOma5wTOvCkWfZ368XCndm0=
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [navigator.mediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md)
- [navigator.mediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
