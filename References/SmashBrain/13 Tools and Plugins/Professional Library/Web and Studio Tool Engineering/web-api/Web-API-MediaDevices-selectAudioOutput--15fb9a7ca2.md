---
title: 'MDN — MediaDevices: selectAudioOutput() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/selectAudioOutput
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 041036d9c958ed12e1dc1cb85185125f6799bb11054ab2040bdf114cec1595dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 529
upstream_status:
- experimental
---

# MDN — MediaDevices: selectAudioOutput() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLMediaElement: setSinkId() method](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md) · [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/selectAudioOutput) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/selectaudiooutput/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/selectaudiooutput/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaDevices.selectAudioOutput`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/selectAudioOutput)

The **`selectAudioOutput()`** method of the [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) interface prompts the user to select an audio output device, such as a speaker or headset. If the user selects a device, the method grants user permission to use the selected device as an audio output sink.

Following selection, if the device is available it can be enumerated using [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) and set as the audio output sink using [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md).

On success, the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is resolved with a [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) describing the selected device.

## Syntax

```js-nolint
selectAudioOutput()
selectAudioOutput(options)
```

### Parameters

- `options` *[optional]*
  - : An object that configures what device(s) may be offered in the user prompt.
    - `deviceId` *[optional]*
      - : A string representing the ID of a single previously exposed/permitted device.
        If not set, a prompt with all available audio output devices will be displayed.

        The option is intended for applications that want to store a device id so that the same device can be used by default in future sessions.
        Note that the method may return a new ID for the same device, and that persisted ids _must be passed_ through `selectAudioOutput()` successfully before they will work with [setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md).

        > [!NOTE]
        > A user agent may choose to skip prompting the user if a specified non-null id was previously exposed to the user by `selectAudioOutput()` in an earlier session.
        > In this case the user agent may simply resolve with this device id, or a new id for the same device if it has changed.
        > If permission for the specified device was previously granted but has since been revoked, the user-agent might display all allowed devices, highlighting the one with the specified ID.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled with a [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) object that describes the audio output device selected by the user.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if a [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) is used to block use of audio outputs (in addition the popup for selecting an audio output won't be displayed), or the user closed the selection prompt without choosing a device.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if there are no available audio output devices.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if there hasn't been a [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation) (you must trigger it from some kind of UI event).

## Security requirements

Access to the API is subject to the following constraints:

- The method must be called in a [secure context](../web-security/Web-Security-Defenses-Secure_Contexts--e2300c7b1e.md).
- [Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required.
  The user has to interact with the page or a UI element for this feature to work.
- Access may be gated by the [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) HTTP [Permission Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

The permission status can be queried using the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) method [navigator.permissions.query()](Web-API-Permissions-query--fa5bf04421.md), passing a permission descriptor with the `speaker-selection` permission.

## Examples

Here's an example of using `selectAudioOutput()`, within a function that is triggered by a button click.
It outputs the selected [device IDs](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId) and labels (if available) or an error message.

```js
document.querySelector("#myButton").addEventListener("click", () => {
  if (!navigator.mediaDevices.selectAudioOutput) {
    console.log("selectAudioOutput() not supported.");
    return;
  }

  // Display prompt and log selected device or error
  navigator.mediaDevices
    .selectAudioOutput()
    .then((device) => {
      console.log(`${device.kind}: ${device.label} id = ${device.deviceId}`);
    })
    .catch((err) => {
      console.error(`${err.name}: ${err.message}`);
    });
});
```

On selection of an output this might produce:

```bash
audiooutput: Realtek Digital Output (Realtek(R) Audio) id = 0wE6fURSZ20H0N2NbxqgowQJLWbwo+5ablCVVJwRM3k=
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/selectAudioOutput)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/selectAudioOutput)

## See also

- [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md)
- [HTMLMediaElement.sinkId](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md) - the introductory page to the API
