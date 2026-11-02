---
title: 'MDN — MediaError: message property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaError/message
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1392c4d2c6f410da1164918dcda6a2fc31f5fc7b87556f93e556bef9181a23c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — MediaError: message property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [MediaError](Web-API-MediaError--97da2be093.md) · [MediaError: code property](Web-API-MediaError-code--9cc5e0dc41.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/message) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/message/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaerror/message/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaError.message`

## Reference text

The read-only property **`MediaError.message`** returns a human-readable string offering specific diagnostic details related to the error described by the `MediaError` object, or an empty string (`""`) if no diagnostic information can be determined or provided.

## Value

A string providing a detailed, specific explanation of what went wrong and possibly how it might be fixed. This is _not_ a generic description of the [MediaError.code](Web-API-MediaError-code--9cc5e0dc41.md) property's value, but instead goes deeper into the specifics of this particular error and its circumstances.
If no specific details are available, this string is empty.

## Examples

### Logging MediaError messages

This example creates an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element, establishes an error handler for it, then lets the user click buttons to choose whether to assign a valid audio file or a missing file to the element's [`src`](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) attribute.
The error handler outputs log lines to a box onscreen describing the error, including the `code`, the `message`, and a hint that may be more useful for visitors than the diagnostic `message`:

```html
<audio controls id="audio"></audio>
<div>
  <button id="valid-button">Valid file</button>
  <button id="invalid-button">Missing file</button>
  <button id="svg-button">Wrong format</button>
</div>
<pre id="log">Logs:</pre>
```

```css hidden
pre {
  white-space: wrap;
  border: 1px solid grey;
}
```

The example creates an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element and lets the user assign either a valid music file to it, or a link to a file which doesn't exist.
This lets us see the behavior of the [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error_event) event handler, which is received by an event handler we add to the `<audio>` element itself.

First, it gets the [MediaError](Web-API-MediaError--97da2be093.md) object describing the error from the [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error) property on the [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) representing the audio player.
The error's numeric [code](Web-API-MediaError-code--9cc5e0dc41.md) is checked against `MediaError` constants, which are initially undefined.
If the `err.code` is equal to any constant, it creates a generic hint with `MediaError.message` added to the log line to provide more detailed diagnostic information for developers.
The resulting text is added to the `<pre>` element:

```js
const audioElement = document.getElementById("audio");
const validButton = document.getElementById("valid-button");
const invalidButton = document.getElementById("invalid-button");
const svgButton = document.getElementById("svg-button");

const logMessage = (logLine) => {
  const now = new Date();
  const timestamp = now.toLocaleTimeString();
  document.getElementById("log").innerText += `\n[${timestamp}] ${logLine}`;
};

validButton.addEventListener("click", () => {
  audioElement.src = "https://mdn.github.io/shared-assets/audio/guitar.mp3";
});

svgButton.addEventListener("click", () => {
  audioElement.src =
    "https://mdn.github.io/shared-assets/images/examples/dino.svg";
});

invalidButton.addEventListener("click", () => {
  audioElement.src = "no-file-here.mp3";
});

audioElement.onerror = () => {
  const err = audioElement.error;
  let userHint = "";

  switch (err.code) {
    case MediaError.MEDIA_ERR_ABORTED:
      userHint = "Canceled audio playback.";
      break;
    case MediaError.MEDIA_ERR_NETWORK:
      userHint = "A network error occurred while fetching the audio.";
      break;
    case MediaError.MEDIA_ERR_DECODE:
      userHint = "An error occurred while decoding the audio.";
      break;
    case MediaError.MEDIA_ERR_SRC_NOT_SUPPORTED:
      userHint = "Audio is missing or is an unsupported format.";
      break;
    default:
      userHint += "An unknown error occurred.";
      break;
  }

  const message = err.message || "no message available";

  logMessage(`Error code ${err.code} (${err.message}), ${userHint}`);
};
```

Click the "Valid file" button to start playback as expected, the "Missing file" button to try to load a missing resource, and the "Wrong format" button to try to set an SVG file as the source for the audio element.
Comparing the log output for the two error cases illustrates the difference between a `MediaError`'s `code` and `message`:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/message)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/message)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaError/message)

## See also

- [MediaError](Web-API-MediaError--97da2be093.md): Interface used to define the `MediaError.message` property
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
