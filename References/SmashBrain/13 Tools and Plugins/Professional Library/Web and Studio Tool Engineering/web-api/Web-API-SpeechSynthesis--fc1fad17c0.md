---
title: MDN — SpeechSynthesis
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e7f723b8f0aa84b9ae2afa99d411fd7f8e6341a116ddcc36be1111f039419b88
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
---

# MDN — SpeechSynthesis

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SpeechSynthesis`

## Reference text

The **`SpeechSynthesis`** interface of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) is the controller interface for the speech service; this can be used to retrieve information about the synthesis voices available on the device, start and pause speech, and other commands besides.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis)

## Instance properties

_`SpeechSynthesis` also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SpeechSynthesis.paused](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/paused) *[read-only]*
  - : A boolean value that returns `true` if the `SpeechSynthesis` object is in a paused state.
- [SpeechSynthesis.pending](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/pending) *[read-only]*
  - : A boolean value that returns `true` if the utterance queue contains as-yet-unspoken utterances.
- [SpeechSynthesis.speaking](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speaking) *[read-only]*
  - : A boolean value that returns `true` if an utterance is currently in the process of being spoken — even if `SpeechSynthesis` is in a paused state.

## Instance methods

_`SpeechSynthesis` also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SpeechSynthesis.cancel()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel)
  - : Removes all utterances from the utterance queue.
- [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices)
  - : Returns a list of [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice) objects representing all the available voices on the current device.
- [SpeechSynthesis.pause()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/pause)
  - : Puts the `SpeechSynthesis` object into a paused state.
- [SpeechSynthesis.resume()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/resume)
  - : Puts the `SpeechSynthesis` object into a non-paused state: resumes it if it was already paused.
- [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak)
  - : Adds an [utterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) to the utterance queue; it will be spoken when any other utterances queued before it have been spoken.

## Events

Listen to this event using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`voiceschanged`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/voiceschanged_event)
  - : Fired when the list of [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice) objects that would be returned by the [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) method has changed.
    Also available via the `onvoiceschanged` property.

## Examples

First, an example:

```js
let utterance = new SpeechSynthesisUtterance("Hello world!");
speechSynthesis.speak(utterance);
```

Now we'll look at a more fully-fledged example. In our [Speech synthesizer demo](https://github.com/mdn/dom-examples/tree/main/web-speech-api/speak-easy-synthesis), we first grab a reference to the SpeechSynthesis controller using `window.speechSynthesis`. After defining some necessary variables, we retrieve a list of the voices available using [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) and populate a select menu with them so the user can choose what voice they want.

Inside the `inputForm.onsubmit` handler, we stop the form submitting with [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md), create a new [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) instance containing the text from the text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), set the utterance's voice to the voice selected in the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, and start the utterance speaking via the [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak) method.

```js
const synth = window.speechSynthesis;

const inputForm = document.querySelector("form");
const inputTxt = document.querySelector(".txt");
const voiceSelect = document.querySelector("select");
const pitch = document.querySelector("#pitch");
const pitchValue = document.querySelector(".pitch-value");
const rate = document.querySelector("#rate");
const rateValue = document.querySelector(".rate-value");

let voices = [];

function populateVoiceList() {
  voices = synth.getVoices();

  for (const voice of voices) {
    const option = document.createElement("option");
    option.textContent = `${voice.name} (${voice.lang})`;

    if (voice.default) {
      option.textContent += " — DEFAULT";
    }

    option.setAttribute("data-lang", voice.lang);
    option.setAttribute("data-name", voice.name);
    voiceSelect.appendChild(option);
  }
}

populateVoiceList();
if (speechSynthesis.onvoiceschanged !== undefined) {
  speechSynthesis.onvoiceschanged = populateVoiceList;
}

inputForm.onsubmit = (event) => {
  event.preventDefault();

  const utterThis = new SpeechSynthesisUtterance(inputTxt.value);
  const selectedOption =
    voiceSelect.selectedOptions[0].getAttribute("data-name");
  for (const voice of voices) {
    if (voice.name === selectedOption) {
      utterThis.voice = voice;
    }
  }
  utterThis.pitch = pitch.value;
  utterThis.rate = rate.value;
  synth.speak(utterThis);

  inputTxt.blur();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
