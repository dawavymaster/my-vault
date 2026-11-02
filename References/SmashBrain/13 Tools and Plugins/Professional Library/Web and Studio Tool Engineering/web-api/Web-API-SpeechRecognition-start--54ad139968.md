---
title: 'MDN — SpeechRecognition: start() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79ef66fbb194e31b28908ba1931a234accb4438470a71874cecd38a8b6cc6ba2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 386
---

# MDN — SpeechRecognition: start() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLAudioElement: Audio() constructor](Web-API-HTMLAudioElement-Audio--80fd293c46.md) · [HTMLMediaElement: canplay event](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) · [HTMLMediaElement: captureStream() method](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStream: getAudioTracks() method](Web-API-MediaStream-getAudioTracks--a213dcd1de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SpeechRecognition.start`

## Reference text

The **`start()`** method of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) starts the speech recognition service to listen for incoming audio (from a microphone or an audio track) and returns the results of that recognition.

## Syntax

```js-nolint
start()
start(audioTrack)
```

### Parameters

- `audioTrack` *[optional]* *[experimental]*
  - : A [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) instance to perform speech recognition on. If not specified, the service attempts to recognize audio from the user's microphone instead.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if an `audioTrack` is specified and one or both of the following are true:
    - The track's [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) property is not `audio`.
    - The track's [readyState](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/readyState) property is not `live`.

## Examples

### Recognizing speech from a microphone

In our [Speech color changer](https://mdn.github.io/dom-examples/web-speech-api/speech-color-changer/) example, we create a new `SpeechRecognition` object instance using the [SpeechRecognition()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/SpeechRecognition) constructor. Later on, we create a `click` event handler on a `<button>` so that when it's clicked, we start the speech recognition service and await audio input from the user's microphone:

```js
const recognition = new SpeechRecognition();

const diagnostic = document.querySelector(".output");
const bg = document.querySelector("html");
const startBtn = document.querySelector("button");

startBtn.onclick = () => {
  recognition.start();
  console.log("Ready to receive a color command.");
};
```

When a result has been successfully recognized, the [result](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event) event fires. We extract the color that was spoken from the event object by grabbing the [transcript](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative/transcript) of the first [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative) of the first [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult) in the returned [results](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent/results) list. We then set the background color of the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element to that color.

```js
recognition.onresult = (event) => {
  const color = event.results[0][0].transcript;
  diagnostic.textContent = `Result received: ${color}`;
  bg.style.backgroundColor = color;
};
```

### Recognizing speech from an audio track

This code (excerpted from our [audio track recognition demo](https://mdn.github.io/dom-examples/web-speech-api/audio-track-recognition/)) shows how to recognize speech from an audio track. To begin with, we create a new [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) instance and set its [lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/lang) to `en-US`. We then grab a reference to a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to output results and diagnostic information.

```js
const recognition = new SpeechRecognition();
recognition.lang = "en-US";

const startBtn = document.querySelector("button");
const diagnostic = document.querySelector(".output");
```

Next, we add a `click` event handler to the `<button>`. When it is clicked, we create a new [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element using the [Audio()](Web-API-HTMLAudioElement-Audio--80fd293c46.md) constructor and load an MP3 file into it. Once the MP3 is ready to play (determined by the [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) event), we capture it as a [MediaStream](Web-API-MediaStream--61019d13ad.md) using the [captureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) method, then extract its audio [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) using [getAudioTracks()](Web-API-MediaStream-getAudioTracks--a213dcd1de.md).

We then play the audio (required for the recognition to take place), and pass the `MediaStreamTrack` into the `start()` method to start the recognition.

```js
startBtn.addEventListener("click", () => {
  diagnostic.textContent = "";
  console.log("Loading audio track");
  const audioElement = new Audio("cheese-on-toast.mp3");
  audioElement.addEventListener("canplay", () => {
    const stream = audioElement.captureStream();
    const audioTrack = stream.getAudioTracks()[0];
    audioElement.play();
    recognition.start(audioTrack);
    console.log("Recognition started");
  });
});
```

To output the recognized audio, we listen for the [result](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event) event. When that fires, we grab the [transcript](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative/transcript) of the first [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative) of the first [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult) in the returned [results](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent/results) list. We output the transcript itself to the output `<p>` and log its confidence rating to the console.

```js
recognition.addEventListener("result", (event) => {
  const speech = event.results[0][0].transcript;
  diagnostic.textContent = `Speech recognized: ${speech}.`;
  console.log(`Confidence: ${event.results[0][0].confidence}`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
