---
title: 'MDN — MediaDevices: getSupportedConstraints() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getSupportedConstraints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ca43791bba4da3dc75465b40c006eb301cddd62e375e2beec006b914690d8e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 681
---

# MDN — MediaDevices: getSupportedConstraints() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: getDisplayMedia() method](Web-API-MediaDevices-getDisplayMedia--a364fca208.md) · [MediaTrackConstraints](Web-API-MediaTrackConstraints--c3c44b1a96.md) · [MediaTrackConstraints: aspectRatio property](Web-API-MediaTrackConstraints-aspectRatio--7f00590c5c.md) · [MediaTrackConstraints: autoGainControl property](Web-API-MediaTrackConstraints-autoGainControl--145feb8c73.md) · [MediaTrackConstraints: channelCount property](Web-API-MediaTrackConstraints-channelCount--365750667d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getSupportedConstraints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/getsupportedconstraints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadevices/getsupportedconstraints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaDevices.getSupportedConstraints`

## Reference text

*[secure context required]*

The **`getSupportedConstraints()`** method of the [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) interface returns an object whose member fields each specify one of the constrainable properties the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) understands.

## Syntax

```js-nolint
getSupportedConstraints()
```

### Parameters

None.

### Return value

A new object listing the constraints supported by the user agent.
Because only constraints supported by the user agent are included in the list, each of these Boolean properties has the value `true`.
Unsupported constraints are omitted, so reading their properties returns [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
Available properties are:

- [`aspectRatio`](Web-API-MediaTrackConstraints-aspectRatio--7f00590c5c.md)
  - : The user agent supports constraining the aspect ratio (width divided by height) of video tracks.
- [`autoGainControl`](Web-API-MediaTrackConstraints-autoGainControl--145feb8c73.md)
  - : The user agent supports specifying whether automatic gain control is enabled for audio tracks.
- [`channelCount`](Web-API-MediaTrackConstraints-channelCount--365750667d.md)
  - : The user agent supports constraining the number of audio channels, such as one for mono or two for stereo.
- [`deviceId`](Web-API-MediaTrackConstraints-deviceId--284db09f98.md)
  - : The user agent supports selecting a media source by its device ID.
- [`displaySurface`](Web-API-MediaTrackConstraints-displaySurface--43b8cf56d3.md)
  - : The user agent supports specifying a preferred display surface type (browser tab, window, or monitor) for screen capture.
- [`echoCancellation`](Web-API-MediaTrackConstraints-echoCancellation--0fc3f8777d.md)
  - : The user agent supports specifying whether echo cancellation is enabled for audio tracks.
- [`facingMode`](Web-API-MediaTrackConstraints-facingMode--5e8cc588fc.md)
  - : The user agent supports specifying the direction a camera faces, such as toward the user or their environment.
- [`frameRate`](Web-API-MediaTrackConstraints-frameRate--fb6fe9e561.md)
  - : The user agent supports constraining the frame rate of video tracks, in frames per second.
- [`groupId`](Web-API-MediaTrackConstraints-groupId--2aabae44a6.md)
  - : The user agent supports selecting a media source by its group ID, which identifies sources belonging to the same physical device.
- [`height`](Web-API-MediaTrackConstraints-height--acc2471fa3.md)
  - : The user agent supports constraining the height of video tracks.
- [`latency`](Web-API-MediaTrackConstraints-latency--1f0a2ec4e7.md)
  - : The user agent supports constraining the latency of audio tracks, in seconds.
- [`logicalSurface`](Web-API-MediaTrackConstraints-logicalSurface--cc52a80d2d.md)
  - : The user agent supports specifying whether screen capture uses logical display surfaces, which may not be entirely visible onscreen.
- [`noiseSuppression`](Web-API-MediaTrackConstraints-noiseSuppression--f79658c591.md)
  - : The user agent supports specifying whether noise suppression is enabled for audio tracks.
- [`resizeMode`](Web-API-MediaTrackConstraints--c3c44b1a96.md)
  - : The user agent supports specifying whether cropping and downscaling can be used to derive a video track's resolution and frame rate.
- [`restrictOwnAudio`](Web-API-MediaTrackConstraints-restrictOwnAudio--0ed4e18976.md) *[experimental]*
  - : The user agent supports specifying whether system audio originating from the capturing tab is filtered out of screen capture.
- [`sampleRate`](Web-API-MediaTrackConstraints-sampleRate--6ccc8e7834.md)
  - : The user agent supports constraining the sample rate of audio tracks.
- [`sampleSize`](Web-API-MediaTrackConstraints-sampleSize--59fa69ac9b.md)
  - : The user agent supports constraining the sample size of audio tracks, in bits per linear sample.
- [`suppressLocalAudioPlayback`](Web-API-MediaTrackConstraints-suppressLocalAudioPlayback--83f7a0d489.md) *[experimental]*
  - : The user agent supports specifying whether audio playing in a captured tab continues to play through the user's local speakers.
- [`volume`](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/volume) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : The user agent supports constraining the volume of audio tracks, from 0.0 (silence) to 1.0 (the highest supported volume).
- [`width`](Web-API-MediaTrackConstraints-width--7b6c9ea077.md)
  - : The user agent supports constraining the width of video tracks.

## Examples

### Checking constraint support

This example generates a table showing whether each of the listed constraints is supported by your browser.

#### HTML

```html
<table>
  <caption>
    Media constraint support
  </caption>
  <thead>
    <tr>
      <th scope="col">Constraint</th>
      <th scope="col">Supported</th>
    </tr>
  </thead>
  <tbody id="constraintSupport"></tbody>
</table>
```

```css hidden
body {
  font:
    15px "Arial",
    sans-serif;
}

table {
  border-collapse: collapse;
}

th,
td {
  border: 1px solid;
  padding: 0.25em 0.5em;
  text-align: left;
}
```

#### JavaScript

```js
const constraints = [
  "aspectRatio",
  "autoGainControl",
  "channelCount",
  "deviceId",
  "displaySurface",
  "echoCancellation",
  "facingMode",
  "frameRate",
  "groupId",
  "height",
  "latency",
  "logicalSurface",
  "noiseSuppression",
  "resizeMode",
  "restrictOwnAudio",
  "sampleRate",
  "sampleSize",
  "suppressLocalAudioPlayback",
  "volume",
  "width",
];
const supportedConstraints = navigator.mediaDevices.getSupportedConstraints();
const tableBody = document.querySelector("#constraintSupport");

for (const constraint of constraints) {
  const row = document.createElement("tr");
  const name = document.createElement("th");
  name.scope = "row";
  const code = document.createElement("code");
  code.textContent = constraint;
  name.appendChild(code);

  const support = document.createElement("td");
  support.textContent = supportedConstraints[constraint] ? "Yes" : "No";

  row.append(name, support);
  tableBody.appendChild(row);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getSupportedConstraints)

### Checking constraints before requesting screen capture

The function below sets up the options object for the call to [getDisplayMedia()](Web-API-MediaDevices-getDisplayMedia--a364fca208.md). It adds each of the following constraints only if it is known to be supported by the browser:

- `displaySurface`, requesting a preference for sharing an entire monitor.
- `logicalSurface`, requesting logical display surfaces, which may not be entirely visible onscreen.
- `suppressLocalAudioPlayback`, requesting that captured audio is not played out of the user's local speakers.

These constraints do not limit the display surfaces the user can choose to share. Capturing is then started by calling `getDisplayMedia()` and attaching the returned stream to the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element represented by `videoElem`.

```js
async function capture(videoElem) {
  const supportedConstraints = navigator.mediaDevices.getSupportedConstraints();
  const displayMediaOptions = {
    video: {},
    audio: {},
  };

  if (supportedConstraints.displaySurface) {
    displayMediaOptions.video.displaySurface = "monitor";
  }

  if (supportedConstraints.logicalSurface) {
    displayMediaOptions.video.logicalSurface = true;
  }

  if (supportedConstraints.suppressLocalAudioPlayback) {
    displayMediaOptions.audio.suppressLocalAudioPlayback = true;
  }

  try {
    videoElem.srcObject =
      await navigator.mediaDevices.getDisplayMedia(displayMediaOptions);
  } catch (err) {
    /* handle the error */
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getSupportedConstraints)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getSupportedConstraints)
