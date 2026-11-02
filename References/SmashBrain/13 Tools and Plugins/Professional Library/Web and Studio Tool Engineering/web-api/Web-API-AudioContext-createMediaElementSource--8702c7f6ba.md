---
title: 'MDN — AudioContext: createMediaElementSource() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaElementSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c02b0a5527cab9d1c4fe44676a80d961ea7906c5928f954959640a90285679b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — AudioContext: createMediaElementSource() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) · [GainNode](Web-API-GainNode--2168985175.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaElementSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediaelementsource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediaelementsource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioContext.createMediaElementSource`

## Reference text

The `createMediaElementSource()` method of the [AudioContext](Web-API-AudioContext--93abcf6983.md) Interface is used to create a new [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) object, given an existing HTML [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the audio from which can then be played and manipulated.

For more details about media element audio source nodes, check out the [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) reference page.

## Syntax

```js-nolint
createMediaElementSource(myMediaElement)
```

### Parameters

- `myMediaElement`
  - : An [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) object that you want to feed into an audio processing graph to manipulate.

### Return value

A [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md).

## Examples

This simple example creates a source from an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element using `createMediaElementSource()`, then passes the audio through a [GainNode](Web-API-GainNode--2168985175.md) before feeding it into the [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) for playback. When the mouse pointer is moved, the `updatePage()` function is invoked, which calculates the current gain as a ratio of mouse Y position divided by overall window height. You can therefore increase and decrease the volume of the playing music by moving the mouse pointer up and down.

> [!NOTE]
> You can also [view this example running live](https://mdn.github.io/webaudio-examples/media-source-buffer/), or [view the source](https://github.com/mdn/webaudio-examples/tree/main/media-source-buffer).

```js
const audioCtx = new AudioContext();
const myAudio = document.querySelector("audio");

// Create a MediaElementAudioSourceNode
// Feed the HTMLMediaElement into it
const source = audioCtx.createMediaElementSource(myAudio);

// Create a gain node
const gainNode = audioCtx.createGain();

// Create variables to store mouse pointer Y coordinate
// and HEIGHT of screen
let curY;
const HEIGHT = window.innerHeight;

// Get new mouse pointer coordinates when mouse is moved
// then set new gain value
document.onmousemove = updatePage;

function updatePage(e) {
  curY = e.pageY;
  gainNode.gain.value = curY / HEIGHT;
}

// Connect the AudioBufferSourceNode to the gainNode
// and the gainNode to the destination, so we can play the
// music and adjust the volume using the mouse cursor
source.connect(gainNode);
gainNode.connect(audioCtx.destination);
```

> [!NOTE]
> As a consequence of calling `createMediaElementSource()`, audio playback from the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) will be re-routed into the processing graph of the AudioContext. So playing/pausing the media can still be done through the media element API and the player controls.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaElementSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaElementSource)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
