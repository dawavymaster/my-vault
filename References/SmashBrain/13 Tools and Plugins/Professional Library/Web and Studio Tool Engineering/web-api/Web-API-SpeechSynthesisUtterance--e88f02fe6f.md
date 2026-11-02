---
title: MDN — SpeechSynthesisUtterance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fabe89618cc1bc75f151fbe1456578431fdea79fd96ebce0dc646d6b475f9053
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 432
---

# MDN — SpeechSynthesisUtterance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [SpeechSynthesisUtterance: rate property](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisutterance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesisutterance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SpeechSynthesisUtterance`

## Reference text

The **`SpeechSynthesisUtterance`** interface of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) represents a speech request.
It contains the content the speech service should read and information about how to read it (e.g., language, pitch and volume.)

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance)

## Constructor

- [SpeechSynthesisUtterance()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/SpeechSynthesisUtterance)
  - : Returns a new `SpeechSynthesisUtterance` object instance.

## Instance properties

_`SpeechSynthesisUtterance` also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [SpeechSynthesisUtterance.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/lang)
  - : Gets and sets the language of the utterance.
- [SpeechSynthesisUtterance.pitch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pitch)
  - : Gets and sets the pitch at which the utterance will be spoken at.
- [SpeechSynthesisUtterance.rate](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md)
  - : Gets and sets the speed at which the utterance will be spoken at.
- [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text)
  - : Gets and sets the text that will be synthesized when the utterance is spoken.
- [SpeechSynthesisUtterance.voice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/voice)
  - : Gets and sets the voice that will be used to speak the utterance.
- [SpeechSynthesisUtterance.volume](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/volume)
  - : Gets and sets the volume that the utterance will be spoken at.

## Events

Listen to these events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [`boundary`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/boundary_event)
  - : Fired when the spoken utterance reaches a word or sentence boundary.
    Also available via the `onboundary` property.
- [`end`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/end_event)
  - : Fired when the utterance has finished being spoken.
    Also available via the `onend` property.
- [`error`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/error_event)
  - : Fired when an error occurs that prevents the utterance from being successfully spoken.
    Also available via the `onerror` property
- [`mark`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/mark_event)
  - : Fired when the spoken utterance reaches a named SSML "mark" tag.
    Also available via the `onmark` property.
- [`pause`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pause_event)
  - : Fired when the utterance is paused part way through.
    Also available via the `onpause` property.
- [`resume`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/resume_event)
  - : Fired when a paused utterance is resumed.
    Also available via the `onresume` property.
- [`start`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/start_event)
  - : Fired when the utterance has begun to be spoken.
    Also available via the `onstart` property.

## Examples

In our basic [Speech synthesizer demo](https://mdn.github.io/dom-examples/web-speech-api/speak-easy-synthesis/), we first grab a reference to the SpeechSynthesis controller using `window.speechSynthesis`.
After defining some necessary variables, we retrieve a list of the voices available using [SpeechSynthesis.getVoices()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) and populate a select menu with them so the user can choose what voice they want.

Inside the `inputForm.onsubmit` handler, we stop the form submitting with [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md), use the [constructor](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/SpeechSynthesisUtterance) to create a new utterance instance containing the text from the text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), set the utterance's [voice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/voice) to the voice selected in the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, and start the utterance speaking via the [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak) method.

```js
const synth = window.speechSynthesis;

const inputForm = document.querySelector("form");
const inputTxt = document.querySelector("input");
const voiceSelect = document.querySelector("select");

let voices;

function loadVoices() {
  voices = synth.getVoices();
  for (const [i, voice] of voices.entries()) {
    const option = document.createElement("option");
    option.textContent = `${voice.name} (${voice.lang})`;
    option.value = i;
    voiceSelect.appendChild(option);
  }
}

// in Google Chrome the voices are not ready on page load
if ("onvoiceschanged" in synth) {
  synth.onvoiceschanged = loadVoices;
} else {
  loadVoices();
}

inputForm.onsubmit = (event) => {
  event.preventDefault();

  const utterThis = new SpeechSynthesisUtterance(inputTxt.value);
  utterThis.voice = voices[voiceSelect.value];
  synth.speak(utterThis);
  inputTxt.blur();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
