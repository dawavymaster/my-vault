---
title: MDN — SpeechRecognition
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca9f40d2c5a4b2f17aac09b2ae0e097b809b9f7e998c9f86075860cf191d2651
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 747
---

# MDN — SpeechRecognition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SpeechRecognition: available() static method](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) · [SpeechRecognition: install() static method](Web-API-SpeechRecognition-install_static--1492c2dce2.md) · [SpeechRecognition: start() method](Web-API-SpeechRecognition-start--54ad139968.md) · [SpeechRecognition: unspokenPunctuation property](Web-API-SpeechRecognition-unspokenPunctuation--da0fbccc7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SpeechRecognition`

## Reference text

The **`SpeechRecognition`** interface of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) is the controller interface for the recognition service; this also handles the [SpeechRecognitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent) sent from the recognition service.

> [!NOTE]
> On some browsers, like Chrome, using Speech Recognition on a web page involves a server-based recognition engine. Your audio is sent to a web service for recognition processing, so it won't work offline.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)

## Constructor

- [SpeechRecognition()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/SpeechRecognition)
  - : Creates a new `SpeechRecognition` object.

## Instance properties

_`SpeechRecognition` also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SpeechRecognition.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/lang)
  - : Returns and sets the language of the current `SpeechRecognition`. If not specified, this defaults to the HTML [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute value, or the user agent's language setting if that isn't set either.
- [SpeechRecognition.continuous](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/continuous)
  - : Controls whether continuous results are returned for each recognition, or only a single result. Defaults to single (`false`.)
- [SpeechRecognition.interimResults](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/interimResults)
  - : Controls whether interim results should be returned (`true`) or not (`false`.) Interim results are results that are not yet final (e.g., the [SpeechRecognitionResult.isFinal](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult/isFinal) property is `false`.)
- [SpeechRecognition.maxAlternatives](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/maxAlternatives)
  - : Sets the maximum number of [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative)s provided per result. The default value is 1.
- [SpeechRecognition.phrases](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/phrases) *[experimental]*
  - : Sets an array of [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) objects to be used for [contextual biasing](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).
- [SpeechRecognition.processLocally](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) *[experimental]*
  - : Specifies whether speech recognition must be performed locally on the user's device.
- [SpeechRecognition.unspokenPunctuation](Web-API-SpeechRecognition-unspokenPunctuation--da0fbccc7d.md) *[experimental]*
  - : Specifies whether the speech recognition engine will infer and insert punctuation marks based on the user's natural speech patterns.

### Deprecated properties

The concept of grammar has been removed from the Web Speech API. Related features remain in the specification and are still recognized by supporting browsers for backwards compatibility, but they have no effect on speech recognition services.

- [SpeechRecognition.grammars](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/grammars)
  - : Returns and sets a collection of [SpeechGrammar](https://developer.mozilla.org/en-US/docs/Web/API/SpeechGrammar) objects that represent the grammars understood by the current `SpeechRecognition`.

## Static methods

- [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) *[experimental]*
  - : Checks whether the specified languages are available for speech recognition.
- [SpeechRecognition.install()](Web-API-SpeechRecognition-install_static--1492c2dce2.md) *[experimental]*
  - : Installs the required language packs for on-device speech recognition in the specified languages.

## Instance methods

_`SpeechRecognition` also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SpeechRecognition.abort()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/abort)
  - : Stops the speech recognition service from listening to incoming audio, and doesn't attempt to return a [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult).
- [SpeechRecognition.start()](Web-API-SpeechRecognition-start--54ad139968.md)
  - : Starts the speech recognition service to listen for incoming audio (from a microphone or an audio track) and returns the results of that recognition.
- [SpeechRecognition.stop()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/stop)
  - : Stops the speech recognition service from listening for incoming audio and attempts to return a [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult) based on the results captured so far.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`audiostart`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/audiostart_event)
  - : Fired when the user agent has started to capture audio.
- [`audioend`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/audioend_event)
  - : Fired when the user agent has finished capturing audio.
- [`end`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/end_event)
  - : Fired when the speech recognition service has disconnected.
- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/error_event)
  - : Fired when a speech recognition error occurs.
- [`nomatch`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/nomatch_event)
  - : Fired when the speech recognition service returns a final result with no significant recognition. This may involve some degree of recognition, which doesn't meet or exceed the [confidence](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative/confidence) threshold.
- [`result`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event)
  - : Fired when the speech recognition service returns a result — a word or phrase has been positively recognized and this has been communicated back to the app.
- [`soundstart`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/soundstart_event)
  - : Fired when any sound — recognizable speech or not — has been detected.
- [`soundend`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/soundend_event)
  - : Fired when any sound — recognizable speech or not — has stopped being detected.
- [`speechstart`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/speechstart_event)
  - : Fired when sound that is recognized by the speech recognition service as speech has been detected.
- [`speechend`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/speechend_event)
  - : Fired when speech recognized by the speech recognition service has stopped being detected.
- [`start`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start_event)
  - : Fired when the speech recognition service begins listening for audio to recognize.

## Examples

In our [Speech color changer](https://mdn.github.io/dom-examples/web-speech-api/speech-color-changer/) example, we create a new `SpeechRecognition` object instance using the [SpeechRecognition()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/SpeechRecognition) constructor.

After some other values have been defined, we then set it so that the recognition service starts when a button is clicked (see [SpeechRecognition.start()](Web-API-SpeechRecognition-start--54ad139968.md)). When a result has been successfully recognized, the [result](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event) event fires, we extract the color that was spoken from the event object, and then set the background color of the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element to that color.

```js
const recognition = new SpeechRecognition();
recognition.continuous = false;
recognition.lang = "en-US";
recognition.interimResults = false;
recognition.maxAlternatives = 1;

const diagnostic = document.querySelector(".output");
const bg = document.querySelector("html");
const startBtn = document.querySelector("button");

startBtn.onclick = () => {
  recognition.start();
  console.log("Ready to receive a color command.");
};

recognition.onresult = (event) => {
  const color = event.results[0][0].transcript;
  diagnostic.textContent = `Result received: ${color}`;
  bg.style.backgroundColor = color;
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
