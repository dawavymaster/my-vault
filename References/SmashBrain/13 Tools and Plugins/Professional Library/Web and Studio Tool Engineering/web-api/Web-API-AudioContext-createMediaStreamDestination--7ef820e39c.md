---
title: 'MDN — AudioContext: createMediaStreamDestination() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamDestination
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d892af077d3e1aacc9c589cd89b4de975064bdd9c0b526af819bb896bec733b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — AudioContext: createMediaStreamDestination() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md) · [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamDestination) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamdestination/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamdestination/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioContext.createMediaStreamDestination`

## Reference text

The `createMediaStreamDestination()` method of the [AudioContext](Web-API-AudioContext--93abcf6983.md) Interface is used to create a new [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md) object associated with a [WebRTC](Web-API-WebRTC_API--69874c4967.md) [MediaStream](Web-API-MediaStream--61019d13ad.md) representing an audio stream, which may be stored in a local file or sent to another computer.

The [MediaStream](Web-API-MediaStream--61019d13ad.md) is created when the node is created and is accessible via the [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md)'s `stream` attribute. This stream can be used in a similar way as a `MediaStream` obtained via [navigator.getUserMedia](https://developer.mozilla.org/en-US/docs/Web/API/navigator/getUserMedia) — it can, for example, be sent to a remote peer using the `addStream()` method of `RTCPeerConnection`.

For more details about media stream destination nodes, check out the [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md) reference page.

## Syntax

```js-nolint
createMediaStreamDestination()
```

### Parameters

None.

### Return value

A [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md).

## Examples

In the following simple example, we create a [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md), an [OscillatorNode](Web-API-OscillatorNode--ee780fd961.md) and a [MediaRecorder](Web-API-MediaRecorder--6c3ee6483f.md) (the example will therefore only work in Firefox and Chrome at this time.) The `MediaRecorder` is set up to record information from the `MediaStreamDestinationNode`.

When the button is clicked, the oscillator starts, and the `MediaRecorder` is started. When the button is stopped, the oscillator and `MediaRecorder` both stop. Stopping the `MediaRecorder` causes the `dataavailable` event to fire, and the event data is pushed into the `chunks` array. After that, the `stop` event fires, a new `blob` is made of type opus — which contains the data in the `chunks` array, and a new window (tab) is then opened that points to a URL created from the blob.

From here, you can play and save the opus file.

```html
<button>Make sine wave</button> <audio controls></audio>
```

```js
const b = document.querySelector("button");
let clicked = false;
const chunks = [];
const ac = new AudioContext();
const osc = ac.createOscillator();
const dest = ac.createMediaStreamDestination();
const mediaRecorder = new MediaRecorder(dest.stream);
osc.connect(dest);

b.addEventListener("click", (e) => {
  if (!clicked) {
    mediaRecorder.start();
    osc.start(0);
    e.target.textContent = "Stop recording";
    clicked = true;
  } else {
    mediaRecorder.stop();
    osc.stop(0);
    e.target.disabled = true;
  }
});

mediaRecorder.ondataavailable = (evt) => {
  // Push each chunk (blobs) in an array
  chunks.push(evt.data);
};

mediaRecorder.onstop = (evt) => {
  // Make blob out of our blobs, and open it.
  const blob = new Blob(chunks, { type: "audio/ogg; codecs=opus" });
  document.querySelector("audio").src = URL.createObjectURL(blob);
};
```

> [!NOTE]
> You can [view this example live](https://mdn.github.io/webaudio-examples/create-media-stream-destination/index.html), or [study the source code](https://github.com/mdn/webaudio-examples/blob/main/create-media-stream-destination/index.html), on GitHub.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamDestination)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamDestination)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
