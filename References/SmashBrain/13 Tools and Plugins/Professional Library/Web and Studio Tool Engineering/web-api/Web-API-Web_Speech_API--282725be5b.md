---
title: MDN — Web Speech API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f354b8b31d809ebaf0d6b5860b00f14aa47c24a7eb138ba7e717366d33c916d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 674
---

# MDN — Web Speech API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) · [SpeechRecognition: available() static method](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) · [SpeechRecognition: install() static method](Web-API-SpeechRecognition-install_static--1492c2dce2.md) · [SpeechRecognitionErrorEvent: error property](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md) · [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md) · [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_speech_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_speech_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.SpeechRecognition', 'api.SpeechSynthesis']`

## Reference text

[MDN DefaultAPISidebar — Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)

The **Web Speech API** enables you to incorporate voice data into web apps.
The Web Speech API has two parts: `SpeechSynthesis` (Text-to-Speech), and `SpeechRecognition` (Asynchronous Speech Recognition.)

## Web speech concepts and usage

The Web Speech API enables web apps to handle voice data. It has two components:

- Speech recognition is accessed via the [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) interface, which provides the ability to recognize voice context from an audio source and allows your app to respond appropriately.
  Generally, you use the interface's constructor to create a new [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md) object. This object provides a number of event handlers to detect when speech is incoming from the device's microphone (or from an audio track).
  You can specify whether you want the speech recognition to use a service provided by the user's platform (the default) or be performed [locally in the browser](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).
- Speech synthesis is accessed via the [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md) interface, a text-to-speech component that allows programs to read out their text content (normally via the device's default speech synthesizer.) Different voice types are represented by [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice) objects, and different parts of text that you want to be spoken are represented by [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) objects.
  You can get these spoken by passing them to the [SpeechSynthesis.speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak) method.

For more details on using these features, see [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).

## Web Speech API Interfaces

### Speech recognition

- [SpeechRecognition](Web-API-SpeechRecognition--c72346505e.md)
  - : The controller interface for the recognition service; this also handles the [SpeechRecognitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent) sent from the recognition service.
- [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative)
  - : Represents a single word that has been recognized by the speech recognition service.
- [SpeechRecognitionErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionErrorEvent)
  - : Represents error messages from the recognition service.
- [SpeechRecognitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionEvent)
  - : The event object for the [result](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/result_event) and [nomatch](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/nomatch_event) events, and contains all the data associated with an interim or final speech recognition result.
- [SpeechRecognitionPhrase](Web-API-SpeechRecognitionPhrase--5bfd0a623d.md)
  - : Represents a phrase that can be passed into the speech recognition engine to be used for [contextual biasing](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md).
- [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult)
  - : Represents a single recognition match, which may contain multiple [SpeechRecognitionAlternative](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionAlternative) objects.
- [SpeechRecognitionResultList](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResultList)
  - : Represents a list of [SpeechRecognitionResult](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognitionResult) objects, or a single one if results are being captured in [continuous](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/continuous) mode.

### Speech synthesis

- [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md)
  - : The controller interface for the speech service; this can be used to retrieve information about the synthesis voices available on the device, start and pause speech, and other commands besides.
- [SpeechSynthesisErrorEvent](Web-API-SpeechSynthesisErrorEvent-SpeechSynthesisErrorEvent--fba7ea2dcc.md)
  - : Contains information about any errors that occur while processing [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) objects in the speech service.
- [SpeechSynthesisEvent](Web-API-SpeechSynthesisEvent--5e84265e59.md)
  - : Contains information about the current state of [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md) objects that have been processed in the speech service.
- [SpeechSynthesisUtterance](Web-API-SpeechSynthesisUtterance--e88f02fe6f.md)
  - : Represents a speech request.
    It contains the content the speech service should read and information about how to read it (e.g., language, pitch and volume.)
- [SpeechSynthesisVoice](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice)
  - : Represents a voice that the system supports.
    Every `SpeechSynthesisVoice` has its own relative speech service including information about language, name and URI.
- [Window.speechSynthesis](https://developer.mozilla.org/en-US/docs/Web/API/Window/speechSynthesis)
  - : Specified out as part of a `[NoInterfaceObject]` interface called `SpeechSynthesisGetter`, and Implemented by the `Window` object, the `speechSynthesis` property provides access to the [SpeechSynthesis](Web-API-SpeechSynthesis--fc1fad17c0.md) controller, and therefore the entry point to speech synthesis functionality.

### Deprecated interfaces

The concept of grammar has been removed from the Web Speech API. Related features remain in the specification and are still recognized by supporting browsers for backwards compatibility, but they have no effect on speech recognition services.

- [SpeechGrammar](https://developer.mozilla.org/en-US/docs/Web/API/SpeechGrammar) *[deprecated]*
  - : Represents words or patterns of words for the recognition service to recognize.
- [SpeechGrammarList](https://developer.mozilla.org/en-US/docs/Web/API/SpeechGrammarList) *[deprecated]*
  - : Represents a list of [SpeechGrammar](https://developer.mozilla.org/en-US/docs/Web/API/SpeechGrammar) objects.

## Errors

For information on errors reported by the Speech API (for example, `"language-not-supported"` and `"language-unavailable"`), see the following documentation:

- [`error` property of the `SpeechRecognitionErrorEvent` object](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md)
- [`error` property of the `SpeechSynthesisErrorEvent` object](Web-API-SpeechSynthesisErrorEvent-error--ad89db1475.md)

## Security considerations

Access to the [on-device speech recognition](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md) functionality of the Web Speech API is controlled by the [on-device-speech-recognition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/on-device-speech-recognition) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive.

Specifically, where a defined policy blocks usage, any attempts to call the API's [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) or [SpeechRecognition.install()](Web-API-SpeechRecognition-install_static--1492c2dce2.md) methods will fail.

## Examples

Our [Web Speech API examples](https://mdn.github.io/dom-examples/web-speech-api/) illustrate speech recognition and synthesis.

Also see the [Web Speech API Playground](https://speech.evanliu.com/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)

## See also

- [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)
