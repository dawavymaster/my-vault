---
title: 'MDN — HTMLMediaElement: setSinkId() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eea380c9ddc523b0166ba838117591690dc85fae10fc4f1732973a863d6e3b5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 262
---

# MDN — HTMLMediaElement: setSinkId() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Audio Output Devices API](Web-API-Audio_Output_Devices_API--e523e20b10.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: selectAudioOutput() method](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/setsinkid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/setsinkid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.setSinkId`

## Reference text

*[secure context required]*

The **`setSinkId()`** method of the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface sets the ID of the audio device to use for output and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

This only works when the application is permitted to use the specified device.
For more information see the [security requirements](#security_requirements) below.

## Syntax

```js-nolint
setSinkId(sinkId)
```

### Parameters

- `sinkId`
  - : The [MediaDeviceInfo.deviceId](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId) of the audio output device.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if a [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) is used to block use of audio outputs.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the `deviceId` does not match any audio output device.
- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if switching the audio output device to the new audio device failed.

## Security requirements

Access to the API is subject to the following constraints:

- The method must be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- Access may be gated by the [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- User permission is required to access a non-default device.
  The user grants permission by selecting the device associated with the ID in the prompt displayed by [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md).

## Examples

This example shows how to select an audio output device from the array returned by [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md), and set it as the sink for audio.
Note that the result of `enumerateDevices()` only includes devices for which user permission is not required or has already been granted.

```js
const devices = await navigator.mediaDevices.enumerateDevices();
const audioDevice = devices.find((device) => device.kind === "audiooutput");
const audio = document.createElement("audio");
await audio.setSinkId(audioDevice.deviceId);
console.log(`Audio is being output on ${audio.sinkId}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setSinkId)

## See also

- [Audio Output Devices API](Web-API-Audio_Output_Devices_API--e523e20b10.md)
- [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md)
- [HTMLMediaElement.sinkId](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId)
