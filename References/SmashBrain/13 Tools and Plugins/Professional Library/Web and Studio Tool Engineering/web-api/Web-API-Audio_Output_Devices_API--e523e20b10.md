---
title: MDN — Audio Output Devices API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b59533b56b121b6133a7b6e0942905f701d42d6c500db54fb907416400b3af4f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 647
upstream_status:
- experimental
---

# MDN — Audio Output Devices API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement: setSinkId() method](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md) · [MediaDevices: devicechange event](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaDevices: selectAudioOutput() method](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audio_output_devices_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audio_output_devices_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.MediaDevices.selectAudioOutput', 'api.HTMLMediaElement.setSinkId', 'api.HTMLMediaElement.sinkId', 'http.headers.Permissions-Policy.speaker-selection']`
- spec-urls: `https://w3c.github.io/mediacapture-output/`

## Reference text

[MDN DefaultAPISidebar — Audio Output Devices API](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API)*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API)

The **Audio Output Devices API** allows web applications to prompt users about what output device should be used for audio playback.

## Concepts and usage

Operating systems commonly allow users to specify that audio should be played from speakers, a Bluetooth headset, or some other audio output device.
This API allows applications to provide this same functionality from within a web page.

Even if allowed by a permission policy, access to a particular audio output device still requires explicit user permission, as the user may be in a location where playing audio through some output devices is not appropriate.

The API provides the [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md) method that allows users to select their desired audio output from those that are allowed by the [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) directive of the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) HTTP header for the document.
The selected device then has user permission, allowing it to be enumerated with [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) and set as the audio output device using [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md).

Audio devices may arbitrarily connect and disconnect.
Applications that wish to react to this kind of change can listen to the [devicechange](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) event and use [enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) to determine if `sinkId` is present in the returned devices.
This might trigger, for example, pausing or unpausing playback.

## Interfaces

### Extensions to other interfaces

The Audio Output Devices API extends the following APIs, adding the listed features:

#### MediaDevices

- [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md)
  - : This method prompts the user to select a specific audio output device, for example a speaker or headset.
    Selecting a device grants user permission to use that device and returns information about the device, including its ID.

#### HTMLMediaElement

- [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md)
  - : This method sets the ID of the audio device to use for output, which will be used if permitted.
- [HTMLMediaElement.sinkId](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId)
  - : This property returns the unique ID of the audio device being used for output, or an empty string if the default user agent device is being used.

## Security requirements

Access to the API is subject to the following constraints:

- All methods and properties may only be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).

- [MediaDevices.selectAudioOutput()](Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md) grants user permission for a selected device to be used as the audio output sink:
  - Access may be gated by the [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
  - [Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required.
    The user has to interact with the page or a UI element for the method to be called.

- [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md) sets a permitted ID as the audio output:
  - Access may be gated by the [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
  - User permission is required to set a non-default device ID.
    - This can come from selection in the prompt launched by `MediaDevices.selectAudioOutput()`
    - User permission to set the output device is also implicitly granted if the user has already granted permission to use a media input device in the same group with [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md).

<!-- The line below is "true" but this is not implemented in any browser -->
<!-- The permission status can be queried using the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) method [`navigator.permissions.query()`](Web-API-Permissions-query--fa5bf04421.md), passing a permission descriptor with the `speaker-selection` permission. -->

## Examples

Here's an example of using `selectAudioOutput()`, within a function that is triggered by a button click, and then setting the selected device as the audio output.

The code first checks if `selectAudioOutput()` is supported, and if it is, uses it to select an output and return a [device ID](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId).
We then play some audio using the default output, and then call `setSinkId()` in order to switch to the selected output device.

```js
document.querySelector("#myButton").addEventListener("click", async () => {
  if (!navigator.mediaDevices.selectAudioOutput) {
    console.log("selectAudioOutput() not supported or not in secure context.");
    return;
  }

  // Display prompt to select device
  const audioDevice = await navigator.mediaDevices.selectAudioOutput();

  // Create an audio element and start playing audio on the default device
  const audio = document.createElement("audio");
  audio.src = "https://example.com/audio.mp3";
  audio.play();

  // Change the sink to the selected audio output device.
  audio.setSinkId(audioDevice.deviceId);
});
```

Note that if you log the output details, they might look something like this:

```js
console.log(
  `${audioDevice.kind}: ${audioDevice.label} id = ${audioDevice.deviceId}`,
);
// audiooutput: Realtek Digital Output (Realtek(R) Audio) id = 0wE6fURSZ20H0N2NbxqgowQJLWbwo+5ablCVVJwRM3k=
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Audio_Output_Devices_API)
