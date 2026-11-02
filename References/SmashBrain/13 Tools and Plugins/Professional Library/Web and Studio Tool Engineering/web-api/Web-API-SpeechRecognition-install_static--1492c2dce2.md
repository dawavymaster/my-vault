---
title: 'MDN — SpeechRecognition: install() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/install_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20be1c7de2f1246a23c5427cf27577c47ff02ffdb63101db5be5d4de56247830
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 811
upstream_status:
- experimental
---

# MDN — SpeechRecognition: install() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SpeechRecognition: available() static method](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) · [SpeechRecognition: start() method](Web-API-SpeechRecognition-start--54ad139968.md) · [SpeechRecognitionErrorEvent: error property](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md) · [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) · [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/install_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/install_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/speechrecognition/install_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.SpeechRecognition.install_static`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/install_static)

The **`install()`** static method of the [Web Speech API](Web-API-Web_Speech_API--282725be5b.md) installs the required language packs for [on-device speech recognition](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md) in the specified languages and quality level.

To check if the language packs are already available, use the [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) method.

Access to the `install()` method is controlled by the [on-device-speech-recognition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/on-device-speech-recognition) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive. Specifically, where a defined policy blocks usage, any attempts to call the method will fail.

## Syntax

```js-nolint
install(options)
```

### Parameters

- `options`
  - : An object specifying options for the installation. Possible properties include:
    - `langs`
      - : An array of one or more strings containing [BCP 47 language tags](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag), each representing a language that you want to install the language pack for.
    - `quality` *[optional]*
      - : An enumerated value that indicates the approximate use case of your speech recognition app, and therefore, the required level of complexity of the language pack and speech recognition service. Possible values are:
        - `command`
          - : Level 1: Short isolated phrases with limited vocabulary and a single speaker. Use cases include voice commands for apps. This is the default value.
        - `dictation`
          - : Level 2: Continuous speech with moderate background noise and a single primary speaker. Use cases include dictating long-form text inputs such as SMS messages, email bodies, or strings for translation.
        - `conversation`
          - : Level 3: Continuous speech with complex vocabulary, high background noise tolerance, and multiple primary speakers. Use cases include transcribing meetings and continuous live captioning.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean value indicating whether the language pack was installed successfully. The conditions that result in each return value are as follows:

- `true`
  - : All installation attempts succeeded for the requested languages, or the languages were already installed.
- `false`
  - : One or more of the requested languages are not supported, a supported language pack failed to install, or an empty array was passed for the `langs` property.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The current document is not fully active.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : One or more of the strings specified in `langs` is not a valid BCP 47 language tag.

## Examples

### Checking on-device availability and installing language packs

For on-device speech recognition to work, the browser must have a language pack installed for the language you want to recognize. If you run the `start()` method after specifying `processLocally = true` but the correct language pack isn't installed, the function call will fail with a [`language-not-supported`](Web-API-SpeechRecognitionErrorEvent-error--bdf6a06e42.md) error.

To get the correct language pack installed, ensure you follow these two steps:

1. Check whether the language pack is available on the user's computer using the [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md) method.
2. Install the language pack if it isn't available using the `install()` method.

These steps are handled using the following code snippet:

```js
startBtn.addEventListener("click", () => {
  // Check availability of target language
  SpeechRecognition.available({ langs: ["en-US"], processLocally: true }).then(
    (result) => {
      if (result === "unavailable") {
        diagnostic.textContent = `en-US not available to download at this time. Sorry!`;
      } else if (result === "available") {
        recognition.start();
        console.log("Ready to receive a color command.");
      } else {
        diagnostic.textContent = `en-US language pack downloading`;
        SpeechRecognition.install({
          langs: ["en-US"],
          processLocally: true,
        }).then((result) => {
          if (result) {
            diagnostic.textContent = `en-US language pack downloaded. Try again.`;
          } else {
            diagnostic.textContent = `en-US language pack failed to download. Try again later.`;
          }
        });
      }
    },
  );
});
```

We first run the `available()` method, specifying one language (`langs: ["en-US"]`) to check availability for, and `processLocally: true`. We test for three different possibilities of the return value:

- If the resulting value is `unavailable`, it means that no suitable language pack is available to download. We also print an appropriate message to the output.
- If the resulting value is `available`, it means that the language pack is available locally, so recognition can begin. In this case, we run `start()` and log a message to the console when the app is ready to receive speech.
- If the value is something else (`downloadable` or `downloading`), we print a diagnostic message to inform the user that a language pack download is starting, then run the `install()` method to handle the download.

The `install()` method works in a similar way to the `available()` method, except that its options object only takes the `langs` array. When run, it starts downloading the `en-US` language pack and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean indicating whether the specified language packs were downloaded and installed successfully (`true`) or not (`false`).

This code is excerpted from our [on-device speech color changer](https://github.com/mdn/dom-examples/tree/main/web-speech-api/on-device-speech-color-changer) ([run the demo live](https://mdn.github.io/dom-examples/web-speech-api/on-device-speech-color-changer/)). See [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md) for a full explanation.

### Checking on-device model capabilities

The following code snippet is a modification of the previous example in which we call the [available()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/available) method with the `quality` option set to `dictation`, to check whether on-device recognition will support this quality level. If the result returned is `unavailable`, we set the `SpeechRecognition` object's [processLocally](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally) property to `false` (assuming it was previously set to `true`) to force the API to use a cloud recognition service, then `start()` the recognition service.

If the result is `available`, we are good to go, so we just call [start()](Web-API-SpeechRecognition-start--54ad139968.md) to start on-device recognition. If the result is any other value, we run the `install()` method with the `quality` option set to `dictation` to install the required language packs.

```js
startBtn.addEventListener("click", () => {
  // Check availability of on-device target language dictation quality
  SpeechRecognition.available({
    langs: ["en-US"],
    processLocally: true,
    quality: "dictation",
  }).then((result) => {
    if (result === "unavailable") {
      diagnostic.textContent = `On-device recognition for dictation not available, running with cloud recognition`;
      recognition.processLocally = false;
      recognition.start();
    } else if (result === "available") {
      recognition.start();
      console.log("Ready to receive a color command.");
    } else {
      diagnostic.textContent = `en-US language pack downloading`;
      SpeechRecognition.install({
        langs: ["en-US"],
        processLocally: true,
        quality: "dictation",
      }).then((result) => {
        if (result) {
          diagnostic.textContent = `en-US language pack downloaded. Try again.`;
        } else {
          diagnostic.textContent = `en-US language pack failed to download. Try again later.`;
        }
      });
    }
  });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/install_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/install_static)

## See also

- [Web Speech API](Web-API-Web_Speech_API--282725be5b.md)
- [Using the Web Speech API](Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md)
- [SpeechRecognition.processLocally](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/processLocally)
- [SpeechRecognition.available()](Web-API-SpeechRecognition-available_static--a9aeb65c67.md)
