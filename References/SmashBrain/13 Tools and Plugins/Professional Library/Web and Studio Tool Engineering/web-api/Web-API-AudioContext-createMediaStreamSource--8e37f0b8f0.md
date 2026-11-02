---
title: 'MDN — AudioContext: createMediaStreamSource() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56f4a9e84ffd7d7b3025fb155bf5da2f10f63dfc2ab4ef2caa181eea6c5bb0eb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — AudioContext: createMediaStreamSource() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamsource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamsource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioContext.createMediaStreamSource`

## Reference text

The `createMediaStreamSource()` method of the [AudioContext](Web-API-AudioContext--93abcf6983.md)
Interface is used to create a new [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)
object, given a media stream (say, from a [MediaDevices.getUserMedia](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)
instance), the audio from which can then be played and manipulated.

For more details about media stream audio source nodes, check out the [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) reference page.

## Syntax

```js-nolint
createMediaStreamSource(stream)
```

### Parameters

- `stream`
  - : A [MediaStream](Web-API-MediaStream--61019d13ad.md) to serve as an audio source to be fed into an audio
    processing graph for use and manipulation.

### Return value

A new [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) object representing the audio node
whose media is obtained from the specified source stream.

## Examples

In this example, we grab a media (audio + video) stream from [navigator.getUserMedia](https://developer.mozilla.org/en-US/docs/Web/API/navigator/getUserMedia), feed the media into a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to play then mute the audio, but then also feed the audio into a [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md).
Next, we feed this source audio into a low pass [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) (which effectively serves as a bass booster),
then an [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md).

The range slider below the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element controls the amount of
gain given to the lowpass filter — increase the value of the slider to make the audio
sound more bass heavy!

> [!NOTE]
> You can see this [example running live](https://mdn.github.io/webaudio-examples/stream-source-buffer/), or [view the source](https://github.com/mdn/webaudio-examples/tree/main/stream-source-buffer).

```js
const pre = document.querySelector("pre");
const video = document.querySelector("video");
const myScript = document.querySelector("script");
const range = document.querySelector("input");

// getUserMedia block - grab stream
// put it into a MediaStreamAudioSourceNode
// also output the visuals into a video element

if (navigator.mediaDevices) {
  console.log("getUserMedia supported.");
  navigator.mediaDevices
    .getUserMedia({ audio: true, video: true })
    .then((stream) => {
      video.srcObject = stream;
      video.onloadedmetadata = (e) => {
        video.play();
        video.muted = true;
      };

      // Create a MediaStreamAudioSourceNode
      // Feed the HTMLMediaElement into it
      const audioCtx = new AudioContext();
      const source = audioCtx.createMediaStreamSource(stream);

      // Create a biquad filter
      const biquadFilter = audioCtx.createBiquadFilter();
      biquadFilter.type = "lowshelf";
      biquadFilter.frequency.value = 1000;
      biquadFilter.gain.value = range.value;

      // connect the AudioBufferSourceNode to the gainNode
      // and the gainNode to the destination, so we can play the
      // music and adjust the volume using the mouse cursor
      source.connect(biquadFilter);
      biquadFilter.connect(audioCtx.destination);

      // Get new mouse pointer coordinates when mouse is moved
      // then set new gain value

      range.oninput = () => {
        biquadFilter.gain.value = range.value;
      };
    })
    .catch((err) => {
      console.log(`The following gUM error occurred: ${err}`);
    });
} else {
  console.log("getUserMedia not supported on your browser!");
}

// dump script to pre element

pre.textContent = myScript.textContent;
```

> [!NOTE]
> As a consequence of calling
> `createMediaStreamSource()`, audio playback from the media stream will
> be re-routed into the processing graph of the [AudioContext](Web-API-AudioContext--93abcf6983.md). So
> playing/pausing the stream can still be done through the media element API and the
> player controls.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamSource)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
