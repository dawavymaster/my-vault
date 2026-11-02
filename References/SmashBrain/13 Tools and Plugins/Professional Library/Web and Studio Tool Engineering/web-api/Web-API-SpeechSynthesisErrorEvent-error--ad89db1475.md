---
title: 'MDN — SpeechSynthesisErrorEvent: error property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/error
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95baab6b780d82bba5aa8eb3b4afdd10fdbb4cd9d1e215d926efcfcc3c6a33e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 293
---

# MDN — SpeechSynthesisErrorEvent: error property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechSynthesisErrorEvent: SpeechSynthesisErrorEvent() constructor](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md) · [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) · [SpeechSynthesisUtterance: rate property](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/error) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesiserrorevent/error/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechsynthesiserrorevent/error/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SpeechSynthesisErrorEvent.error`

## Reference text

The **`error`** property of the
[SpeechSynthesisErrorEvent](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md) interface returns an error code indicating what has gone wrong with a speech synthesis attempt.

## Value

A string containing the error reason. Possible values are:

- `canceled`
  - : A [SpeechSynthesis.cancel](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel) method call caused the
    [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) to be removed from the queue before it had
    begun being spoken.
- `interrupted`
  - : A [SpeechSynthesis.cancel](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/cancel) method call caused the
    [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) to be interrupted after it had begun being
    spoken and before it completed.
- `audio-busy`
  - : The operation couldn't be completed at this time because the user-agent couldn't
    access the audio output device (for example, the user may need to correct this by
    closing another application.)
- `audio-hardware`
  - : The operation couldn't be completed at this time because the user-agent couldn't
    identify an audio output device (for example, the user may need to connect a speaker
    or configure system settings.)
- `network`
  - : The operation couldn't be completed at this time because some required network
    communication failed.
- `synthesis-unavailable`
  - : The operation couldn't be completed at this time because no synthesis engine was
    available (For example, the user may need to install or configure a synthesis engine.)
- `synthesis-failed`
  - : The operation failed because the synthesis engine raised an error.
- `language-unavailable`
  - : No appropriate voice was available for the language set in
    [SpeechSynthesisUtterance.lang](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/lang). You can use the [`window.speechSynthesis.getVoices()`](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/getVoices) method to determine which voices and languages are supported in the user's browser.
- `voice-unavailable`
  - : The voice set in [SpeechSynthesisUtterance.voice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/voice) was not available.
- `text-too-long`
  - : The contents of the [SpeechSynthesisUtterance.text](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/text) attribute was too
    long to synthesize.
- `invalid-argument`
  - : The content of the [SpeechSynthesisUtterance.rate](Web-API-SpeechSynthesisUtterance-rate--27c0a5e09f.md),
    [SpeechSynthesisUtterance.pitch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/pitch) or
    [SpeechSynthesisUtterance.volume](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisUtterance/volume) property was not valid.
- `not-allowed`
  - : The operation's start was not allowed.

## Examples

```js
const synth = window.speechSynthesis;

const inputForm = document.querySelector("form");
const inputTxt = document.querySelector("input");
const voiceSelect = document.querySelector("select");

const voices = synth.getVoices();

// …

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

  synth.speak(utterThis);

  utterThis.onerror = (event) => {
    console.error(
      `An error has occurred with the speech synthesis: ${event.error}`,
    );
  };

  inputTxt.blur();
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/error)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisErrorEvent/error)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
