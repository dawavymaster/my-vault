---
title: 'MDN — BaseAudioContext: createStereoPanner() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createStereoPanner
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89b24eafd99d12c86862e89d294b462e9129f968679bbf33cd7694979d6c79a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — BaseAudioContext: createStereoPanner() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) · [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) · [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md) · [StereoPannerNode: StereoPannerNode() constructor](Web-API-StereoPannerNode-StereoPannerNode--b4d3aed5ce.md) · [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createStereoPanner) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createstereopanner/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/baseaudiocontext/createstereopanner/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BaseAudioContext.createStereoPanner`

## Reference text

The `createStereoPanner()` method of the [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md) interface creates a [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md), which can be used to apply
stereo panning to an audio source.
It positions an incoming audio stream in a stereo image using a [low-cost panning algorithm](https://webaudio.github.io/web-audio-api/#stereopanner-algorithm).

> [!NOTE]
> The [StereoPannerNode()](Web-API-StereoPannerNode-StereoPannerNode--b4d3aed5ce.md)
> constructor is the recommended way to create a [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md); see
> [Creating an AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
createStereoPanner()
```

### Parameters

None.

### Return value

A [StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md).

## Examples

In our [StereoPannerNode example](https://mdn.github.io/webaudio-examples/stereo-panner-node/) ([see source code](https://github.com/mdn/webaudio-examples/tree/main/stereo-panner-node)) HTML we have a simple [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element along with a
slider [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) to increase and decrease pan value. In the JavaScript we
create a [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) and a
[StereoPannerNode](Web-API-StereoPannerNode--3f47034623.md), and connect the two together using the
`connect()` method. We then use an `oninput` event handler to
change the value of the [StereoPannerNode.pan](https://developer.mozilla.org/en-US/docs/Web/API/StereoPannerNode/pan) parameter and update the pan
value display when the slider is moved.

Moving the slider left and right while the music is playing pans the music across to
the left and right speakers of the output, respectively.

```js
const audioCtx = new AudioContext();
const myAudio = document.querySelector("audio");

const panControl = document.querySelector(".panning-control");
const panValue = document.querySelector(".panning-value");

// Create a MediaElementAudioSourceNode
// Feed the HTMLMediaElement into it
const source = audioCtx.createMediaElementSource(myAudio);

// Create a stereo panner
const panNode = audioCtx.createStereoPanner();

// Event handler function to increase panning to the right and left
// when the slider is moved

panControl.oninput = () => {
  panNode.pan.setValueAtTime(panControl.value, audioCtx.currentTime);
  panValue.textContent = panControl.value;
};

// connect the MediaElementAudioSourceNode to the panNode
// and the panNode to the destination, so we can play the
// music and adjust the panning using the controls
source.connect(panNode);
panNode.connect(audioCtx.destination);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createStereoPanner)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createStereoPanner)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
