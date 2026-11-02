---
title: 'MDN — AudioContext: setSinkId() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/setSinkId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8f2cf410d3233dc91f700692eab9825926525a490b1d14dc751211cf668aca9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 502
upstream_status:
- experimental
---

# MDN — AudioContext: setSinkId() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: sinkId property](Web-API-AudioContext-sinkId--7a6b1d5edf.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GainNode](Web-API-GainNode--2168985175.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/setSinkId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/setsinkid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/setsinkid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioContext.setSinkId`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/setSinkId)*[secure context required]*

The **`setSinkId()`** method of the [AudioContext](Web-API-AudioContext--93abcf6983.md) interface sets the output audio device for the `AudioContext`. If a sink ID is not explicitly set, the default system audio output device will be used.

To set the audio device to a device different than the default one, the developer needs permission to access to audio devices. If required, the user can be prompted to grant the required permission via a [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) call.

In addition, this feature may be blocked by a [`speaker-selection`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

## Syntax

```js-nolint
setSinkId(sinkId)
```

### Parameters

- `sinkId`
  - : The sink ID of the device you want to set as the output audio device. This can take one of the following value types:
    - String
      - : A string representing the sink ID, retrieved for example via the `deviceId` property of the [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) objects returned by [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md).
    - `AudioSinkOptions`
      - : An object representing different options for a sink ID. Currently this takes a single property, `type`, with a value of `none`. Setting this parameter causes the audio to be processed without being played through any audio output device. This is a useful option to minimize power consumption when you don't need playback along with processing.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a value of `undefined`.

Attempting to set the sink ID to its existing value (i.e., returned by [AudioContext.sinkId](Web-API-AudioContext-sinkId--7a6b1d5edf.md)), throws no errors, but it aborts the process immediately.

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if accessing the selected audio output device failed.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the browser does not have permission to access audio devices.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the passed `sinkId` does not match any audio device found on the system.

## Examples

In our [SetSinkId test example](https://mdn.github.io/dom-examples/audiocontext-setsinkid/) (check out the [source code](https://github.com/mdn/dom-examples/tree/main/audiocontext-setsinkid)), we create an audio graph that generates a three-second burst of white noise via an [AudioBufferSourceNode](Web-API-AudioBufferSourceNode--5890f92aac.md), which we also run through a [GainNode](Web-API-GainNode--2168985175.md) to quiet things down a bit.

```js
mediaDeviceBtn.addEventListener("click", async () => {
  if ("setSinkId" in AudioContext.prototype) {
    selectDiv.textContent = "";

    const stream = await navigator.mediaDevices.getUserMedia({
      audio: true,
    });
    const devices = await navigator.mediaDevices.enumerateDevices();

    // Most of the DOM scripting to generate the dropdown cut out for brevity

    const audioOutputs = devices.filter(
      (device) =>
        device.kind === "audiooutput" && device.deviceId !== "default",
    );

    audioOutputs.forEach((device) => {
      const option = document.createElement("option");
      option.value = device.deviceId;
      option.textContent = device.label;
      select.appendChild(option);
    });

    const option = document.createElement("option");
    option.value = "none";
    option.textContent = "None";
    select.appendChild(option);

    select.addEventListener("change", async () => {
      if (select.value === "none") {
        await audioCtx.setSinkId({ type: "none" });
      } else {
        await audioCtx.setSinkId(select.value);
      }
    });
  }
});
```

We also provide the user with a dropdown menu to allow them to change the audio output device on the fly. To do this, we:

1. Provide a button to populate the dropdown menu. We first invoke [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) to trigger the permissions prompt we need to allow device enumeration, then use [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) to get all the available devices. We loop through the different devices and make each one available as an option in a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element. We also create a "None" option for the case where you don't want to play your audio in any output.
2. Add a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event listener to the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element to change the sink ID and therefore the audio output device when a new value is selected. If "None" is selected in the dropdown, we invoke `setSinkId()` with the `{ type : 'none' }` object parameter to select no audio device, otherwise we run it with the audio device ID contained in the `<select>` element `value` attribute as the parameter.

The output device can be changed during audio playback, as well as before, or between plays.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/setSinkId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/setSinkId)

## See also

- [Change the destination output device in Web Audio](https://developer.chrome.com/blog/audiocontext-setsinkid/)
- [AudioContext.sinkId](Web-API-AudioContext-sinkId--7a6b1d5edf.md)
- [sinkchange](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkchange_event)
